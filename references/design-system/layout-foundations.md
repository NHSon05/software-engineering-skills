# Spacing, layout and motion foundations

**Classification:** Independent senior design-system engineering standard; complementary to Chapter 11, not a named pattern from the book.

## Problem
Arbitrary spacing, radius, shadows and animation values create visual drift.

## When to choose it
When setting component geometry or responsive screen layouts.

## Implementation procedure
1. Choose reusable spacing, radius, elevation and motion scales.
2. use layout primitives with meaningful gaps.
3. define content-driven responsive behavior and reduced-motion alternatives.

## When not to choose it
Do not force pixel-perfect fixed heights that clip dynamic content, or expose arbitrary magic numbers as public tokens.

## Example: education software
Compose a Stack and Grid for a dashboard using space.4, radius.md and surface.raised.

## Senior engineering rules
### Geometry
Prefer a small compatible spacing scale. Example optional 4px-base scale: space.1=4px, space.2=8px, space.3=12px, space.4=16px, space.6=24px, space.8=32px. Use existing scale if different. Choose a documented radius scale, border widths, icon sizes and semantic elevation levels; define overlay stacking layers by purpose rather than arbitrary z-index escalation.
### Layout primitives
Prefer Flexbox/Grid or existing Stack, Inline, Grid and Container abstractions. Define parent-controlled gap, padding and alignment instead of sibling-specific margins. Respect content sizing, intrinsic width, wrapping, and flexible height. Choose breakpoints from content constraints and product-supported viewport sizes, not a universal device list. Normalize responsive behavior across components; avoid a mobile fork when layout adaptation is sufficient.
### Motion
Provide duration/easing roles for enter, exit and emphasis where useful. Use motion to signal state relationships, not decoration. Respect reduced-motion settings and avoid blocking interaction. Check overlays and sticky regions for focus visibility and overflow. Do not tokenize values with no meaningful reuse solely for purity.

## Acceptance test
- [ ] Resize representative content, increase text size and reduce motion; check alignment and overflow.
- [ ] Record evidence, outstanding risks and any justified system exceptions.

## Reference
Related source: https://www.designtokens.org/tr/drafts/format/. Practical requirements and examples are independently authored; adopt the existing product design language.
