# Generous Borders

**Chapter:** 6 — Mobile Interfaces
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Closely spaced targets cause accidental taps.

## When to choose it
When users act on compact mobile controls or while moving.

## Implementation procedure
1. Increase hit area and separation around controls.
2. use visible states and prioritize safe spacing near destructive actions.

## When not to choose it
Do not enlarge invisible targets until neighboring actions overlap.

## Example: education software
Separate mobile attendance approve and reject controls.

## Acceptance test
- [ ] Tap near target edges at multiple widths and verify only the intended action fires.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
