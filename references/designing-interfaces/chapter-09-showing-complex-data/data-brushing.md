# Data Brushing

**Chapter:** 9 — Showing Complex Data
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Related views need coordinated exploration of the same records.

## When to choose it
When several visualizations share meaningful item identifiers.

## Implementation procedure
1. Link selection across views via consistent IDs.
2. distinguish highlight from filtering.
3. allow reset and accessible selection alternatives.

## When not to choose it
Do not link unrelated measures or silently drop nonselected data.

## Example: education software
Select a group in a score scatter plot and highlight corresponding attendance records.

## Acceptance test
- [ ] Select, extend, and clear the subset and verify every linked view agrees.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
