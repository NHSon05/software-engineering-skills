# List Builder

**Chapter:** 10 — Forms and Controls
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users construct a collection by adding and removing multiple items.

## When to choose it
When selected items need ongoing inspection or ordering.

## Implementation procedure
1. Separate available and selected items.
2. prevent duplicates where required.
3. define remove, reorder, bulk action and empty behavior.

## When not to choose it
Do not hide selected items or require drag-only organization.

## Example: education software
Build a course's required resource list.

## Acceptance test
- [ ] Add duplicate items, reorder with keyboard, remove and save; verify persisted order.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
