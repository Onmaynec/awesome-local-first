# Stage 09 — Project cards

## Outcome

Project cards now behave as compact editorial index entries rather than elevated SaaS tiles. The shared `ProjectCard.astro` component is used by the homepage catalogue and individual category pages.

## Information hierarchy

1. Category and maintenance status provide quick orientation.
2. A small entry identifier precedes the project name.
3. The bilingual description carries the main explanatory content.
4. License, CRDT support and synchronization model are grouped as technical facts.
5. A repository identifier is shown when the dataset provides one.
6. Project and evidence links are separated from save/compare actions.

## Compatibility

The component retains the `data-entry`, `data-name`, `data-pushed`, `data-category`, `data-status`, `data-crdt`, `data-license` and `data-search` hooks consumed by the existing catalogue script. Save and compare controls keep their existing `data-save` and `data-compare` attributes, IDs are unchanged, and category pages omit interactive controls because they do not load the homepage discovery script.

External destinations are restricted to HTTP(S) URLs. Evidence links are omitted when no safe source URL is present.

## Scope

This stage changes project-card presentation and reuses it on category detail pages. Catalogue layout, category index design, project detail pages, comparison and collection workflows remain assigned to their later stages.

## Integration cleanup

During integration, the homepage script was found to contain literal escaped line-break sequences between JavaScript statements. These were normalized to actual line breaks so the script remains parseable; no discovery behaviour or selectors were changed.

## Validation status

Markup and existing JavaScript selectors were reviewed against the current branch. Automated Astro build, browser interaction checks, responsive screenshots and accessibility verification remain scheduled for stage 19.
