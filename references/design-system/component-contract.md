# Component API, variants and properties

**Classification:** Independent senior design-system engineering standard; complementary to Chapter 11, not a named pattern from the book.

## Problem
A component becomes fragile when every consumer overrides internals.

## When to choose it
When defining a public component interface or Figma component set.

## Implementation procedure
1. Define purpose, anatomy, semantic variants, sizes, slots and interaction state.
2. specify events and controlled behavior.
3. document compatibility and invalid combinations.

## When not to choose it
Do not expose unrestricted style props for every internal node or create a Cartesian product of unrelated variant dimensions.

## Example: education software
Button accepts intent, size, disabled, pending and optional leading icon; label content remains independent.

## Senior engineering rules
### Design contract
Name by function and semantics (Button, Dialog, SearchField) rather than color or appearance. Document anatomy, content slots, appropriate use, layout constraints, public variants, sizes, supported states, interaction and accessibility. A variant must represent a stable semantic distinction; prefer intention (primary/secondary/destructive) over appearance. Use slots for meaningful content variation and avoid variant combinatorial explosion.
### API contract
- Choose typed props and explicit events; use sensible defaults and preserve native element attributes as appropriate. Define controlled vs uncontrolled ownership deliberately. Avoid conflicting props or implied behavior.
- Distinguish persistent selection (pressed/selected) from temporary hover/focus and asynchronous pending. Keep form submission semantics and accessibility explicit. For icon-only controls require an accessible name. Disable or otherwise guard duplicate execution during pending only when appropriate and preserve feedback.
- Data fetching, routing and business logic belong in feature adapters unless intrinsic to the component. Prefer composition and stable slots over copying implementation or unrestricted styling escape hatches.
- Document all public props, defaults, valid combinations, and changes to existing behavior. Example TypeScript contract: see component-contract.example.ts; adapt to existing React/CSS/framework APIs rather than adding a dependency.
### Figma variant set
Use variants for intent/size and meaningful interaction state demonstrations; use Boolean, text and instance-swap properties where appropriate. Keep slot and property vocabulary aligned with code, and do not create a variant for each text value.

## Acceptance test
- [ ] Test valid and invalid combinations, content lengths, pending state, event semantics and public API compatibility.
- [ ] Record evidence, outstanding risks and any justified system exceptions.

## Reference
Related source: https://atomicdesign.bradfrost.com/chapter-2/. Practical requirements and examples are independently authored; adopt the existing product design language.
