# Collapsible Panels

**Chapter:** 4 — Layout of Screen Elements
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Persistent auxiliary UI consumes space when not needed.

## When to choose it
When a tool area or inspector is occasionally relevant.

## Implementation procedure
1. Provide a labeled collapse control.
2. preserve panel contents and state.
3. offer a clear reopening route.

## When not to choose it
Do not collapse required navigation or make hidden state unrecoverable.

## Example: education software
Collapse a lesson editor properties inspector to gain canvas space.

## Acceptance test
- [ ] Collapse, edit, reopen, and verify inspector context persists.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
