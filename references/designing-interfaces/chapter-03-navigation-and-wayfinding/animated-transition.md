# Animated Transition

**Chapter:** 3 — Navigation and Wayfinding
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Changes in view can obscure spatial or causal relationships.

## When to choose it
When brief movement clarifies a relationship between old and new state.

## Implementation procedure
1. Animate meaningful state changes with stable anchors.
2. keep timing consistent.
3. honor reduced motion.
4. do not block input.

## When not to choose it
Do not use excessive animation or motion for essential feedback.

## Example: education software
Expand an assignment row into its detail panel using a subtle transition.

## Acceptance test
- [ ] Repeat with reduced-motion enabled and verify no information is lost.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
