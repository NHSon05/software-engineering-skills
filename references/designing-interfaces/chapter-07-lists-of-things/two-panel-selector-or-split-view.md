# Two-Panel Selector or Split View

**Chapter:** 7 — Lists of Things
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users repeatedly inspect records and need continuity with their collection.

## When to choose it
When detail browsing benefits from persistent list context.

## Implementation procedure
1. Keep selected item visible.
2. preserve sorting and filters.
3. adapt to drilldown on narrow screens.
4. handle invalid selection.

## When not to choose it
Do not compress two complex panels beyond readable widths.

## Example: education software
View student roster alongside selected student's profile.

## Acceptance test
- [ ] Change selection, resize to mobile, and return with list state retained.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
