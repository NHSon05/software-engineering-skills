# UI frameworks

**Chapter:** 11 — UI Systems and Atomic Design
**Classification:** Supplementary principle/method; not counted as a named pattern.

## Problem
Implementation choices shape consistency and development speed.

## When to choose it
When choosing or extending a shared frontend foundation.

## Implementation procedure
1. Assess accessibility, integration, maintenance and escape hatches.
2. use existing project conventions.
3. separate domain behavior from visual libraries.

## When not to choose it
Do not replace a functioning framework only to recreate superficial appearance.

## Example: education software
Extend an existing React component library for academic administration.

## Acceptance test
- [ ] Verify integration, bundle implications and realistic component requirements before adoption.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
