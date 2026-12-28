---
name: ui-component-builder
description: "Build UI in code from existing components first. Use when asked to create or change a page, screen, form or component in code (for example a login page), or to set up a new project's theme: font, font sizes, text colors, color palette, dark/light mode. Finds existing components, reuses or extends them, and creates only what is missing."
---

# Build UI from components

Reuse first, extend second, create last. Every value comes from a token.

## 0. Read the project

- `components.json`: if present, this is a shadcn/ui project. Use its `aliases.ui` folder and its CSS file.
- UI folder: the one the project already uses. If none, `src/components/ui/` when `src/` exists, otherwise `components/ui/`.
- Framework, Tailwind version, installed libraries, and how existing components are named and exported. Follow them.
- Tokens: look for semantic colors (`--background`, `--primary`) in the global CSS. If there are none, do **Set up tokens** first.
- Font: check that Open Sans, or the project's own font, is actually loaded and not only named in CSS. If it is not, do the font step of **Set up tokens**.

## 1. Break the request down

List what the screen needs, by level. The levels are a way of thinking, not a build order or folder names.

| Level | Meaning | Login page | Location |
|---|---|---|---|
| Atom | Smallest working element | `Label`, `Input`, `Button` | UI folder |
| Molecule | A few atoms doing one job | `FormField` = label + input + error | UI folder |
| Organism | A feature section | `LoginForm` | `components/<feature>/` |
| Page | Real content in a layout | `/login` | the project's routes or pages folder |

The login column is an example, not a checklist. Skip a molecule that would be used once and saves nothing. If the project has no router, create the page and report that it is not connected.

## 2. Look for each component

Search before writing anything. A component may exist under another name.

1. File name and exports in the UI folder, then the whole source tree (`Button`, `Btn`, `AppButton`, `TextField`).
2. Wrappers around the native element: search for `<button`, `<input`, `<label`.
3. Installed UI libraries the project already imports.

Read each match and its props. Do not judge by name.

## 3. Decide, and show the decision

Show this table, then continue without waiting unless a decision would break existing callers. The rows are only an example:

| Needed | Found | Decision | Reason |
|---|---|---|---|
| Button, submit with pending state | `components/ui/button.tsx`, no `loading` | EXTEND | Pending state is missing |
| Input | `components/ui/input.tsx` | REUSE | Passes native props |
| Label | none | CREATE | |

- **REUSE**: it does the job. If only the prop name differs (`isLoading`, not `loading`), use the existing name. Never add a second name for the same thing.
- **EXTEND**: right component, missing ability, variant or state this task needs (for example no invalid style). Fix the component, not the call site.
  - Find every caller first.
  - Add an optional prop or variant whose default keeps today's behavior.
  - If a prop must be renamed or removed, update every caller in the same change.
- **CREATE**: nothing fits. In a shadcn/ui project, run its CLI for the missing component only, and never overwrite an existing file. Otherwise write it.

Two components already doing the same job: use the one with more callers and report the duplicate. Do not merge them unasked.

## 4. Write components

- Wrap the native element, accept its props, and forward `className` and `ref` the way the project does.
- Use the project's variant helper (`cva`) if installed. Do not add a dependency for it.
- Add only variants this task uses. Names, when needed: `variant` = `primary | secondary | outline | ghost | danger`, `size` = `sm | md | lg`, default `md`.
- Cover the states that apply: hover, `focus-visible`, disabled, loading, invalid.
- Buttons inside forms set `type` explicitly. A loading button is disabled and keeps its label.
- Inputs have a visible label linked by `htmlFor`/`id`. An error about one field uses `aria-invalid` and `aria-describedby` on that field. An error about the whole form is one message with `role="alert"` above the submit button.
- `<label>` is inline: give it `block` or a flex parent, or its vertical spacing does nothing.
- Pointer targets are at least 24×24px; make `md` controls 40px high or more.

Login forms: `type="email"` with `autocomplete="email"`, and `type="password"` with `autocomplete="current-password"`. Never block paste or password managers. A failed sign-in is a form-level error that does not reveal which field was wrong. Keep the email after it; React 19 resets uncontrolled fields after `<form action>`, so use `onSubmit` or controlled fields there.

If no authentication exists, leave submission as a prop and say so. Do not invent an endpoint.

## 5. Style with tokens only

**Font.** One family, Open Sans, through `font-sans`. Weights: 400 body, 600 labels and headings, 700 page title.

**Size.** `text-base` (16px) is the center and equals size `md`. There is no `text-md`.

| Component size | Text |
|---|---|
| `sm` | `text-sm` |
| `md` (default) | `text-base` |
| `lg` | `text-lg` |

| Text role | Classes |
|---|---|
| Page title | `text-3xl font-bold` |
| Section title | `text-xl font-semibold` |
| Body, input, button | `text-base` |
| Label | `text-base font-semibold` |
| Help and error text | `text-sm` |

**Color.**

| Purpose | Classes |
|---|---|
| Main / secondary text | `text-foreground` / `text-muted-foreground` |
| Main action | `bg-primary text-primary-foreground` |
| Status, solid | `bg-danger text-danger-foreground` (also `warning`, `success`, `info`) |
| Status, soft | `bg-danger/10 text-danger` |
| Input border, focus | `border-input`, `ring-ring` |

- No hex, `bg-red-500`, `text-[15px]` or inline color in components. A missing role becomes a token.
- Do not write `dark:` for colors. Tokens already switch.
- Status always has text or an icon as well as color.
- Text is not underlined by default. Links show an underline on hover and focus; links inside a paragraph are always underlined, so they do not rely on color.

## 6. Verify

1. Run the project's type check, lint and tests.
2. Search changed files for hex colors, palette classes and arbitrary font sizes.
3. If a component was extended, check its existing callers still compile and look the same.
4. Open the page if possible: keyboard only, light and dark, 320px wide. State what was not checked.

Finish with the decision table, the files changed, and anything unverified.

## Set up tokens

For a project without semantic tokens:

1. Ask for the brand color if it was not given. If there is none, keep the default blue and say so.
2. Copy [assets/tokens.css](assets/tokens.css) next to the global CSS and import it right after `@import "tailwindcss";`. It needs Tailwind v4. On v3 or without Tailwind, carry over only the `:root` and `.dark` blocks and map them the way the project does.
3. For a new brand color, replace the 11 `--palette-brand-*` values.
4. Run `python3 scripts/check_tokens.py /path/to/tokens.css` from this skill's folder. Fix every failure by choosing another palette step.
5. Load Open Sans with the Vietnamese subset:
   - Next.js: `Open_Sans({ subsets: ["latin", "vietnamese"], variable: "--font-open-sans" })` from `next/font/google`, with its `.variable` class on `<html>`.
   - Others: install `@fontsource-variable/open-sans` and import it once.
6. Dark mode is the `dark` class on `<html>`. Add a toggle only if asked.

For a project that already has tokens, keep its names and values, and add only missing roles. Never replace its theme.

Background and sources: [references/research.md](references/research.md).
