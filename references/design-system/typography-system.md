# Typography and text styles

**Classification:** Independent senior design-system engineering standard; complementary to Chapter 11, not a named pattern from the book.

## Problem
Uncontrolled font sizes, weights and line heights make hierarchy inconsistent.

## When to choose it
When defining text variables, designing headings, labels or body copy.

## Implementation procedure
1. Define approved font families and numeric scales.
2. create semantic text styles with family, size, weight, line-height and letter spacing.
3. reuse styles rather than per-instance overrides.

## When not to choose it
Do not create a separate text style for each screen or hardcode arbitrary typography; allow exceptions for content-driven needs.

## Example: education software
Use text.heading.page, text.body.md and text.label.sm for a class detail page.

## Senior engineering rules
### Foundations and semantic roles
Define font family, size, weight, line-height and letter-spacing as approved foundations. Create semantic compound styles for page heading, section heading, body large/default/small, label and caption. Expose roles that correspond to meaningful hierarchy; do not introduce a new role for each font combination. Example illustrative scale: body.md 16px/24px weight 400, label.md 14px/20px weight 500, heading.section 24px/32px weight 600. Adopt the current product scale if it already works.
### Figma and implementation
Use Figma text styles for complete typography recipes; bind individual font/size/weight/spacing variables where supported by the workflow. Maintain consistent names with code tokens. In CSS store reusable custom properties and shared typography classes or existing design primitives. Use rem for text sizing when appropriate, unitless line height in code if the framework supports it, and preserve browser text resizing. Visual roles do not determine heading semantics: select h1/h2/etc according to document structure rather than styling.
### Robust content
Test Vietnamese diacritics, English, long names, numbers, missing fonts, browser zoom and text wrapping. Use tabular numerals where comparison benefits, not globally. Never truncate essential content without a way to read the full value. Treat font choice and brand as product decisions, not a default imposed by this skill.

## Acceptance test
- [ ] Test long Vietnamese and English content, zoom and actual font loading; verify semantic style bindings.
- [ ] Record evidence, outstanding risks and any justified system exceptions.

## Reference
Related source: https://www.designtokens.org/tr/drafts/format/. Practical requirements and examples are independently authored; adopt the existing product design language.
