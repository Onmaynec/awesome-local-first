"""Weekly link and maintenance check. No network calls on pull requests."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
from urllib.parse import urldefrag

import requests

from render import DATA, ROOT, url_key, validate

UA = "awesome-local-first-link-check/1.0 (+https://github.com/Onmaynec/awesome-local-first)"
TIMEOUT = (8, 15)


def probe_link(url, session=requests):
    """Return health, detail and final URL. Retry once on transient failures."""
    transient = (408, 500, 502, 503, 504)
    for attempt in range(2):
        try:
            with session.head(url, timeout=TIMEOUT, allow_redirects=True,
                              headers={"User-Agent": UA}) as response:
                code, final = response.status_code, response.url
            if not 200 <= code < 400:
                # A HEAD failure or 404 is not proof that the GET URL is dead.
                with session.get(url, timeout=TIMEOUT, allow_redirects=True, stream=True,
                                 headers={"User-Agent": UA}) as response:
                    code, final = response.status_code, response.url
            if code in transient and attempt == 0:
                continue
            if code in (404, 410):
                return "dead", str(code), final
            if 200 <= code < 400:
                return "ok", str(code), final
            # 429 and 403 are deliberately not retried.
            return "unknown", str(code), final
        except (requests.Timeout, requests.ConnectionError) as exc:
            if attempt == 1:
                return "unknown", type(exc).__name__, None
        except requests.RequestException as exc:
            return "unknown", type(exc).__name__, None


def classify_link(url, session=requests):
    state, detail, _ = probe_link(url, session)
    return state, detail


def redirect_note(url, final):
    # HTTP never checks fragment anchors; don't report them as redirects.
    if not isinstance(final, str) or not final:
        return None
    try:
        changed = url_key(urldefrag(url).url) != url_key(urldefrag(final).url)
    except ValueError:
        return "Invalid redirect destination"
    if changed or (url.startswith("https:") and final.startswith("http:")):
        return f"redirect → {final}"
    return None


def check_sources(entries, workers=6, session=requests):
    """Check additional evidence links once each, without altering project status."""
    primary = {urldefrag(entry["url"]).url for entry in entries}
    sources = {}
    for entry in entries:
        for field in ("source", "license_source"):
            if value := entry.get(field):
                url = urldefrag(value).url
                if url not in primary:
                    sources.setdefault(url, []).append(f"{entry['name']} ({field})")
    urls = list(sources)
    findings = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for url, (state, detail, final) in zip(urls, pool.map(lambda url: probe_link(url, session), urls)):
            notes = [] if state == "ok" else [f"{state}: {detail}"]
            if redirect := redirect_note(url, final):
                notes.append(redirect)
            if notes:
                findings.append(f"- Source {url} ({', '.join(sources[url])}): " + "; ".join(notes))
    return len(urls), findings


def github_metadata(repo, session=requests):
    headers = {"User-Agent": UA, "Accept": "application/vnd.github+json"}
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    try:
        r = session.get(f"https://api.github.com/repos/{repo}", headers=headers, timeout=TIMEOUT)
        if r.status_code != 200:
            return None, f"GitHub API {r.status_code}"
        info = r.json()
        pushed = datetime.fromisoformat(info["pushed_at"].replace("Z", "+00:00"))
        return {"archived": bool(info["archived"]), "pushed_at": pushed.isoformat()}, None
    except (requests.RequestException, ValueError, KeyError, TypeError) as exc:
        return None, f"GitHub API {type(exc).__name__}"


def inspect_entry(entry, now, session=requests):
    entry = dict(entry)
    previous = entry["status"]
    link, detail, final = probe_link(entry["url"], session)
    notes = []
    if link != "ok":
        notes.append(f"URL {link}: {detail}")
    if redirect := redirect_note(entry["url"], final):
        notes.append(redirect)
    # Reuse the last known metadata when GitHub is rate limited or unavailable.
    meta = entry.get("github")
    is_project = entry.get("kind", "project") == "project"
    if is_project and (repo := entry.get("repo")):
        fresh, error = github_metadata(repo, session)
        if fresh is not None:
            meta = fresh
            entry["github"] = meta
        else:
            notes.append(error)
    old_link = entry.get("link_state", "unchecked")
    entry["link_state"] = old_link if link == "unknown" else link
    if entry["link_state"] == "dead":
        status = "dead"
    elif entry["stage"] == "archived" or (is_project and meta and meta["archived"]):
        status = "archived"
    elif is_project and meta and now - datetime.fromisoformat(meta["pushed_at"]) > timedelta(days=365):
        status = "stale"
    elif link == "unknown" and previous == "dead":
        status = "dead"
    else:
        status = entry["stage"]
    entry["status"] = status
    if previous != status:
        notes.append(f"{previous} → {status}")
    if status in ("stale", "archived") and status != previous:
        notes.append(f"Review {status} classification")
    return entry, notes, final if link == "ok" else None


def update_entry(entry, now, session=requests):
    updated, notes, _ = inspect_entry(entry, now, session)
    return updated, notes


def redirect_collisions(resolved):
    """Report distinct catalogue links resolving to the same successful URL."""
    destinations = {}
    for entry, final in resolved:
        if not isinstance(final, str) or not final:
            continue
        try:
            # Fragments distinguish resources on one document. HTTP may omit
            # them, so retain the requested fragment unless a redirect supplied one.
            if not urldefrag(final).fragment and urldefrag(entry["url"]).fragment:
                final = f"{urldefrag(final).url}#{urldefrag(entry['url']).fragment}"
            key = url_key(final)
        except ValueError:
            continue
        destinations.setdefault(key, []).append((entry, final))
    rows = []
    for group in destinations.values():
        if len(group) < 2:
            continue
        entries = ", ".join(f"{e['name']} ({e['url']})" for e, _ in group)
        rows.append(f"- Possible duplicate destination {group[0][1]}: {entries}")
    return rows


def atomic_write(path, text):
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(text, encoding="utf-8")
    temp.replace(path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--report", type=Path, default=ROOT / "report.md")
    parser.add_argument("--workers", type=int, default=6, choices=range(1, 13))
    parser.add_argument("--check-sources", action="store_true", help="also check unique evidence and license URLs")
    args = parser.parse_args()
    data = validate(json.loads(args.data.read_text(encoding="utf-8")))
    now = datetime.now(timezone.utc)
    entries = []
    rows = []
    resolved = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for entry, notes, final in pool.map(lambda e: inspect_entry(e, now), data["entries"]):
            entries.append(entry)
            resolved.append((entry, final))
            if notes:
                rows.append(f"- {entry['name']} ({entry['url']}): " + "; ".join(notes))
    rows.extend(redirect_collisions(resolved))
    source_count, source_rows = check_sources(entries, args.workers) if args.check_sources else (0, [])
    data["entries"] = entries
    validate(data)
    # A missing server response never erases a known status.
    atomic_write(args.data, json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    report = [
        "# Link check / Проверка ссылок", "",
        f"Checked / Проверено: {now.date().isoformat()} (UTC)",
        f"Entries / Записи: {len(entries)}",
        f"Additional source URLs / Дополнительные ссылки-источники: {source_count}",
        f"Findings / Замечания: {len(rows) + len(source_rows)}", "",
    ]
    report.extend((rows + source_rows) or ["No findings / Замечаний нет."])
    atomic_write(args.report, "\n".join(report) + "\n")
    print(f"Checked {len(entries)} entries and {source_count} additional source URLs; "
          f"{len(rows) + len(source_rows)} findings.")


if __name__ == "__main__":
    main()
