# Audit procedure

Use a screenshot or live interface only as evidence of what is observable. Label behavior that needs testing as unverified.

1. Identify the role, user goal, scope, device and success criterion.
2. Walk through the task and record evidence, expected behavior and actual behavior.
3. Classify each issue by information architecture, navigation, layout, visual design, mobile, lists, commands, data, forms, systems or connected/assistive behavior.
4. Consult pattern-catalog.md, then the relevant individual guide. Compare alternatives when appropriate.
5. Prioritize findings by impact, likelihood/frequency, recovery cost and confidence, rather than aesthetics alone.
6. Specify fixes with acceptance tests. Preserve data and permissions and check responsive and accessibility behavior.

## Finding format

- Evidence: screenshot or observed interaction, route and state.
- User impact: affected role and task.
- Severity and confidence: reasoned assessment, not a measured metric unless tested.
- Pattern(s): name and chapter, why applicable, and an alternative where useful.
- Change: practical implementation and affected states.
- Verification: test steps and expected outcome.

## Guardrails

Do not identify a pattern solely by visual resemblance. Do not assume a data-backed control, keyboard interaction, or responsive behavior works if only a static image is available. Do not change unrelated features or invent test results.
