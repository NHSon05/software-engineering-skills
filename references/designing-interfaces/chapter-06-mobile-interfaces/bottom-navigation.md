# Bottom Navigation

**Chapter:** 6 — Mobile Interfaces
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Frequently used mobile destinations are difficult to reach.

## When to choose it
When the app has a small set of persistent top-level areas.

## Implementation procedure
1. Place distinct destinations in a stable bottom bar.
2. label icons.
3. mark the selected section.
4. account for safe areas and keyboard.

## When not to choose it
Do not overload the bar or use it for unrelated temporary commands.

## Example: education software
Home, Classes, Messages, and Profile in a student app.

## Acceptance test
- [ ] Navigate between tabs with assistive technology and while a form keyboard is open.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
