# Component states and accessible interaction

**Classification:** Independent senior design-system engineering standard; complementary to Chapter 11, not a named pattern from the book.

## Problem
A visual-only component neglects keyboard, feedback, invalid and recovery states.

## When to choose it
When building or reviewing interactive controls and data-dependent composites.

## Implementation procedure
1. Specify relevant default, hover, focus-visible, active, disabled, loading, selected and error states.
2. prefer native semantics.
3. implement keyboard behavior and accessible names.
4. verify feedback.

## When not to choose it
Do not claim compliance from screenshots, use ARIA instead of required interaction behavior, or implement irrelevant states mechanically.

## Example: education software
A Combobox supports keyboard selection, no results, network errors and accessible labeling.

## Senior engineering rules
### State coverage matrix
For interactive controls evaluate default, hover (pointer only), focus-visible, active/pressed, selected, disabled, pending/loading, success and invalid/error as applicable. A button does not need an error state merely because an unrelated form can fail. For data containers distinguish initial loading, refresh, empty, no results, error, permission denied and ready states. State shapes must preserve layout stability and truthful feedback.
### Semantics and interaction
Prefer native elements for native behavior. Give controls accessible names; label form fields and associate instructions and errors. Avoid clickable divs when a button/link fits. Design meaningful focus order and visible focus, and use component-specific keyboard models from WAI APG where appropriate (e.g. tabs, combobox, menu/dialog). Handle focus restoration and Escape behavior according to component type. Do not use hover-only affordances for essential operations.
### Robustness and recovery
Avoid duplicate submissions, preserve entered values on failure, give actionable errors, expose progress truthfully, and support reduced motion and meaningful content zoom/reflow. Keep permission constraints enforced by application/server; disabling a visual control is not authorization. Test keyboard navigation, screen reader names and semantics, color contrast, large text, pointer/touch and asynchronous scenarios. Record tool results and manual evidence; do not claim comprehensive compliance from a limited automated scan.

## Acceptance test
- [ ] Complete the primary task using keyboard and verify focus, names, state announcements and error recovery.
- [ ] Record evidence, outstanding risks and any justified system exceptions.

## Reference
Related source: https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/. Practical requirements and examples are independently authored; adopt the existing product design language.
