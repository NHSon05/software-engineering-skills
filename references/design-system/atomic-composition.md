# Atomic Design composition and responsibility boundaries

**Classification:** Independent senior design-system engineering standard; complementary to Chapter 11, not a named pattern from the book.

## Problem
Monolithic screens and duplicated composite UI are difficult to test and reuse.

## When to choose it
When defining reusable component boundaries and page architecture.

## Implementation procedure
1. Separate primitive controls, meaningful composites, larger interface sections, layout templates and real-content pages.
2. keep domain orchestration above shared components.
3. compose rather than duplicate.

## When not to choose it
Do not force every component into a rigid folder hierarchy, split simple behavior unnecessarily or embed business rules in generic primitives.

## Example: education software
Compose Button, Input and Field into a SearchField, then into a course toolbar, then a page template.

## Senior engineering rules
### Five levels as a reasoning tool
- Atoms: minimal user-facing primitives such as Button, Input, Icon and Label. Design tokens are foundations used by atoms, not automatically atoms themselves.
- Molecules: small cohesive compositions such as SearchField, FormField and labeled controls.
- Organisms: larger reusable sections such as a CourseToolbar or NavigationSidebar.
- Templates: layout and slots with realistic content constraints but without hardcoding a specific record.
- Pages: real data, permissions, route context and feature orchestration.

Example: Button + Input → SearchField → StudentToolbar → RecordsTemplate → StudentManagementPage. The levels are not a mandatory implementation order or directory scheme. Start where the current task and existing architecture dictate.
### Dependency direction
Shared foundations/primitives must not import feature-specific records, routes, API clients or application permissions. Feature components adapt domain data and wire events; templates define placement and slots; pages orchestrate data and permissions. Keep one clear responsibility per component. Avoid wrappers that only rename a prop or render a single element unless they enforce an important behavior or contract. Respect existing feature-sliced/layered folder conventions and avoid needless atomic folders.

## Acceptance test
- [ ] Verify a shared primitive works in multiple meaningful contexts without importing feature-specific data or routes.
- [ ] Record evidence, outstanding risks and any justified system exceptions.

## Reference
Related source: https://atomicdesign.bradfrost.com/chapter-2/. Practical requirements and examples are independently authored; adopt the existing product design language.
