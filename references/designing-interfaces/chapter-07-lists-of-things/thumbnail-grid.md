# Thumbnail Grid

**Chapter:** 7 — Lists of Things
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Visual content benefits from scanning multiple previews.

## When to choose it
When the visual image is a meaningful discriminator between items.

## Implementation procedure
1. Use consistent thumbnail bounds, useful metadata and fallback labels.
2. lazy load safely and reflect selection.

## When not to choose it
Do not crop away essential details or hide accessible item names.

## Example: education software
Browse worksheet templates with preview thumbnails.

## Acceptance test
- [ ] Select an item with missing image and confirm title and selection remain accessible.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
