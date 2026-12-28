# Deep Links

**Chapter:** 3 — Navigation and Wayfinding
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users need to revisit or share a specific resource or meaningful state.

## When to choose it
When destinations are independently addressable.

## Implementation procedure
1. Use stable identifiers and routes.
2. authorize on every request.
3. preserve relevant query state.
4. handle missing or inaccessible links.

## When not to choose it
Do not encode sensitive data or trust a link as authorization.

## Example: education software
Share a link to an assignment feedback page.

## Acceptance test
- [ ] Open it in a separate allowed session and test denied access.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
