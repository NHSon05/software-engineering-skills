# Forgiving Format

**Chapter:** 10 — Forms and Controls
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Strict formatting rejects otherwise valid user intent.

## When to choose it
When input has multiple unambiguous acceptable representations.

## Implementation procedure
1. Normalize harmless whitespace and delimiters.
2. retain the original value if necessary.
3. clarify ambiguity before storing.
4. validate server-side.

## When not to choose it
Do not silently reinterpret ambiguous dates, identities, or amounts.

## Example: education software
Accept student IDs pasted with extra spaces when ID rules allow.

## Acceptance test
- [ ] Submit valid alternate formats and reject ambiguous or invalid values.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
