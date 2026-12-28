# Three-tier token architecture

**Classification:** Independent senior design-system engineering standard; complementary to Chapter 11, not a named pattern from the book.

## Problem
Raw values and duplicate names create inconsistent styling and expensive theme changes.

## When to choose it
When defining or extending shared design foundations.

## Implementation procedure
1. Use primitive values, semantic role aliases and optional component-specific aliases.
2. resolve references and detect cycles.
3. expose semantic tokens to application code.

## When not to choose it
Do not create component aliases for every property, leak raw brand values into pages, or duplicate a token with the same role.

## Example: education software
Map color.action.primary.background to color.brand.600, then optionally map button.primary.background to the semantic action token.

## Senior engineering rules
### Token graph
Use an acyclic reference graph: raw primitives → semantic roles → optional component tokens → consumers. Store raw values in one authoritative source. Semantic names express purpose, not a particular color, screen or numerical value. Examples: color.neutral.900, space.4, color.text.primary, color.surface.canvas, color.action.primary.bg, component.button.primary.bg.

### Naming and ownership
Choose a project-wide convention for paths and casing. The canonical token key may use dotted notation while CSS uses kebab-case custom properties and Figma uses slash-separated names. Preserve existing names when equivalent; add aliases deliberately and deprecate redundant ones. Metric and semantic names are allowed for primitive and role tiers respectively.
- Token metadata: type, purpose, allowed use, owner, theme mapping and deprecation status where applicable.
- Theme modes resolve semantic roles, not duplicated components. Explicitly define each supported theme and fallbacks; avoid a raw color fallback that undermines theme intent.
- Component aliases are warranted only for a stable, distinct public customization point or deliberate local theme role. Do not create aliases merely to mirror every semantic token.
- Validate missing references, type mismatches, unsupported modes, cycles, duplicate semantic intent and generated output drift. Choose a compatible export format; the DTCG format is an optional interoperability standard, not a requirement for every existing app.

See tokens.example.css for an illustrative mapping, not a project-wide mandatory palette.

## Acceptance test
- [ ] Change a primitive and theme mapping; verify intended consumers update and unrelated roles do not change.
- [ ] Record evidence, outstanding risks and any justified system exceptions.

## Reference
Related source: https://www.designtokens.org/tr/drafts/format/. Practical requirements and examples are independently authored; adopt the existing product design language.
