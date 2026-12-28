# Multilevel Undo

**Chapter:** 8 — Actions and Commands
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users need to recover from several reversible edits rather than only the last.

## When to choose it
When local or transactional changes can be tracked reliably.

## Implementation procedure
1. Record coherent reversible actions.
2. define scope and history limits.
3. support undo/redo and feedback.
4. handle concurrency explicitly.

## When not to choose it
Do not represent irreversible external operations as undoable.

## Example: education software
Undo multiple lesson block changes and redo selected edits.

## Acceptance test
- [ ] Perform several edits, undo and redo, then verify data and visible state agree.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
