# Website redesign — Stage 03: Design system

**Status:** implemented foundation  
**Branch / PR:** `redesign/stage-02-visual-direction` / PR #31  
**Scope:** canonical design tokens, component contracts and contrast checks. Page compositions remain unchanged until their scheduled stages.

## Design-system principles

- Semantic tokens describe purpose; components must not hard-code palette values.
- Light and dark themes are authored independently, not produced by mechanically inverting colours.
- Spacing, typography, radii and layout widths use shared scales.
- Focus, hover, selected, disabled and error states are part of the system.
- Existing site behaviour is preserved while components migrate incrementally in later stages.

## Token source

The canonical CSS tokens live in `site/src/styles/tokens.css`, imported by the existing catalogue stylesheet. They use the `--atlas-` namespace so the current interface is not unexpectedly recoloured midway through the staged redesign. Stage 04 onward will migrate the shared shell and components onto these tokens; legacy aliases can then be removed safely.

## Colour roles

| Role | Light | Dark | Usage |
|---|---|---|---|
| Canvas | `#F3F1EA` | `#111715` | Page background |
| Surface | `#FBFAF6` | `#19221E` | Cards, inputs, panels |
| Surface raised | `#EAE8DF` | `#222D27` | Secondary surfaces |
| Text | `#1B2420` | `#EDF1E9` | Main text |
| Muted text | `#626D66` | `#A5B0A7` | Supporting text |
| Border | `#D5D8CE` | `#354239` | Dividers and outlines |
| Identity | `#315B4A` | `#A5C8B2` | Links and primary actions |
| Signal | `#D66A45` | `#F09A75` | Decorative emphasis, never sole status indicator |

Signal colour is reserved for non-essential accents; it is not approved for small text on the canvas. Status must always include a text label or other non-colour cue.

## Typography scale

- Display: responsive 48–88px, editorial serif stack.
- Page title: responsive 36–64px, compact line-height.
- Section title: 28–40px.
- Card title: 19–22px.
- Body: 16px / 1.6–1.7.
- Supporting: 14px / 1.5.
- Metadata: 12–13px; use monospace only for genuinely technical values.
- Numeric data: tabular numerals.

Use system font stacks only. No remote fonts or new font dependencies.

## Spacing and geometry

Use the 4px base spacing scale: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80 and 96px. Main content max width is 1200px; reading measure should remain around 65–75 characters. Standard control height is 44px, with a minimum 44px touch target on mobile. Use 4–8px radii for controls and compact data surfaces; 10–16px for larger panels. Avoid shadows where a border and spacing provide sufficient hierarchy.

## Component contracts

- **Button:** primary, secondary and quiet variants; consistent 44px minimum height; explicit focus-visible, hover, disabled and pressed states.
- **Input/select:** visible persistent label, 44px minimum height, clear border, matching focus ring; placeholder is supplementary only.
- **Project card:** category and status first; project name and summary dominate; technical metadata follows; external/source actions are secondary.
- **Status:** text label plus optional colour/shape cue; never colour alone.
- **Filter group:** search first, related filters grouped, active selections visible, reset available.
- **Data table:** clear row/column headers, aligned values, visible separators and intentional horizontal overflow on narrow screens.
- **Navigation:** semantic landmarks, current-page indication, keyboard access and a visible focus ring.
- **Panels:** surface and border define hierarchy; shadows are optional and subtle.

## Interaction states

Every interactive component must define default, hover, focus-visible, active/pressed, disabled and (where applicable) invalid and selected states. Focus must not be removed. Reduced-motion preferences disable non-essential transitions and smooth scrolling.

## Contrast validation

WCAG 2.2 AA targets:
- Normal text: at least 4.5:1.
- Large text: at least 3:1.
- Meaningful component boundaries and graphical indicators: at least 3:1 against adjacent colours.

Calculated palette checks for the core text pairs:

| Pair | Contrast |
|---|---:|
| Light text / canvas | 14.08:1 |
| Light muted text / canvas | 4.77:1 |
| Light identity / canvas | 6.82:1 |
| Dark text / canvas | 17.38:1 |
| Dark muted text / canvas | 8.10:1 |
| Dark identity / canvas | 9.94:1 |

These calculations cover the listed solid colour pairs only. They do not certify every component state, border, overlay, image, or text placed on a gradient. Stage 19 must run a full interface audit with automated and manual checks.

## Acceptance criteria

- Tokens exist in one canonical stylesheet and are imported by the site.
- Both themes have explicit semantic values.
- Typography, spacing, geometry and component rules are documented.
- Core text pairings meet AA contrast targets.
- Existing visual output and functionality are not unintentionally changed by token introduction.
- No dependencies, network font requests or runtime services are added.
