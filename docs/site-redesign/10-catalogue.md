# Stage 10 — Catalogue discovery workspace

## Outcome

The homepage catalogue is now structured as a dedicated discovery workspace within the Local-First Field Atlas. The redesign clarifies the sequence from orientation, to category browsing, to filtering, to result review.

## Composition

- An editorial catalogue introduction explains what the index covers and presents the total number of indexed projects.
- A compact category rail provides direct routes into the taxonomy, with stable numbering and per-category counts.
- Search occupies the full first row of the discovery console.
- Category, maintenance status, CRDT, license and sort controls form a separate filter row.
- Active filter chips remain directly below the controls and continue to remove individual constraints or clear all constraints.
- Saved-only and comparison actions are grouped separately from export and share actions.
- A dedicated result line precedes the project grid; the live count is still updated by the existing filter routine.

## Responsive behaviour

The filter controls use six columns on wide screens, three columns on intermediate screens and two columns on compact tablets. On narrow phones they become a single-column stack with labels aligned beside their controls. The category rail becomes a horizontally scrollable, touch-friendly index. The project grid remains three, two and one columns across the corresponding layouts.

## Behaviour preserved

No filter IDs or query parameter names were changed. Search, category/status/CRDT/license filtering, sorting, URL synchronization, browser history, active filter chips, saved-only mode, comparison selection, copy-link and JSON/CSV export continue to use their existing JavaScript handlers. The existing `#results` live region remains unique and is updated by the existing filtering routine.

## Validation status

The markup changes were checked for preserved IDs, a single results live region and intact script hooks. CSS breakpoints and control grouping were reviewed against the current stylesheet. Automated Astro build, browser interaction testing, responsive screenshots and accessibility checks remain scheduled for stage 19.
