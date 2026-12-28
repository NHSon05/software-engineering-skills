# Good Defaults and Smart Prefills

**Chapter:** 10 — Forms and Controls
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Repeated or predictable choices impose unnecessary effort.

## When to choose it
When a safe default or legitimate existing data can save effort.

## Implementation procedure
1. Choose transparent editable values based on valid context.
2. distinguish required confirmation.
3. never guess sensitive or high-impact decisions.

## When not to choose it
Do not default opt-in consent or silently overwrite user-entered values.

## Example: education software
Prefill a lesson's timezone from current course settings.

## Acceptance test
- [ ] Create with default, override it, and verify override and subsequent edits persist.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
