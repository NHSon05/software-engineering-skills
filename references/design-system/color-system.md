# Semantic color and theme system

**Classification:** Independent senior design-system engineering standard; complementary to Chapter 11, not a named pattern from the book.

## Problem
Inconsistent foreground, background and status colors reduce hierarchy and readability.

## When to choose it
When selecting a palette, configuring light/dark themes or styling interactive states.

## Implementation procedure
1. Reuse approved palette ramps.
2. map surface, text, border, action and feedback roles.
3. define state pairs and contrast checks for each theme.

## When not to choose it
Do not choose arbitrary hex values per component or make status meaning depend only on hue.

## Example: education software
Use color.feedback.error.text and color.feedback.error.surface for validation rather than a hardcoded red.

## Senior engineering rules
### Color roles
Primitives: brand, neutrals and feedback ramps. Semantic groups: surface (canvas, subtle, raised), text (primary, secondary, muted, inverse), border (default, strong, focus), action (primary, secondary, destructive), feedback (success, warning, error, info). Add roles only for a demonstrated purpose.
### State pairs
Define foreground/background together for resting, hover, pressed, selected, disabled and focus-visible where relevant. Use the same semantic roles in all themes, with different resolved values. For status, include a label, icon or other non-color signal.
### Accessibility
Test the actual rendered foreground and background, including transparency/overlays and hover/focus states. For web text under WCAG 2.2 AA SC 1.4.3, normal text generally requires 4.5:1; large text requires 3:1, subject to documented exceptions. Do not round a failing ratio upward. Check the applicable non-text contrast and focus criteria separately. Never certify the whole UI from palette numbers alone.
### Design and code
Figma: create a color primitive collection and semantic aliases with modes when appropriate. Code: consume semantic CSS variables or existing theme APIs; in Tailwind, map design tokens into existing utilities instead of adding arbitrary hex utilities at each call site. Keep brand artwork and externally supplied data colors separate with justified exceptions.

## Acceptance test
- [ ] Measure applicable contrast for actual foreground/background combinations in supported themes and inspect focus/error states.
- [ ] Record evidence, outstanding risks and any justified system exceptions.

## Reference
Related source: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum. Practical requirements and examples are independently authored; adopt the existing product design language.
