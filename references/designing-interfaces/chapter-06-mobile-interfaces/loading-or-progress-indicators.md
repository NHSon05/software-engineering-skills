# Loading or Progress Indicators

**Chapter:** 6 — Mobile Interfaces
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Mobile latency leaves users uncertain whether the app is responding.

## When to choose it
When network or local operations take perceptible time.

## Implementation procedure
1. Show honest pending state.
2. differentiate indeterminate from measurable progress.
3. allow safe retry and preserve input.

## When not to choose it
Do not block unrelated navigation unnecessarily or fake completion.

## Example: education software
Show a pending indicator while uploading a lesson attachment.

## Acceptance test
- [ ] Simulate slow connection, disconnect and retry; verify state and duplicate handling.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
