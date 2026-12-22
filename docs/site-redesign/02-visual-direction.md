# Website redesign — Stage 02: Visual direction

**Status:** proposed design direction  
**Scope:** concept and visual language only. No production UI changes in this stage.  
**Product:** Awesome Local-First — a curated technical directory for software that keeps data useful on the user's device.

## 1. Design concept: The Local-First Field Atlas

The site should feel like a well-edited technical field guide: part engineering reference, part ecosystem atlas. It is not a SaaS landing page, a generic component gallery, or a clone of a GitHub README.

The visual metaphor is an atlas of a technical landscape. Categories are territories; projects are indexed entries; metadata is field notation; comparison is a side-by-side inspection table. The interface should make a large and nuanced ecosystem feel navigable, trustworthy, and calm.

**Core idea:** *Understand the landscape. Choose your building blocks.*

## 2. Audience and primary jobs

The main audience is developers and technical decision-makers evaluating local-first and offline-first technologies.

The site must help them:
1. Understand what local-first means without reading a long essay.
2. Find relevant projects quickly by category, capabilities, maintenance and license.
3. Inspect a project's trade-offs and evidence instead of relying on marketing claims.
4. Compare a small set of candidates.
5. Save, share and export research without creating an account.

The catalogue is the product. The homepage introduces it, but must not hide it behind decorative marketing content.

## 3. Brand personality

- **Editorial:** clear hierarchy, deliberate typography, concise language.
- **Technical:** precise labels, visible metadata, stable alignment and useful density.
- **Independent:** neutral presentation, no inflated claims or arbitrary rankings.
- **Human:** readable, welcoming and understandable without being playful or childish.
- **Durable:** restrained visual effects; the interface should age well.

Avoid: neon hacker aesthetics, excessive gradients, glassmorphism, oversized rounded cards, dashboard-like chrome, decorative motion, fake metrics, and vague marketing slogans.

## 4. Visual language

### Colour

Use a warm, low-glare paper-and-ink foundation with a restrained forest-green identity and a small burnt-orange signal colour. Colour must carry meaning, not decoration.

| Token | Light | Dark | Purpose |
|---|---|---|---|
| Canvas | `#F3F1EA` | `#111715` | Main page background |
| Surface | `#FBFAF6` | `#19221E` | Cards and controls |
| Raised surface | `#EAE8DF` | `#222D27` | Secondary panels |
| Ink | `#1B2420` | `#EDF1E9` | Primary text |
| Muted ink | `#66716A` | `#A5B0A7` | Supporting text |
| Rule | `#D5D8CE` | `#354239` | Borders and dividers |
| Identity | `#315B4A` | `#A5C8B2` | Links and primary actions |
| Signal | `#D66A45` | `#F09A75` | Small highlights and focus accents |

These are concept tokens, not a claim of completed contrast validation. Stage 03 must test and tune every foreground/background pairing, including hover, focus, disabled, and status states. Status colours must not be the only way to communicate status.

### Typography

Use a deliberate three-part type system without adding remote font dependencies:

- **Display / editorial headings:** a restrained system serif stack (Georgia with platform fallbacks). This gives the atlas identity a recognisable voice.
- **Interface / body:** system sans-serif stack for high legibility and consistent controls.
- **Metadata / technical labels:** system monospace for IDs, dates, version-like values and compact data labels.

Use tabular numerals for counts and comparison values. Keep body copy comfortably readable; avoid tiny uppercase labels for essential information. Headings should be expressive but never force awkward wrapping on mobile.

### Shape, line and texture

- Prefer square or lightly rounded geometry (roughly 3–8px) for the directory and its controls.
- Use thin rules, index marks, section numbers and restrained grid structures to express the atlas metaphor.
- Reserve larger radii for genuinely distinct feature panels, not every component.
- If paper grain or grid texture is used, keep it subtle, static, and optional under reduced-motion settings.
- Do not use shadows as the primary means of separating content; use spacing, surface contrast and borders first.

## 5. Signature visual elements

1. **Atlas masthead:** a compact wordmark and clear navigation, with the catalogue always one click away.
2. **Field-note hero:** editorial headline, one short explanation, a prominent search entry point and a custom static ecosystem diagram. The diagram should explain relationships (device, local storage, sync/peers) rather than act as abstract decoration.
3. **Taxonomy rail:** categories presented as a navigable index with counts and concise descriptions.
4. **Project index cards:** consistent title, category, maintenance signal, short description, and key technical facts. Each card should be scannable in seconds.
5. **Evidence-first detail:** source links and caveats are easy to find; unknown values remain explicitly unknown.
6. **Comparison sheet:** projects arranged as columns and technical attributes as rows, with meaningful differences easy to scan.

## 6. Page composition

### Homepage
- Masthead and navigation.
- A compact editorial introduction with an immediately visible search field.
- A clear catalogue entry point and factual collection statistics.
- Category index / taxonomy preview.
- A small "how to read this catalogue" note that explains status, CRDT and sync semantics.
- The catalogue itself begins early in the page; do not make users scroll through a large promotional hero.

### Catalogue
- Search is the dominant control.
- Filters are grouped and understandable, with active filters visible and removable.
- Results count and sort mode remain visible.
- Cards prioritise project name and description, then category/status, then license/CRDT/sync.
- Favourites and compare actions are present but visually secondary to opening the project.

### Project detail
- Project name, category and maintenance state at the top.
- Clear summary and direct upstream link.
- Technical attributes grouped into readable sections.
- Evidence, caveats and related projects are distinct.
- Never invent missing data or imply that "active" means high quality.

### Categories
- A useful overview with descriptions and counts, not just a wall of pills.
- Category detail pages explain the domain and list its projects in the same catalogue language.

### Comparison and collections
- Comparison should remain a data-first table with horizontal scrolling only when necessary.
- Collections should feel like saved research, with obvious export and sharing actions and clear local-storage boundaries.

## 7. Interaction principles

- Search and filter state should be shareable through URLs where already supported.
- Controls must have visible labels; placeholder text is not a label.
- Keyboard operation, visible focus, Escape behaviour where relevant, and logical tab order are required.
- Favourites, comparison and collection actions need clear selected and limit states.
- Empty, loading, offline, unavailable and error states must be designed, not left to browser defaults.
- Avoid hover-only information and interactions.
- Motion is functional and brief; respect `prefers-reduced-motion`.

## 8. Responsive direction

**Wide desktop:** editorial two-column introduction; a multi-column project grid; filters in a compact, well-aligned toolbar.

**Tablet:** collapse the introduction into a single column when the diagram or text becomes cramped; reduce grid columns; keep filters grouped rather than shrinking controls below usable sizes.

**Mobile:** single-column project list; search first; filters in a clearly labelled expandable panel or compact stacked layout; navigation becomes a simple accessible menu or horizontally scrollable link row; comparison remains readable with deliberate horizontal scrolling. Touch targets should be at least 44px.

Do not simply scale down desktop. Mobile is a separate composition with the same hierarchy.

## 9. Content voice

Use direct, factual language. Prefer "Sync model", "Maintenance status", "License", "Evidence" and "Last updated" over vague labels. Explain technical terms briefly when needed. Avoid unsupported claims such as "best", "fully offline", or "secure by default".

English and Russian must communicate the same meaning and fit their layouts. Avoid hard-coded widths that break when Russian strings are longer.

## 10. Non-negotiable product constraints

The redesign must preserve:
- `data/entries.json` as the single source of catalogue data.
- Static Astro generation and GitHub Pages deployment.
- Search, filters, sorting, shareable filter URLs and exports.
- Favourites, comparison (up to four projects), collections and backup/merge.
- English/Russian language switching and light/dark themes.
- PWA installation, offline snapshots, update flow and offline status.
- Existing validation and build checks.

No account requirement, analytics, third-party tracking, remote font dependency, or runtime backend is introduced by the redesign.

## 11. Acceptance criteria for the concept

The direction is successful when:
- A visitor understands the purpose of the directory in the first screen.
- Search and catalogue discovery are visually primary.
- A project card can be scanned without reading every line.
- Status, license, CRDT and sync are not conflated.
- The visual identity is recognisable without relying on a logo alone.
- Light and dark themes feel intentionally designed, not mechanically inverted.
- Mobile layouts are composed for touch and narrow viewports.
- The interface feels like a serious, maintained technical reference rather than a generic template.

## 12. Implementation sequence

This concept informs the next stages:
- **Stage 03:** turn the visual language into tested design tokens and component rules.
- **Stage 04:** establish the shared page shell and navigation.
- **Stages 06–15:** implement the page-specific compositions and interactions.
- **Stages 16–19:** theme, localisation, responsive and quality passes.
- **Stage 20:** final acceptance and release.

No production CSS or page markup is changed as part of this stage.
