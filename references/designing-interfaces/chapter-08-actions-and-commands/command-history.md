# Command History

**Chapter:** 8 — Actions and Commands
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users need visibility into prior actions for review or repetition.

## When to choose it
When operations form a meaningful sequence.

## Implementation procedure
1. Record user-visible commands with safe metadata, timestamps and results.
2. distinguish audit history from local undo.
3. avoid confidential payloads.

## When not to choose it
Do not expose sensitive commands or offer replay without current permission checks.

## Example: education software
Display recent curriculum changes and command results.

## Acceptance test
- [ ] Review an action, verify permissions, and confirm failures are accurately labeled.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
