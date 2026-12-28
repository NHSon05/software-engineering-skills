# Structured Format

**Chapter:** 10 — Forms and Controls
**Classification:** Named pattern from publisher's chapter contents.

## Problem
A value has a known structure that users benefit from entering correctly.

## When to choose it
When formatting is standardized and errors can be prevented through structure.

## Implementation procedure
1. Provide appropriate controls or segmented input.
2. allow paste and correction.
3. describe format and preserve accessibility.

## When not to choose it
Do not impose masks that reject legitimate international input.

## Example: education software
Enter a course code with a defined institution-specific prefix and suffix.

## Acceptance test
- [ ] Paste a full valid code and test invalid prefixes and keyboard corrections.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
