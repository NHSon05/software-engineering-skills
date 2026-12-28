# Drop-down Chooser

**Chapter:** 10 — Forms and Controls
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users must choose one or more values from a known option set.

## When to choose it
When options are bounded and a compact selection is appropriate.

## Implementation procedure
1. Use native or accessible custom select semantics.
2. label choices and selection.
3. support keyboard.
4. define clearing and unavailable options.

## When not to choose it
Do not use unsupported custom menus or force huge option sets into an unsearchable list.

## Example: education software
Choose a class status from Draft, Active, and Archived.

## Acceptance test
- [ ] Select, clear where allowed, and verify validation and keyboard support.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
