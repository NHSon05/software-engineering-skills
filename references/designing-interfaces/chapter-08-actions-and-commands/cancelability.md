# Cancelability

**Chapter:** 8 — Actions and Commands
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users may need to stop ongoing operations.

## When to choose it
When work can genuinely be interrupted or future processing halted.

## Implementation procedure
1. Expose cancel while it is feasible.
2. define cancellation boundaries.
3. communicate partial results.
4. make requests idempotent where possible.

## When not to choose it
Do not promise rollback for completed external effects.

## Example: education software
Cancel a queued report generation before it starts.

## Acceptance test
- [ ] Cancel in queued and running states and verify accurate final status.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
