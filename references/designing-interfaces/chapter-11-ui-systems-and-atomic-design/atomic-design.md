# Atomic Design

**Chapter:** 11 — UI Systems and Atomic Design
**Classification:** Supplementary principle/method; not counted as a named pattern.

## Problem
Repeated interface structures diverge across screens.

## When to choose it
When teams need systematic composition and reuse.

## Implementation procedure
1. Define primitives, component contracts, composed patterns and templates.
2. test representative combinations.
3. keep layers pragmatic.

## When not to choose it
Do not introduce abstractions without real reuse or stable boundaries.

## Example: education software
Build input, field, form section and page template layers for the education system.

## Acceptance test
- [ ] Reuse a component on two real pages and confirm consistent states.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
