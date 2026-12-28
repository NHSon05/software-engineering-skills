# Password Strength Meter

**Chapter:** 10 — Forms and Controls
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Users need feedback about the quality of a proposed password.

## When to choose it
When users create or change a password.

## Implementation procedure
1. Show understandable feedback based on defensible criteria.
2. avoid exposing the secret.
3. allow password managers and paste.
4. validate server-side.

## When not to choose it
Do not rely on arbitrary composition meters as a security guarantee or send raw passwords to analytics.

## Example: education software
Provide feedback when setting an account password.

## Acceptance test
- [ ] Test weak and long passphrases; verify meter feedback, paste, and no secret logging.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
