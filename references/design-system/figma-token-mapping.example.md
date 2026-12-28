# Example Figma-to-code mapping

Illustrative names and values only. Adopt existing product tokens and library contracts.

| Level | Figma collection / key | Canonical token key | CSS variable |
|---|---|---|---|
| Primitive | Primitives / Color/Brand/600 | color.brand.600 | --color-brand-600 |
| Semantic | Semantic / Color/Text/Primary | color.text.primary | --color-text-primary |
| Semantic | Semantic / Color/Action/Primary/Bg | color.action.primary.bg | --color-action-primary-bg |
| Semantic | Semantic / Color/Feedback/Error/Fg | color.feedback.error.fg | --color-feedback-error-fg |
| Component | Components / Button/Primary/Bg | component.button.primary.bg | --button-primary-bg |
| Primitive | Primitives / Space/4 | space.4 | --space-4 |
| Text style | Text/Body/Md | text.body.md | --text-body-md-* |
| Text style | Text/Heading/Section | text.heading.section | --text-heading-section-* |

Example component set: Button. Variants: Intent (Primary, Secondary, Destructive), Size (Sm, Md, Lg), relevant visual state examples. Properties: label text, optional leading/trailing icon (Boolean and instance swap where appropriate). Distinguish persistent state and transient interaction in the code contract. Map theme modes to semantic color roles; avoid creating separate replicated buttons per mode.

Use supported variable bindings and complete text styles where typography attributes cannot be represented by a single variable. Choose a canonical token source and preserve the mapping through review. Avoid publishing a design-system change without corresponding implementation review and documentation.
