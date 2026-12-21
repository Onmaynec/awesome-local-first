# Stage 07 — Search

## Goal

Make catalogue search easier to discover and operate without changing its local-first architecture or public URL contract.

## Changes

- Renamed the field label to “Search the index” / “Поиск по каталогу”.
- Added a short explanation of the indexed content: names, descriptions, sync models and technologies.
- Added a visible `/` keyboard hint. Pressing `/` focuses search when the user is not already typing in an input, textarea, select or editable region.
- Added a contextual clear action inside the search field. It appears only while a query is present and is localized with the active language.
- `Escape` clears the active search query when the search field has focus; focus remains in the field.
- Added a dedicated empty-results state with a clear-search action. Clearing the query does not reset category, status, CRDT, licence or sorting choices.
- Kept the existing normalized, case-insensitive, multi-term matching and optional relevance ranking.
- Preserved URL query synchronization, browser back/forward restoration, local-only indexing, and the existing catalogue data source.

## Accessibility and responsive behaviour

- Search explicitly identifies the results region through `aria-controls`.
- The hint is associated with the input through `aria-describedby`.
- The clear action has a localized accessible name.
- Keyboard shortcuts avoid intercepting keystrokes while the user is editing another field or contenteditable region.
- Search controls and the empty state adapt to the existing mobile breakpoints.

## Scope boundaries

This stage improves query entry and search feedback only. Filter semantics, sorting behaviour and their broader interaction design remain in stage 08. Project-card redesign remains in stage 09.

## Validation

Reviewed the current Astro markup, client-side search flow, URL state handling and responsive stylesheet before editing. Automated build, browser interaction and accessibility checks remain scheduled for stage 19; they are not claimed as run in this stage.