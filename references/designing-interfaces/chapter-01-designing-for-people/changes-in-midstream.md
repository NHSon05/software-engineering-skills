# Changes in Midstream

**Chapter:** 1 — Designing for People
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users discover new requirements while completing work.

## When to choose it
When tasks involve uncertain or evolving input.

## Implementation procedure
1. Keep draft state while editing previous decisions.
2. identify impacted dependent fields.
3. request confirmation only for meaningful losses.

## When not to choose it
Do not silently invalidate or overwrite completed work.

## Example: education software
Change the grade level in a draft course while preserving compatible lessons.

## Acceptance test
- [ ] Change a prior answer and confirm unaffected fields remain intact.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
