# Infinite List

**Chapter:** 6 — Mobile Interfaces
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Continuous browsing should not require repeated page navigation.

## When to choose it
When users explore a potentially large stream without precise positional goals.

## Implementation procedure
1. Fetch bounded chunks.
2. prevent duplicate records.
3. preserve scroll anchors.
4. provide retry and a reachable end or alternative paging.

## When not to choose it
Do not use it where users must compare fixed pages, reach footers or find exact positions.

## Example: education software
Browse a long stream of learning announcements.

## Acceptance test
- [ ] Scroll through multiple loads, simulate failure, retry, and return without losing position.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
