# New-Item Row

**Chapter:** 7 — Lists of Things
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users cannot easily add an object in the current collection context.

## When to choose it
When record creation is frequent and a list supports a compact entry point.

## Implementation procedure
1. Add a visible creation row or entry adjacent to relevant records.
2. inherit explicit context.
3. distinguish draft from stored row.

## When not to choose it
Do not insert a fake persisted record before save or expand a large form inline.

## Example: education software
Add a module directly at the end of a curriculum list.

## Acceptance test
- [ ] Create, cancel, and save a new item; confirm correct collection and order.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
