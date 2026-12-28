# Reuse-first component decision framework

**Classification:** Independent senior design-system engineering standard; complementary to Chapter 11, not a named pattern from the book.

## Problem
Teams recreate components despite an equivalent existing contract.

## When to choose it
Whenever a component is proposed or a visual difference appears.

## Implementation procedure
1. Find an existing equivalent, configure it, compose it, extend a justified variant, or create a new component only if a demonstrated gap remains.
2. document the decision and trade-offs.

## When not to choose it
Do not generalize two merely similar components with incompatible semantics, or add unbounded parameters to avoid a separate abstraction.

## Example: education software
Use Button with a destructive variant for Delete; do not create DeleteButton just for red styling.

## Senior engineering rules
### Mandatory decision order
1. Reuse an existing component as-is if the intent, behavior and accessibility match.
2. Configure supported variants, sizes, slots and props.
3. Compose existing pieces when the requirement is a new combination.
4. Extend shared behavior only when the use case is repeatable, compatible, and has a stable contract; test existing consumers.
5. Create a new local component when semantics differ or the current API cannot express the need without degrading it; promote to shared only after clear demand.

### Anti-patterns
Do not create PurpleButton, CourseButton or NewButton for a visual difference; use intent-based variants. Do not duplicate form field validation or menu keyboard logic. Avoid copy/paste with minor styling changes. Do not build an all-purpose MegaComponent with many conditional flags for unrelated concerns. Rule of thumb: duplication of a stable interaction contract is higher risk than temporary duplication of tiny, unrelated markup. Similar visuals do not imply the same semantics.
### Document exceptions
Identify files inspected, candidates considered, gap, alternatives, decision, scope and follow-up. Preserve application data behavior. A new shared component requires clear ownership, a public contract, documented use cases and tests.

## Acceptance test
- [ ] Show candidate paths and rejected alternatives; check no duplicated styles, state logic or inaccessible fork was added.
- [ ] Record evidence, outstanding risks and any justified system exceptions.

## Reference
Related source: https://atomicdesign.bradfrost.com/chapter-2/. Practical requirements and examples are independently authored; adopt the existing product design language.
