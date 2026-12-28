# Pagination

**Chapter:** 7 — Lists of Things
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Large result sets require bounded, reproducible navigation.

## When to choose it
When users need stable positions, shareable pages or controlled result loading.

## Implementation procedure
1. Use consistent page size, current-page marker and result range.
2. preserve sort/filter.
3. handle changing counts.

## When not to choose it
Do not force pagination for a short list or lose changes when navigating pages.

## Example: education software
Browse 240 students with server-side paging.

## Acceptance test
- [ ] Navigate to page 3, filter results, and confirm valid page and row count.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
