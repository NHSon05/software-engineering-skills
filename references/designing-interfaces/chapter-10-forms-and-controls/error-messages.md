# Error Messages

**Chapter:** 10 — Forms and Controls
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users cannot recover when validation or a backend operation fails.

## When to choose it
When a field or task fails for an identifiable reason.

## Implementation procedure
1. Explain what failed and a practical remedy.
2. associate messages with fields.
3. preserve input.
4. summarize multiple issues and manage focus.

## When not to choose it
Do not expose internal errors, blame users, rely only on color or erase valid work.

## Example: education software
Show why a duplicate course code cannot be saved and offer correction.

## Acceptance test
- [ ] Trigger field validation and server failure; confirm useful errors, preserved input, and focus.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
