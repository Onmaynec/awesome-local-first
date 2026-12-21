# Website redesign — Stage 04: Shared page shell

**Status:** implemented  
**Working PR:** #31 — Complete website redesign: Local-First Field Atlas

## Delivered

- Added reusable `SiteHeader.astro` and `SiteFooter.astro` components.
- Replaced duplicated homepage and discovery-page header/footer markup with the shared components.
- Kept existing page-specific content, scripts, metadata, offline status and skip links intact.
- Added active-page navigation semantics using `aria-current="page"`.
- Added a consistent footer navigation landmark and external source link.
- Added responsive navigation behaviour: on narrow screens, the primary navigation becomes a horizontally scrollable link row rather than wrapping into a crowded multi-line header.
- Added focus-visible and active navigation styling.

## Architecture

The homepage and all pages using `Discovery.astro` now share the same shell components. Category and project detail pages inherit the same header and footer through the Discovery layout. The language and theme controls retain their existing IDs so existing page scripts continue to work without a behavioural rewrite in this stage.

## Compatibility

- Astro static generation and the configured `/awesome-local-first` base path are retained.
- Header links continue to use `import.meta.env.BASE_URL`.
- Active-link detection normalizes the configured base path, so it works both in local development and in the GitHub Pages deployment.
- Existing PWA/offline component remains in its previous page-specific location.
- No dependencies or external assets were added.

## Acceptance checklist

- [x] One shared header component.
- [x] One shared footer component.
- [x] Homepage migrated to the shared shell.
- [x] Discovery layout migrated to the shared shell.
- [x] Category, project, compare and collection pages inherit the shell through Discovery.
- [x] Active navigation is exposed semantically.
- [x] Mobile navigation has a deliberate overflow behaviour.
- [x] Existing language/theme control IDs preserved.
- [ ] Build and browser verification — deferred to the quality stage; CI status must be checked before release.
