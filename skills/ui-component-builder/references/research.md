# Research: design systems and atomic design

Checked on 2026-12-28.

## Findings and decisions

| Finding | Decision |
|---|---|
| Atomic design has five levels: atoms, molecules, organisms, templates, pages. Frost's own molecule example is a search form made of a label, an input and a button. [1] | Break requests down by level. |
| Frost calls it a mental model, not a linear process. [1] | No `atoms/` or `molecules/` folders. Shared parts go in `components/ui/`. Templates are left out until layouts repeat. |
| shadcn/ui pairs each surface with a `-foreground` color, defined in `:root` and `.dark`. [2] | Same naming, so its components work with these tokens. |
| shadcn/ui calls the error color `destructive`. [2] | `danger` is the name here; `destructive` is an alias. |
| Tailwind v4 needs `@theme inline` when a theme variable references another. [3] | Colors and font are mapped with `inline`. |
| Tailwind names the 1rem step `text-base`; there is no `text-md`. [4] | `base` is the anchor. Component size `md` maps to it, with no alias. |
| Class-based dark mode uses `@custom-variant dark`. [5] | `.dark` on `<html>`. |
| Open Sans is a sans-serif with a Vietnamese subset, weights 300–800, under the OFL. [6] | Default font. |
| Normal text needs 4.5:1; large text (24px, or about 18.5px bold) needs 3:1. [7] | All text pairs are held to 4.5:1. |
| Control boundaries and focus indicators need 3:1. [8] | `input` and `ring` are checked. `border` is decorative and is not. |
| Pointer targets need 24×24 CSS px, with exceptions. [9] | Minimum 24px; `md` controls are 40px. |
| Blocking paste or password managers fails accessible authentication unless there is an alternative. [10] | Login rules in the skill. |

The size table, text roles, default palette and the reuse/extend/create rules are choices made for this skill, not taken from a source.

## Sources

1. https://atomicdesign.bradfrost.com/chapter-2/
2. https://ui.shadcn.com/docs/theming
3. https://tailwindcss.com/docs/theme
4. https://tailwindcss.com/docs/font-size
5. https://tailwindcss.com/docs/dark-mode
6. https://github.com/google/fonts/blob/main/ofl/opensans/METADATA.pb
7. https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
8. https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
9. https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
10. https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html
