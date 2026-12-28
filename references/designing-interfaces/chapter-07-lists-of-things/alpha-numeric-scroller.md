# Alpha/Numeric Scroller

**Chapter:** 7 — Lists of Things
**Classification:** Named pattern from publisher's chapter contents.

## Problem
A long ordered collection requires shortcuts to meaningful positions.

## When to choose it
When records have stable alphabetic or numeric organization.

## Implementation procedure
1. Expose an index of available groups.
2. jump to the matching section.
3. account for localization and absent groups.

## When not to choose it
Do not assume Latin sorting or use the pattern for unordered feeds.

## Example: education software
Navigate a directory by student surname initial.

## Acceptance test
- [ ] Jump to available and absent letters with keyboard and touch.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
