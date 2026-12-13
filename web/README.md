# Web catalogue · v0.1.0

The bilingual static catalogue uses the existing validated `data/entries.json` as its only data source. It has no frontend runtime dependencies, external fonts, tracking or API keys.

## Local preview

From the repository root:

```sh
python scripts/build_web.py
python -m http.server 8000 --directory site-dist
```

Visit http://localhost:8000. Opening the HTML directly is not supported because browsers restrict fetch on file URLs.

## Deployment

In repository Settings → Pages, select **GitHub Actions** as the source. The Web catalogue workflow builds and publishes on main, on manual dispatch, and after a successful Weekly link check. Pull requests build and validate only. The expected project URL is https://onmaynec.github.io/awesome-local-first/.

## Scope

Search (both languages), category / status / CRDT / license filters, name / recent push sorting, source links, responsive layout, dark/light themes, local bookmarks and JSON download. Status is a maintenance signal, not a quality rating. Saved items and preferences stay in this browser. Full offline/PWA and side-by-side comparison are planned separately.

## Checks

```sh
python scripts/render.py --check
python -m unittest discover -s tests -p test_web.py -v
node --check web/app.js
```
