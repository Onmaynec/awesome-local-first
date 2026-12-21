# Stage 08 — Filters and sorting

## Goal

Make combined catalogue filters legible, reversible and predictable while preserving the existing query-string contract.

## Changes

- Added an active-filter strip below the filter controls. It displays the current search query, category, status, CRDT, licence and non-default sort mode.
- Each active value is a removable chip. Removing one chip changes only that dimension and leaves the rest of the current selection intact.
- Added a contextual “Clear all” action to the active-filter strip.
- The main Reset control now communicates its state by becoming disabled when all public filter controls are already at their defaults.
- Active values are rendered from the selected option and localized label, rather than copied from untrusted query-string text.
- Kept combined category/status/CRDT/licence filtering as an AND operation and retained the existing name, relevance and recent-activity sort modes.
- Preserved URL parameter validation, canonical omission of the default name sort, browser history restoration and local-only filtering.

## Interaction details

- Removing the search chip clears only the query; all select values remain selected.
- Removing a select chip resets only that select.
- Removing the sort chip returns sorting to the default name order.
- Clear all resets query and select controls and returns sorting to name order.
- The separate saved-only toggle remains independent of public URL filters and is not silently cleared by individual chip actions.

## Scope boundaries

Project-card presentation and catalogue-wide layout remain in stages 09 and 10. Full keyboard, screen-reader and browser validation remains in stage 19.

## Validation

Reviewed the current filter parsing and serialization helpers, select controls, result filtering and URL synchronization before implementation. Confirmed the new UI is wired to the existing controls and that no literal escaped line breaks remain in the edited client script. Automated build and browser tests have not yet been run; they remain scheduled for stage 19.