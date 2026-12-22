# Website redesign — Stage 05: Responsive foundation

**Status:** implemented  
**Working PR:** #31 — Complete website redesign: Local-First Field Atlas

## Scope

This stage establishes shared responsive behaviour across the existing pages and reusable shell. It does not redesign the homepage or individual catalogue components; those remain in their scheduled stages.

## Delivered

- Normalized the main content width and page gutters across desktop, tablet and mobile.
- Added explicit layout breakpoints for 1024px, 760px, 520px and 360px.
- Defined a deliberate mobile header order: brand and utilities on the first row, horizontally scrollable primary navigation on the second.
- Added scroll snapping and touch scrolling for the mobile navigation row.
- Changed catalogue cards to a single-column layout at tablet/mobile widths.
- Made filters collapse from multi-column desktop controls to two columns on compact tablets and one column on narrow phones.
- Prevented common flex/grid children, labels, metadata and descriptions from forcing horizontal page overflow.
- Kept comparison data readable in a contained horizontal-scroll region instead of shrinking table columns until they become unusable.
- Adapted hero artwork, statistics, detail grids, category tiles, collection panels and footer layout for narrow screens.
- Set 44px minimum touch targets for primary interactive controls on coarse pointers.
- Removed hover-lift behaviour on touch devices and retained reduced-motion support.

## Responsive behaviour

| Range | Layout intent |
|---|---|
| Wide desktop | Full navigation, editorial two-column hero, multi-column catalogue |
| 1024px and below | Reduced gutters, compact hero and two-column catalogue |
| 760px and below | Two-row header, horizontally scrollable navigation, single-column catalogue |
| 520px and below | Single-column filters and detail grids, compact hero and stacked footer |
| 360px and below | Tightened controls and typography while preserving a 320px minimum viewport |

## Compatibility

- Existing Astro markup, route structure, search/filter scripts and data model remain unchanged.
- No new dependencies, external assets or runtime services.
- Existing language/theme controls retain their IDs.
- Comparison uses intentional local horizontal scrolling; the page itself should not scroll horizontally.

## Acceptance checklist

- [x] Shared responsive breakpoints and container rules.
- [x] Header and navigation adapt to narrow screens.
- [x] Catalogue, filters, detail, category and collection layouts adapt.
- [x] Comparison table remains readable through contained horizontal scrolling.
- [x] Touch targets are enlarged for coarse pointers.
- [x] Hover and motion preferences are respected.
- [ ] Physical-device/browser verification — deferred to stage 19.
