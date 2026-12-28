# UX/UI review hook

The canonical script is scripts/ux-ui-review.py. Each skill has a relative symbolic link at scripts/review.py.

Run at skill activation with --phase before and before delivery with --phase after. Pass --skill and --task; use --evidence-file for actual observations and tests and repeat --selected-pattern to identify chosen patterns. The default output is Markdown; --format json returns structured output.

The hook reads the canonical individual reference Markdown files at runtime via the machine-readable index. It proposes candidates using lexical matching with basic Vietnamese vocabulary support. It does not make a network call, execute browser tests, run an LLM, or claim to independently verify agent-supplied evidence. An observed finding needs an evidence reference and a tested check needs evidence. Leave untested items explicitly unverified. The agent must inspect the actual interface, decide whether recommendations fit, compare alternatives, and perform feasible tests.

Copy the evidence template to a temporary working location, replace or remove its example entries, and keep customer data or private screenshots out of the repository.

This is a platform-neutral required skill workflow. Project-local native adapters are provided for Codex and Claude Code. See native-review.md for activation coverage, trust and fallback.
