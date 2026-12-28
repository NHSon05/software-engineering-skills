# Autocompletion

**Chapter:** 10 — Forms and Controls
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Choosing from many entities is difficult through static lists.

## When to choose it
When users know part of a label and suggestions can reduce effort.

## Implementation procedure
1. Show matching suggestions with identity disambiguation.
2. support keyboard, empty and error states.
3. cancel stale requests.
4. define free-text behavior.

## When not to choose it
Do not select an unintended option or accept unauthorized records.

## Example: education software
Search for a teacher by name and department while creating a class.

## Acceptance test
- [ ] Type quickly, navigate suggestions with arrows, select and test no matches.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
