# Jump to Item

**Chapter:** 7 — Lists of Things
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Finding a known record by sequential scanning is slow.

## When to choose it
When items have recognizable labels, identifiers or ordered positions.

## Implementation procedure
1. Offer quick search or direct navigation.
2. reveal item and context.
3. manage focus and indicate not-found state.

## When not to choose it
Do not imply exact results when search matches are ambiguous.

## Example: education software
Jump to a course using its course code.

## Acceptance test
- [ ] Find a matching code, test an unknown code, and return to the original collection.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
