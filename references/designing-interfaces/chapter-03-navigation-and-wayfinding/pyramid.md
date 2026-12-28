# Pyramid

**Chapter:** 3 — Navigation and Wayfinding
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users need to move through peers while retaining a route to a collection.

## When to choose it
When items are commonly reviewed in a meaningful sequence.

## Implementation procedure
1. Provide overview, detail and previous/next links.
2. identify position.
3. preserve collection order and filters.

## When not to choose it
Do not impose an arbitrary sequence on unrelated items.

## Example: education software
Review a filtered queue of submitted assignments one by one.

## Acceptance test
- [ ] Move next and previous, then return to the original filtered queue.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
