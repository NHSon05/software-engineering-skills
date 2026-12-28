# Settings Editor

**Chapter:** 2 — Information Architecture and Application Structure
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users need to locate and safely change configuration.

## When to choose it
When independent preferences or administrative options accumulate.

## Implementation procedure
1. Group settings by scope.
2. identify defaults and affected users.
3. separate sensitive changes.
4. show save behavior and recovery.

## When not to choose it
Do not mix global and personal settings without explicit scope.

## Example: education software
Configure course notification rules separately from account preferences.

## Acceptance test
- [ ] Change one option and confirm scope, persistence, and cancel behavior.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
