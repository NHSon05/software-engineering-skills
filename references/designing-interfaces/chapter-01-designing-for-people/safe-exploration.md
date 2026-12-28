# Safe Exploration

**Chapter:** 1 — Designing for People
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users fear that trying a control will damage their work.

## When to choose it
When learning an editor or configuring unfamiliar features.

## Implementation procedure
1. Separate preview from commit.
2. provide reversible edits and visible reset.
3. distinguish preview state from saved state.

## When not to choose it
Do not imply undo if a remote or irreversible action cannot be reversed.

## Example: education software
Let a teacher rearrange lesson modules in a draft before publishing.

## Acceptance test
- [ ] Move modules, undo, exit the draft, and verify published modules stay unchanged.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
