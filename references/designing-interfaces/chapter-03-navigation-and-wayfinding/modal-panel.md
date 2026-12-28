# Modal Panel

**Chapter:** 3 — Navigation and Wayfinding
**Classification:** Named pattern from publisher's chapter contents.

## Problem
An isolated decision or task requires temporary attention.

## When to choose it
When a short task should be completed or dismissed before returning.

## Implementation procedure
1. Keep modal scope narrow.
2. label dialog, manage focus, provide close/cancel and return focus.
3. protect unsaved changes.

## When not to choose it
Do not put long navigation chains or arbitrary page content inside modals.

## Example: education software
Confirm removing a draft lesson from a course.

## Acceptance test
- [ ] Open via keyboard, cancel, and ensure focus returns without changes.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
