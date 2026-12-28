# One-Window Drilldown

**Chapter:** 7 — Lists of Things
**Classification:** Named pattern from publisher's chapter contents.

## Problem
A single viewport cannot show collection and detail comfortably.

## When to choose it
When details deserve full focus or the screen is small.

## Implementation procedure
1. Use clear detail routes and back action.
2. restore scroll, filter and selected record when returning.

## When not to choose it
Do not lose list state or initiate full reload unnecessarily.

## Example: education software
Open an assignment from a filtered list on a phone.

## Acceptance test
- [ ] Open detail, edit it, go back, and confirm filter and scroll restoration.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
