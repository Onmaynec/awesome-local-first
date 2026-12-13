# Web catalogue v0.2.0

Static Astro site. The sole source of catalogue data is ../data/entries.json.
All entries are rendered to HTML at build time; search and filters work locally
in the browser. English/Russian and light/dark preferences are stored on device.
No account, analytics, CDN fonts or backend. Favorites and up to four comparison selections are stored locally. Each entry has a static detail page. JSON and CSV export the current filtered results; CSV guards against formula injection. Offline caching remains a future milestone.

## Development

From the repository root:

    cd site
    npm install
    npm run dev
    npm test
    npm run build
    python check_build.py
    npm run preview

Requires Node.js 22 and Python 3.12 for the build smoke test.
The site is served under /awesome-local-first/. Dependency lockfile is not yet
committed; npm install resolves the supported Astro 5 range.

## Publishing

In repository Settings → Pages → Build and deployment, select GitHub Actions
as the source, then run the Web catalogue workflow on main. Builds validate
the existing catalogue before publishing. The workflow runs on main pushes,
manual dispatch and daily to pick up automated catalogue changes.

Expected URL: https://onmaynec.github.io/awesome-local-first/

Pull requests build and verify the site but never deploy. The existing README
generation and validation remain unchanged. For data updates, edit the JSON
and regenerate both README files as before.
