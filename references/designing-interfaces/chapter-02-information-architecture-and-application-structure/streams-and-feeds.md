# Streams and Feeds

**Chapter:** 2 — Information Architecture and Application Structure
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Time-varying events are difficult to monitor individually.

## When to choose it
When updates are meaningful in a continuous or chronological view.

## Implementation procedure
1. Order entries predictably.
2. label timestamps and source.
3. provide filters, paging and a new-items affordance.

## When not to choose it
Do not unexpectedly move items while users read or rely on opaque ranking for required notices.

## Example: education software
Display course announcements and submitted assignments in an activity feed.

## Acceptance test
- [ ] Receive a new event without losing current reading position.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
