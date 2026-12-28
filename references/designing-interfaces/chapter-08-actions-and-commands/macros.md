# Macros

**Chapter:** 8 — Actions and Commands
**Classification:** Named pattern from publisher's chapter contents.

## Problem
A repeated sequence of actions can be automated.

## When to choose it
When a stable multi-step workflow has recurring inputs and predictable effects.

## Implementation procedure
1. Define parameters and scope.
2. preview or dry-run consequential operations.
3. validate permissions per step.
4. handle partial failures.

## When not to choose it
Do not replay destructive operations blindly or embed secrets in recorded macros.

## Example: education software
Apply a standard lesson setup sequence to a selected course.

## Acceptance test
- [ ] Run against a test course, simulate a failed step, and verify reporting.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
