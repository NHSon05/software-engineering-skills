# Many Workspaces

**Chapter:** 2 — Information Architecture and Application Structure
**Classification:** Named pattern from publisher's chapter contents.

## Problem
Multiple projects or contexts must coexist without confusion.

## When to choose it
When users manage separate organizations, teams or projects.

## Implementation procedure
1. Make active workspace explicit.
2. isolate data and permission scope.
3. remember context.
4. warn about unsaved changes before switching.

## When not to choose it
Do not leak data or silently switch a privileged context.

## Example: education software
A teacher switches between two school workspaces.

## Acceptance test
- [ ] Switch while editing and verify the draft and permissions remain correctly scoped.
- [ ] Confirm the behavior with realistic content, roles, and device constraints.
- [ ] Ensure that applicable keyboard, focus, feedback, and recovery behavior is operable.

## Source and interpretation
Pattern/topic name and chapter mapping referenced from the public contents of [Designing Interfaces, 3rd ed.](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/). All practical procedures, examples, and test scenarios are independently authored; they are not excerpts or a substitute for the book.
