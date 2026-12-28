# Existing design system inventory

**Classification:** Independent senior design-system engineering standard; complementary to Chapter 11, not a named pattern from the book.

## Problem
Uncoordinated new UI duplicates existing components and visual decisions.

## When to choose it
Before any new screen, component, or design-system change.

## Implementation procedure
1. Inspect tokens, components, usage sites, Figma library and existing tests.
2. record the current source of truth.
3. identify exact reuse or documented gaps.

## When not to choose it
Do not bootstrap a new library or globally refactor because a single screen differs; obtain agreement for a replacement.

## Example: education software
Search for Button, FormField, and Dialog before building a course creation screen.

## Senior engineering rules
### Required discovery
- Inspect package.json and lockfile, design-system directories, CSS variables, Tailwind/theme configuration, component exports, existing primitives and third-party UI library. Do not assume a particular stack.
- Find usage through source search and import paths, not filename resemblance alone. Read representative component consumers, variants and tests; verify whether a component is generic or domain-specific.
- If design source is available, inspect published Figma libraries, variables, styles, components and instances; record inaccessible sources explicitly rather than inventing their state.
- Produce an inventory with component, source path, supported variants, relevant state coverage and reuse opportunity. Identify ownership and the authoritative token source.
- If no system exists, propose a minimal initial foundation supporting current screens. Introduce only demand-backed primitives. Avoid a large speculative component library.

### Review output
Record: existing candidate | file/component ID | fit | gap | decision (reuse/configure/compose/extend/new) | evidence. New shared components require an explicit reason and representative consumers.

## Acceptance test
- [ ] Record actual file paths, variants and reuse choices; confirm no parallel component was introduced without a reason.
- [ ] Record evidence, outstanding risks and any justified system exceptions.

## Reference
Related source: https://atomicdesign.bradfrost.com/chapter-2/. Practical requirements and examples are independently authored; adopt the existing product design language.
