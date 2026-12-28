# Senior Design System Standards

Independent extension of ui-design-system; always begin with inventory and reuse-first. These standards are not additional named patterns from Designing Interfaces.

## Mandatory decision sequence

Reuse → Configure → Compose → Extend → Create. Avoid both gratuitous duplicate components and premature abstractions. Document a new component only when the existing contract cannot meet a meaningful need.

| Standard | When to consult |
|---|---|
| [Existing design system inventory](system-inventory.md) | Before any new screen, component, or design-system change. |
| [Three-tier token architecture](token-architecture.md) | When defining or extending shared design foundations. |
| [Semantic color and theme system](color-system.md) | When selecting a palette, configuring light/dark themes or styling interactive states. |
| [Typography and text styles](typography-system.md) | When defining text variables, designing headings, labels or body copy. |
| [Spacing, layout and motion foundations](layout-foundations.md) | When setting component geometry or responsive screen layouts. |
| [Atomic Design composition and responsibility boundaries](atomic-composition.md) | When defining reusable component boundaries and page architecture. |
| [Reuse-first component decision framework](reuse-first.md) | Whenever a component is proposed or a visual difference appears. |
| [Component API, variants and properties](component-contract.md) | When defining a public component interface or Figma component set. |
| [Component states and accessible interaction](states-accessibility.md) | When building or reviewing interactive controls and data-dependent composites. |
| [Figma and code contract parity](figma-code-parity.md) | When establishing a design library or handing off components to development. |
| [Component testing and quality gates](testing-quality-gates.md) | When adding, changing or promoting shared UI components. |
| [Design system ownership and incremental migration](governance-migration.md) | When adding or changing public tokens/components or migrating legacy UI. |

## Examples and templates

- [component-contract.example.ts](component-contract.example.ts)
- [component-spec-template.md](component-spec-template.md)
- [design-system-review-template.md](design-system-review-template.md)
- [figma-token-mapping.example.md](figma-token-mapping.example.md)
- [tokens.example.css](tokens.example.css)

## Required review evidence

- [ ] Inventory existing design tokens and component implementations before proposing new UI.
- [ ] Record the reuse/configure/compose/extend/create decision and evidence; new shared components require a demonstrated gap.
- [ ] Use approved semantic token roles for color, typography, geometry and motion; document exceptions to raw values.
- [ ] Maintain meaningful component contracts, variants, states and accessibility instead of copying implementation.
- [ ] Verify theme, responsive, keyboard, long-content and existing consumer behavior where applicable.
- [ ] Document test evidence, Figma/code mapping, ownership, migration and unverified gaps.
