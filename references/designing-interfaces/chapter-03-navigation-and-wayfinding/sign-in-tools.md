# Sign-In Tools

**Chapter:** 3 — Navigation and Wayfinding
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Account access and identity-related actions must be recognizable.

## When to choose it
When authentication or switching account context is needed.

## Implementation procedure
1. Place account controls predictably.
2. communicate signed-in state.
3. provide recovery and safe sign-out.
4. distinguish identity from workspace.

## When not to choose it
Do not reveal sensitive identity details to unauthorized viewers.

## Example: education software
Expose profile and sign-out in the authenticated dashboard header.

## Acceptance test
- [ ] Test guest sign-in, session expiry, and signed-in sign-out navigation.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
