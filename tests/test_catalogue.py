import copy
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import Mock, MagicMock

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from render import DATA, ROOT, render, validate, url_key
from check_links import check_sources, classify_link, redirect_collisions, redirect_note, update_entry


class CatalogueTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(DATA.read_text(encoding="utf-8"))

    def test_readmes_current(self):
        validate(self.data)
        for lang, file in (("en", "README.md"), ("ru", "README.ru.md")):
            self.assertEqual(render(self.data, lang), (ROOT / file).read_text(encoding="utf-8"))

    def test_duplicate_rejected(self):
        if not self.data["entries"]:
            self.skipTest("No entries yet")
        self.data["entries"].append(copy.deepcopy(self.data["entries"][0]))
        with self.assertRaises(ValueError):
            validate(self.data)


    def test_github_url_aliases(self):
        self.assertEqual(
            url_key("https://www.github.com/YJS/YJS.git/?utm_source=test"),
            url_key("http://github.com/yjs/yjs"),
        )
        self.assertNotEqual(url_key("https://example.com/Doc"), url_key("https://example.com/doc"))

    def test_duplicate_repo_with_different_url(self):
        entry = copy.deepcopy(self.data["entries"][0])
        entry.update(id="alias-example", url="https://example.com/other", repo=entry["repo"].upper())
        self.data["entries"].append(entry)
        with self.assertRaisesRegex(ValueError, "Duplicate project repo"):
            validate(self.data)

    def test_invalid_metadata(self):
        for field, value in (
            ("description", {"en": "only English"}),
            ("url", "https://user:pass@example.com/"),
            ("status", "beta"),
            ("reviewed_on", "2026-02-31"),
            ("license_source", "ftp://example.com/"),
            ("github", {"archived": False, "pushed_at": "2026-12-01"}),
            ("link_state", "dead"),
        ):
            with self.subTest(field=field):
                data = copy.deepcopy(self.data)
                data["entries"][0][field] = value
                with self.assertRaises(ValueError):
                    validate(data)

    def test_empty_category_rejected(self):
        self.data["categories"].append({"id": "empty", "en": "Empty", "ru": "Пусто"})
        with self.assertRaisesRegex(ValueError, "Empty categories"):
            validate(self.data)

    def test_resource_can_share_source_repository(self):
        entry = copy.deepcopy(self.data["entries"][0])
        entry.update(id="paper-example", url="https://example.com/paper", kind="resource", crdt="n/a",
                     reviewed_on="2026-12-04")
        self.data["entries"].append(entry)
        validate(self.data)
        entry["status"] = "stale"
        with self.assertRaisesRegex(ValueError, "Resource cannot be marked stale"):
            validate(self.data)

    def test_offline_guides_linked_in_both_languages(self):
        for lang, path in (("en", "docs/offline-patterns.md"), ("ru", "docs/offline-patterns.ru.md")):
            self.assertTrue((ROOT / path).is_file())
            self.assertIn(f"]({path})", render(self.data, lang))

    def test_review_requires_license_evidence(self):
        entry = self.data["entries"][0]
        entry["reviewed_on"] = "2026-12-06"
        entry.pop("license_source", None)
        with self.assertRaisesRegex(ValueError, "Reviewed entry missing license source"):
            validate(self.data)

    def test_comparison_offline_section_links(self):
        for suffix in ("", ".ru"):
            comparison = (ROOT / f"docs/comparison{suffix}.md").read_text(encoding="utf-8")
            guide_name = f"offline-patterns{suffix}.md"
            guide = (ROOT / "docs" / guide_name).read_text(encoding="utf-8")
            anchors = re.findall(r"\]\(" + re.escape(guide_name) + r"#([a-z0-9-]+)\)", comparison)
            self.assertTrue(anchors, guide_name)
            for anchor in anchors:
                self.assertEqual(guide.count(f'<a id="{anchor}"></a>'), 1, anchor)

    def test_rendered_anchors_are_unique(self):
        for lang in ("en", "ru"):
            doc = render(self.data, lang)
            for category in self.data["categories"]:
                slug = category["id"]
                self.assertEqual(doc.count(f'<a id="{slug}"></a>'), 1)
                self.assertEqual(doc.count(f"](#{slug})"), 1)


class LinkTests(unittest.TestCase):
    now = datetime(2026, 12, 3, tzinfo=timezone.utc)

    def session(self, head, get=200):
        session = Mock()
        for method, code in ((session.head, head), (session.get, get)):
            response = MagicMock()
            response.__enter__.return_value.status_code = code
            method.return_value = response
        return session

    def entry(self, stage="active", previous="active"):
        return {"url": "https://example.com", "stage": stage, "status": previous}

    def test_get_fallback(self):
        session = self.session(405, 200)
        self.assertEqual(classify_link("https://example.com", session), ("ok", "200"))
        session.get.assert_called_once()

    def test_dead_only_on_confirmed_404_or_410(self):
        for code in (404, 410):
            e, _ = update_entry(self.entry(), self.now, self.session(code, code))
            self.assertEqual(e["status"], "dead")
        e, _ = update_entry(self.entry(), self.now, self.session(404, 200))
        self.assertEqual(e["status"], "active")

    def test_rate_limit_and_timeout_do_not_mark_dead(self):
        e, _ = update_entry(self.entry("beta", "beta"), self.now, self.session(429, 429))
        self.assertEqual(e["status"], "beta")
        session = self.session(200)
        session.head.side_effect = requests.Timeout()
        self.assertEqual(classify_link("https://example.com", session)[0], "unknown")

    def test_transient_http_error_retried_once(self):
        session = self.session(503, 503)
        self.assertEqual(classify_link("https://example.com", session), ("unknown", "503"))
        self.assertEqual(session.head.call_count, 2)
        self.assertEqual(session.get.call_count, 2)
        session = self.session(429, 429)
        self.assertEqual(classify_link("https://example.com", session), ("unknown", "429"))
        session.head.assert_called_once()

    def test_redirect_is_reported_without_marking_dead(self):
        session = self.session(200)
        session.head.return_value.__enter__.return_value.url = "https://example.com/new"
        entry, notes = update_entry(self.entry(), self.now, session)
        self.assertEqual(entry["status"], "active")
        self.assertIn("redirect → https://example.com/new", notes)
        self.assertIsNone(redirect_note("https://example.com/a#example", "https://example.com/a"))
        self.assertIsNotNone(redirect_note("https://example.com/a", "http://example.com/a"))

    def test_redirect_collisions_are_review_findings(self):
        old = {"name": "Old", "url": "https://example.com/old", "status": "active"}
        new = {"name": "New", "url": "https://example.com/new", "status": "active"}
        entries = [(old, "https://example.com/new"), (new, "https://example.com/new/")]
        baseline = copy.deepcopy(entries)
        rows = redirect_collisions(entries)
        self.assertEqual(len(rows), 1)
        self.assertIn("Old", rows[0])
        self.assertIn("New", rows[0])
        self.assertEqual(entries, baseline)
        self.assertEqual(redirect_collisions([(old, None), (new, new["url"])]), [])

    def test_redirect_collisions_preserve_distinct_fragments(self):
        a = {"name": "Guide A", "url": "https://example.com/docs#a"}
        b = {"name": "Guide B", "url": "https://example.com/docs#b"}
        self.assertEqual(redirect_collisions([(a, "https://example.com/docs"),
                                              (b, "https://example.com/docs")]), [])

    def test_source_links_deduplicated_and_reported_separately(self):
        entries = [
            {"name": "A", "url": "https://example.com", "source": "https://example.com",
             "license_source": "https://example.com/license#notice", "status": "active"},
            {"name": "B", "url": "https://other.example", "source": "https://example.com/license",
             "license_source": "https://example.com/license", "status": "active"},
        ]
        before = copy.deepcopy(entries)
        session = self.session(404, 404)
        count, findings = check_sources(entries, workers=1, session=session)
        self.assertEqual(count, 1)
        self.assertEqual(len(findings), 1)
        self.assertIn("dead: 404", findings[0])
        self.assertIn("A (license_source)", findings[0])
        self.assertIn("B (source)", findings[0])
        session.head.assert_called_once()
        self.assertEqual(entries, before)

    def test_recovered_link(self):
        e, _ = update_entry({**self.entry(previous="dead"), "link_state": "dead"}, self.now, self.session(200))
        self.assertEqual(e["status"], "active")

    def test_maintenance_stale_and_archived(self):
        for archived, status in ((False, "stale"), (True, "archived")):
            e = {**self.entry(), "repo": "example/demo"}
            session = self.session(200)
            session.get.return_value.status_code = 200
            session.get.return_value.json.return_value = {"pushed_at": "2024-01-01T00:00:00Z", "archived": archived}
            new, _ = update_entry(e, self.now, session)
            self.assertEqual(new["status"], status)

    def test_fresh_repo_restores_stale(self):
        e = {**self.entry(previous="stale"), "repo": "example/demo"}
        session = self.session(200)
        session.get.return_value.status_code = 200
        session.get.return_value.json.return_value = {"pushed_at": "2026-11-01T00:00:00Z", "archived": False}
        new, _ = update_entry(e, self.now, session)
        self.assertEqual(new["status"], "active")

    def test_resource_is_not_stale_due_to_repository(self):
        e = {**self.entry(), "kind": "resource", "repo": "example/demo",
             "github": {"pushed_at": "2020-01-01T00:00:00+00:00", "archived": True}}
        session = self.session(200)
        new, _ = update_entry(e, self.now, session)
        self.assertEqual(new["status"], "active")
        session.get.assert_not_called()

    def test_failed_api_preserves_archived_metadata(self):
        e = {**self.entry(previous="archived"), "repo": "example/demo",
             "github": {"pushed_at": "2026-11-01T00:00:00+00:00", "archived": True}}
        session = self.session(200)
        session.get.return_value.status_code = 403
        new, _ = update_entry(e, self.now, session)
        self.assertEqual(new["status"], "archived")


if __name__ == "__main__":
    unittest.main()
