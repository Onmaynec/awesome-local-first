# Website redesign — Stage 06: Homepage

**Status:** implemented  
**Working PR:** #31 — Complete website redesign: Local-First Field Atlas

## Direction

The homepage now acts as the opening spread of an editorial field guide, not a generic SaaS landing page. The composition introduces the local-first idea, explains the relationship between device data and optional synchronization, and gives visitors a direct map into the catalogue taxonomy.

## Delivered

- Replaced the previous generic hero with a stronger editorial headline, concise value proposition and clear catalogue/contribution actions.
- Added a technical field-plate illustration that communicates three principles: local data first, synchronization when ready, and optional peer connectivity.
- Added a small folio/index label derived from the number of catalogue categories.
- Rebuilt the overview metrics as a restrained editorial strip using the existing data-derived counts.
- Added a category atlas directly below the hero, with numbered taxonomy entries and data-derived project counts.
- Kept all category names and new homepage copy bilingual through the existing `data-en` / `data-ru` mechanism.
- Preserved existing catalogue markup, IDs, search/filter/sort logic, URL state, favourites, comparison, exports and offline status.
- Kept the existing header/footer components and responsive foundation.
- Added responsive layouts for the hero diagram, metrics and category index, including reduced-motion handling.

## Implementation notes

- Data remains sourced from `data/entries.json`; no category counts or catalogue totals are hard-coded.
- The illustration is CSS/HTML only: no external images, fonts, scripts or runtime dependencies.
- Existing catalogue controls and script selectors were intentionally left intact.

## Acceptance checklist

- [x] Distinct editorial homepage composition.
- [x] Local-first concept explained visually and in text.
- [x] Category atlas with live counts and working category links.
- [x] Existing catalogue and interactive behaviour preserved.
- [x] English and Russian strings supplied for new homepage content.
- [x] Responsive rules for tablet and mobile.
- [ ] Browser visual regression and interaction testing — stage 19.
