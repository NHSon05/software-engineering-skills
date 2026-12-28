# Breadcrumbs

**Chapter:** 3 — Navigation and Wayfinding
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users lose orientation in hierarchical content.

## When to choose it
When a real parent-child path exists.

## Implementation procedure
1. Show meaningful ancestor links and current location.
2. preserve accessible navigation semantics.
3. truncate carefully on small screens.

## When not to choose it
Do not express unrelated browsing history as a hierarchy.

## Example: education software
Program > Course > Lesson.

## Acceptance test
- [ ] Navigate to an ancestor and verify the displayed path matches the resource.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
