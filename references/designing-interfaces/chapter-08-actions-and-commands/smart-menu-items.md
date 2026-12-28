# Smart Menu Items

**Chapter:** 8 — Actions and Commands
**Classification:** Named pattern from publisher's chapter contents.

## Problem
A command's applicability changes with selection or state.

## When to choose it
When available operations depend on context.

## Implementation procedure
1. Update labels and availability accurately.
2. explain disabled important actions.
3. validate again at execution.
4. avoid changing positions excessively.

## When not to choose it
Do not conceal security restrictions or unexpectedly change a command's consequence.

## Example: education software
Change menu actions when selecting drafts versus published lessons.

## Acceptance test
- [ ] Switch selection and verify valid commands, labels, and server enforcement.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
