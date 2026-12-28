# Figma and code contract parity

**Classification:** Independent senior design-system engineering standard; complementary to Chapter 11, not a named pattern from the book.

## Problem
Design variables and implemented component values drift over time.

## When to choose it
When establishing a design library or handing off components to development.

## Implementation procedure
1. Choose a token source of truth and a deterministic mapping to Figma and code.
2. share semantic names and variant contracts.
3. link design and implementation examples.
4. review drift before publishing.

## When not to choose it
Do not maintain two independent palettes or detach instances for changes supported by an existing component.

## Example: education software
A Figma Button intent=primary size=md maps to the same code API and semantic tokens.

## Senior engineering rules
### Setup order
1. Inspect the existing Figma library and implemented components. Choose design-first, code-first, or managed token pipeline based on team workflow. Clearly name one authoritative token source instead of independent copies.
2. Map primitive collections, semantic collections and theme modes. Create semantic typography styles and approved geometry variables. Choose a naming mapping such as Figma Color/Text/Primary ↔ color.text.primary ↔ --color-text-primary.
3. Define Figma component sets with state examples and properties matching the implemented public vocabulary. Use nested instances and slots; avoid detachment to introduce supported changes. Link each canonical component to its code path or component documentation.
4. Review actual screenshots/variants for default, disabled, pending, focus/error, theme and narrow layout as applicable. Compare bindings and behavior, not simply similar visual pixels.
5. Publish only reviewed changes; use an agreed synchronization process, changelog and ownership. Export or generate values only with a toolchain the team can maintain.
### Practical handoff
Include component name and Figma link, variant/property table, token mapping, responsive constraints, accessibility behavior, realistic text examples and acceptance tests. Mark properties/variables that cannot be bound in a specific tool version and use documented equivalent styles. Do not claim access to Figma or a successful sync without evidence.

## Acceptance test
- [ ] Compare representative Figma and code states against token values and property mapping; record exceptions.
- [ ] Record evidence, outstanding risks and any justified system exceptions.

## Reference
Related source: https://www.designtokens.org/tr/drafts/format/. Practical requirements and examples are independently authored; adopt the existing product design language.
