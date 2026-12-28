# Richly Connected Apps

**Chapter:** 6 — Mobile Interfaces
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Mobile tasks benefit from device or application capabilities.

## When to choose it
When a user intentionally needs sharing, camera, maps, notifications, or another app.

## Implementation procedure
1. Request permissions only at the moment of need.
2. provide fallback.
3. confirm what is transferred and support return to the task.

## When not to choose it
Do not require unnecessary device access or send private data without consent.

## Example: education software
Attach a scanned worksheet using a camera or file picker.

## Acceptance test
- [ ] Deny permission, use the fallback, and verify draft content is intact on return.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
