# Design system ownership and incremental migration

**Classification:** Independent senior design-system engineering standard; complementary to Chapter 11, not a named pattern from the book.

## Problem
Shared changes can break many consumers and competing libraries proliferate.

## When to choose it
When adding or changing public tokens/components or migrating legacy UI.

## Implementation procedure
1. Assign ownership and versioning.
2. document public contract changes and deprecation.
3. migrate in small compatible increments.
4. measure reuse and review exceptions.

## When not to choose it
Do not rewrite the whole application to enforce a new token vocabulary or silently break existing consumers.

## Example: education software
Introduce a semantic alias for legacy colors, migrate selected pages, then deprecate the old names after verification.

## Senior engineering rules
### Ownership and evolution
Assign a maintainer for shared foundations and components. Require a small change proposal (problem, consumers, alternatives, proposed contract, impact, migration, tests). Prefer additive compatible changes; if a breaking change is necessary, document version constraints, migration examples and a timeline. Deprecate rather than instantly delete in active systems. Use feature-local adapters when a domain need is not ready for shared promotion.
### Incremental migration
Inventory raw values and duplicates, prioritize high-frequency and high-impact inconsistencies, add semantic aliases, migrate one coherent consumer group at a time, verify behavioral/visual regression and then deprecate legacy names. Do not globally reformat or rewrite unrelated code. Keep a rollback path through compatible adapters or versioned releases.
### Metrics and exception policy
Track component adoption, duplicate variants, raw-value exceptions, accessibility defects and migration completion based on actual evidence. Exceptions require a reason, scope, owner and review trigger; avoid permanent hidden overrides. Define who can publish Figma library and code package changes and how both versions are reconciled. A smaller, coherent library is more valuable than component count. Do not impose release tooling without team need.

## Acceptance test
- [ ] Show impacted consumers, migration path, rollback approach and evidence that legacy functionality remains intact.
- [ ] Record evidence, outstanding risks and any justified system exceptions.

## Reference
Related source: https://atomicdesign.bradfrost.com/chapter-2/. Practical requirements and examples are independently authored; adopt the existing product design language.
