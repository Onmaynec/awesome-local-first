"""Keep both catalogues in step with data/entries.json."""
import argparse
import json
import re
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit, parse_qsl

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/entries.json"
LANGS = ("en", "ru")
STATUSES = ("active", "beta", "stale", "archived", "dead")
CRDT = ("yes", "no", "optional", "unknown", "n/a")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")


def require_text(value, label):
    if not isinstance(value, str) or not value.strip() or "\n" in value or "\r" in value:
        raise ValueError(f"Missing or invalid {label}")
    return value


def url_key(value):
    require_text(value, "URL")
    try:
        parsed = urlsplit(value)
        port = parsed.port
    except ValueError as exc:
        raise ValueError(f"Bad URL: {value}") from exc
    if (parsed.scheme not in ("https", "http") or not parsed.hostname
            or parsed.username or parsed.password or any(ch.isspace() for ch in value)):
        raise ValueError(f"Bad URL: {value}")
    host = parsed.hostname.lower()
    path = parsed.path.rstrip("/")
    if host in ("github.com", "www.github.com"):
        host = "github.com"
        # Repository identities are case insensitive. File paths and anchors aren't.
        segments = path.split("/")
        if len(segments) >= 3:
            segments[1:3] = [part.lower() for part in segments[1:3]]
            path = "/".join(segments)
            if len(segments) == 3 and path.endswith(".git"):
                path = path[:-4]
    query = tuple(sorted((k, v) for k, v in parse_qsl(parsed.query, keep_blank_values=True)
                         if not k.lower().startswith("utm_")))
    default_port = 443 if parsed.scheme == "https" else 80
    return (host, None if port == default_port else port, path, query, parsed.fragment)


def validate(data):
    if not isinstance(data, dict) or not all(isinstance(data.get(k), list) for k in ("categories", "entries")):
        raise ValueError("Expected categories and entries lists")
    categories = {}
    seen_ids, seen_urls, seen_repos = set(), set(), set()
    counts = {}
    for cat in data["categories"]:
        if not isinstance(cat, dict):
            raise ValueError("Invalid category")
        slug = require_text(cat.get("id"), "category ID")
        if not SLUG.fullmatch(slug) or slug in categories:
            raise ValueError(f"Bad or duplicate category: {slug}")
        for lang in LANGS:
            require_text(cat.get(lang), f"{slug}.{lang}")
        categories[slug] = cat
        counts[slug] = 0

    for entry in data["entries"]:
        if not isinstance(entry, dict):
            raise ValueError("Invalid entry")
        ident = require_text(entry.get("id"), "entry ID")
        if not SLUG.fullmatch(ident) or ident in seen_ids:
            raise ValueError(f"Bad or duplicate id: {ident}")
        if entry.get("category") not in categories:
            raise ValueError(f"Unknown category: {ident}")
        counts[entry["category"]] += 1
        key = url_key(entry.get("url"))
        if key in seen_urls:
            raise ValueError(f"Duplicate URL: {entry['url']}")
        if entry.get("crdt") not in CRDT or entry.get("status") not in STATUSES:
            raise ValueError(f"Bad metadata: {ident}")
        stage = entry.get("stage")
        if stage not in ("active", "beta", "archived"):
            raise ValueError(f"Invalid stage: {ident}")
        valid_states = {stage, "archived", "dead"} | ({"stale"} if stage != "archived" else set())
        if entry["status"] not in valid_states:
            raise ValueError(f"Inconsistent stage and status: {ident}")
        if entry.get("link_state") not in ("ok", "dead", "unchecked"):
            raise ValueError(f"Invalid link state: {ident}")
        if entry["link_state"] == "dead" and entry["status"] != "dead":
            raise ValueError(f"Dead link with non-dead status: {ident}")
        kind = entry.get("kind", "project")
        if kind not in ("project", "resource"):
            raise ValueError(f"Invalid kind: {ident}")
        if kind == "resource" and entry["status"] == "stale":
            raise ValueError(f"Resource cannot be marked stale by repository activity: {ident}")
        repo = entry.get("repo")
        if repo is not None:
            if not isinstance(repo, str) or not REPO.fullmatch(repo):
                raise ValueError(f"Bad GitHub repository: {ident}")
            if kind == "project" and repo.casefold() in seen_repos:
                raise ValueError(f"Duplicate project repo: {repo}")
            if kind == "project":
                seen_repos.add(repo.casefold())
        if "github" in entry:
            metadata = entry["github"]
            if not repo or not isinstance(metadata, dict) or not isinstance(metadata.get("archived"), bool):
                raise ValueError(f"Invalid GitHub metadata: {ident}")
            try:
                pushed = datetime.fromisoformat(metadata["pushed_at"].replace("Z", "+00:00"))
                if pushed.tzinfo is None:
                    raise ValueError("missing timezone")
            except (KeyError, AttributeError, TypeError, ValueError) as exc:
                raise ValueError(f"Invalid push timestamp: {ident}") from exc
        for field in ("name", "license"):
            require_text(entry.get(field), f"{ident}.{field}")
        url_key(entry.get("source"))
        if "license_source" in entry:
            url_key(entry["license_source"])
        if "reviewed_on" in entry:
            if "license_source" not in entry:
                raise ValueError(f"Reviewed entry missing license source: {ident}")
            try:
                value = date.fromisoformat(entry["reviewed_on"])
                if value.isoformat() != entry["reviewed_on"]:
                    raise ValueError("not ISO date")
            except (ValueError, TypeError) as exc:
                raise ValueError(f"Invalid review date: {ident}") from exc
        if "license_scope" in entry:
            require_text(entry["license_scope"], f"{ident}.license_scope")
        for field in ("description", "sync"):
            values = entry.get(field)
            if not isinstance(values, dict):
                raise ValueError(f"Missing {field}: {ident}")
            for lang in LANGS:
                require_text(values.get(lang), f"{ident}.{field}.{lang}")
        seen_ids.add(ident)
        seen_urls.add(key)
    if any(n == 0 for n in counts.values()):
        raise ValueError("Empty categories: " + ", ".join(k for k, n in counts.items() if not n))
    return data


def cell(value):
    return value.replace("|", r"\|").replace("\n", " ").strip()


def render(data, lang):
    ru = lang == "ru"
    categories = data["categories"]
    entries = data["entries"]
    counts = {c["id"]: sum(e["category"] == c["id"] for e in entries) for c in categories}
    published = [c for c in categories if counts[c["id"]]]
    intro = (
        "Курируемый каталог инструментов и материалов по local-first и offline-first разработке."
        if ru else "A curated list of tools and resources for local-first and offline-first software."
    )
    lines = [
        "# Awesome Local-First",
        "",
        "[English](README.md) · **Русский**" if ru else "**English** · [Русский](README.ru.md)",
        "",
        "[![Catalogue validation](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml/badge.svg)](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml)",
        "[![License: CC0](https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg)](LICENSE)",
        "[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)",
        "",
        intro, "",
        ("Данные на устройстве должны оставаться полезными без сети. Синхронизация — не обязательное условие для работы. "
         "Здесь можно сравнить подходы, а не только собрать закладки: у каждой записи есть сведения о конфликтах, синхронизации, лицензии и состоянии проекта."
         if ru else "Data should remain useful on the device even without a connection. Sync is not a prerequisite for getting work done. "
         "This list puts the practical differences next to the links: conflict handling, sync, licensing and maintenance."),
        "",
        (f"**{len(entries)} записей · {len(published)} категорий.**" if ru else f"**{len(entries)} entries · {len(published)} categories.**"),
        "",
        "## Содержание" if ru else "## Contents", "",
    ]
    lines.extend(f"- [{c[lang]}](#{c['id']}) ({counts[c['id']]})" for c in published)
    lines += [
        "- [Сравнение движков](docs/comparison.ru.md)" if ru else "- [Engine comparison](docs/comparison.md)",
        "- [Шаблоны offline-first](docs/offline-patterns.ru.md)" if ru else "- [Offline architecture patterns](docs/offline-patterns.md)",
        "- [Как дополнить каталог](CONTRIBUTING.md#ru)" if ru else "- [Contributing](CONTRIBUTING.md)",
        "- [План развития](ROADMAP.md)" if ru else "- [Roadmap](ROADMAP.md)",
        "",
        "## Обозначения" if ru else "## Legend", "",
        ("**CRDT:** yes — встроены, no — не предусмотрены, optional — отдельная интеграция, unknown — не подтверждено, n/a — неприменимо."
         if ru else "**CRDT:** yes — built in; no — not built in; optional — integration; unknown — not confirmed; n/a — not applicable."),
        "",
        ("**Sync:** модель синхронизации, а не гарантия полноценной офлайн-работы. Лицензия относится к указанному репозиторию или компоненту; сервисы могут иметь другие условия."
         if ru else "**Sync:** the replication model, not a guarantee of full offline operation. Licenses refer to the linked component; hosted products may have separate terms."),
        "",
        ("**Status:** active — недавняя активность или актуальный материал, beta — экспериментальная стадия или черновик, stale — у проекта не было push более 365 дней, archived — архивирован, dead — ссылка возвращает 404/410. Это ориентиры, не оценка качества."
         if ru else "**Status:** active — recent activity or current reference; beta — experimental or draft; stale — project has no push for over 365 days; archived — retired; dead — link returned 404/410. These are signals, not quality ratings."),
        "",
        ("Источники метаданных доступны в [JSON](data/entries.json). Неизвестные данные обозначаются как unknown."
         if ru else "See [the JSON catalogue](data/entries.json) for metadata sources. Unknown values stay unknown."),
        "",
    ]
    for cat in published:
        lines += [f'<a id="{cat["id"]}"></a>', "", f"## {cat[lang]}", "",
                  "| Название | Описание | CRDT | Sync | Лицензия | Статус |" if ru
                  else "| Name | Description | CRDT | Sync | License | Status |",
                  "| --- | --- | --- | --- | --- | --- |"]
        for e in sorted((e for e in entries if e["category"] == cat["id"]), key=lambda e: e["name"].casefold()):
            values = [f"[{cell(e['name'])}]({e['url']})", e["description"][lang], e["crdt"], e["sync"][lang], e["license"], e["status"]]
            lines.append("| " + " | ".join(cell(v) for v in values) + " |")
        lines.append("")
    lines += [
        "## Участие" if ru else "## Contributing", "",
        ("Предложите ссылку или исправление — см. [правила](CONTRIBUTING.md#ru). PR на русском или английском приветствуются."
         if ru else "Found something missing or misleading? See [CONTRIBUTING.md](CONTRIBUTING.md). PRs in either English or Russian are welcome."),
        "",
        "## Лицензия" if ru else "## License", "",
        ("Содержимое каталога доступно по [CC0 1.0](LICENSE). Условия лицензирования сторонних проектов не меняются."
         if ru else "The catalogue's original material is dedicated to the public domain under [CC0 1.0](LICENSE). Third-party projects retain their own licenses."),
        "",
        ("Хочется, чтобы выбирать архитектуру было проще, чем искать её по закладкам." if ru
         else "The point is to spend less time digging through bookmarks and more time building offline-capable software."),
        "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail if a README differs from the catalogue")
    args = parser.parse_args()
    data = validate(json.loads(DATA.read_text(encoding="utf-8")))
    stale = []
    for lang, filename in (("en", "README.md"), ("ru", "README.ru.md")):
        path = ROOT / filename
        expected = render(data, lang)
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                stale.append(filename)
        else:
            path.write_text(expected, encoding="utf-8")
    if stale:
        parser.exit(1, "Run python scripts/render.py: " + ", ".join(stale) + "\n")


if __name__ == "__main__":
    main()
