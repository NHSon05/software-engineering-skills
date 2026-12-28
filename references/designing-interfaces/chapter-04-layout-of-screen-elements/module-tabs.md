# Module Tabs

**Chapter:** 4 — Layout of Screen Elements
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Peer content needs switching within a shared context.

## When to choose it
When several sibling views belong to the same object.

## Implementation procedure
1. Use short descriptive labels and explicit active state.
2. define keyboard navigation and persistent context.
3. load on demand as needed.

## When not to choose it
Do not use tabs for mandatory sequential wizard stages or deeply nested navigation.

## Example: education software
Switch a course among overview, lessons, and roster.

## Acceptance test
- [ ] Switch via keyboard and verify active panel, URL if relevant, and retained filters.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
