# Vertical Stack

**Chapter:** 6 — Mobile Interfaces
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Horizontal desktop composition fails on narrow viewports.

## When to choose it
When content can be ordered according to task priority.

## Implementation procedure
1. Stack content in semantic reading order.
2. use natural height and responsive spacing.
3. keep primary actions available.

## When not to choose it
Do not merely stack unrelated columns without reconsidering hierarchy.

## Example: education software
Show lesson title, video, actions, and notes vertically on a phone.

## Acceptance test
- [ ] Check small widths, large text, and keyboard order for clipping or reordering errors.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
