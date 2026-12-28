# Spinners and Loading Indicators

**Chapter:** 8 — Actions and Commands
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Delayed execution may be mistaken for failure or inactivity.

## When to choose it
When processing takes long enough to be noticed.

## Implementation procedure
1. Provide status near affected controls.
2. avoid duplicate submissions.
3. indicate elapsed or measurable progress honestly.
4. handle retry and errors.

## When not to choose it
Do not use perpetual spinners without timeout or useful recovery.

## Example: education software
Show grading export generation status.

## Acceptance test
- [ ] Simulate slow success, failure, and retry; verify clear feedback.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
