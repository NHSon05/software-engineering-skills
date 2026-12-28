# Deferred Choices

**Chapter:** 1 — Designing for People
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users must decide before they have enough information.

## When to choose it
When some settings are not needed for immediate progress.

## Implementation procedure
1. Separate required prerequisites from optional configuration.
2. add a discoverable route to finish later.
3. indicate the consequences of deferral.

## When not to choose it
Do not defer a required safety, access, or validation decision.

## Example: education software
Let a teacher create an assignment before choosing its optional grading rubric.

## Acceptance test
- [ ] Skip the rubric, reopen the draft, and add it without recreating the assignment.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
