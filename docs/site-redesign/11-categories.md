# Stage 11 — Category taxonomy and field pages

## Outcome

The category index and individual category pages have been rebuilt as navigable sections of the Local-First Field Atlas. The nine categories are presented as a numbered taxonomy, while each field page provides context and a direct route back into the filtered catalogue.

## Taxonomy index

- Introduces the category map with a short explanation of its purpose.
- Shows the number of fields and total indexed entries from the source dataset.
- Lists every category in dataset order with a stable ordinal, entry count and clear navigation affordance.
- Provides a direct link to the full catalogue.

## Individual category pages

- Adds a breadcrumb back to the taxonomy.
- Gives each category a concise bilingual explanation based on the category's actual scope.
- Shows indexed and active project counts calculated from the dataset.
- Keeps project entries in the shared Stage 09 card component.
- Adds a route into the homepage catalogue with the category filter preselected.
- Adds previous/next category navigation, wrapping at the ends of the taxonomy.
- Includes an explicit empty state if a category has no entries.

## Data and behaviour

No category schema changes were made. Category IDs, static path generation and the existing project dataset remain the source of truth. Category counts and active counts are calculated at build time. English and Russian copy uses the existing `data-en` / `data-ru` localization mechanism.

## Validation status

Source-level checks confirmed all nine category IDs are represented by the dataset-driven index, the category pages retain static path generation and the shared project card component, and the previous/next links are generated from the same category array. Automated build, route checks, browser testing, responsive screenshots and accessibility checks remain scheduled for stage 19.
