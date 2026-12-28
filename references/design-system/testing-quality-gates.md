# Component testing and quality gates

**Classification:** Independent senior design-system engineering standard; complementary to Chapter 11, not a named pattern from the book.

## Problem
Visual consistency degrades as components evolve across screens and themes.

## When to choose it
When adding, changing or promoting shared UI components.

## Implementation procedure
1. Exercise behavior, accessibility, token integrity, variants and visual regression with the project's existing tools.
2. compare representative consumer pages.
3. document untested coverage.

## When not to choose it
Do not approve changes solely from visual snapshots or install a new framework without a justified need.

## Example: education software
Test Button loading, disabled, icon-only accessible name and theme variants before release.

## Senior engineering rules
### Test pyramid for shared UI
- Token checks: references resolve, no cycles or invalid types; supported modes contain required roles; test actual rendered contrast instead of relying on token names. Prevent uncontrolled raw styling only in owned UI paths; exceptions for data visualization, artwork and explicit third-party boundaries.
- Component behavior: keyboard, focus, click/submit, controlled/uncontrolled state, disabled/pending, invalid, accessible names and async results where relevant. Prefer existing test runner and accessibility tools.
- Visual checks: representative variants, light/dark themes, narrow/wide screens, long/empty text and high density. Use Storybook or equivalent only if it already exists or team approves. Screenshots complement interaction testing; they do not verify semantics.
- Integration: render at least one representative actual consumer, ensure existing API contracts and business logic are preserved. For high-impact component changes inspect several existing consumers. Verify build/lint/type checks when available.
- Review gate: inventory + reuse decision + token mapping + state matrix + test evidence + rollout impact. Report pass/fail/not tested honestly; no untested compliance claims. Do not fabricate reports or modify unrelated modules to satisfy a checker.

## Acceptance test
- [ ] Verify tests cover changed contracts and at least one real consumer; list remaining unverified behavior.
- [ ] Record evidence, outstanding risks and any justified system exceptions.

## Reference
Related source: https://www.w3.org/WAI/ARIA/apg/about/introduction/. Practical requirements and examples are independently authored; adopt the existing product design language.
