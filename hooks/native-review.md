# Native UX/UI review hooks

Project-local integration for macOS/Linux, Python 3.10+ and a Git checkout. The adapter has no API calls, telemetry, network requests or external model dependencies.

## Install

Generate into the target Git repository, review the native config files, and use the CLI's normal trust/permission flow. Run a new session from that repository using a compatible CLI version. The generated project-scoped skill registration paths are .agents/skills (Codex) and .claude/skills (Claude Code). They link to the same canonical skills. Do not copy a skill folder alone, since its references and scripts link to the shared repository.

## Lifecycle

Codex hooks: UserPromptSubmit detects explicit $skill and @skill requests; PostToolUse detects supported tool reads of a skill's SKILL.md or portable before-review script execution; Stop requests one focused final review; SessionEnd removes state. Codex does not document a universal SkillActivated event. Implicit activation that bypasses hook-visible reads is handled only by the skill-level fallback; native activation detection is not guaranteed for it.

Claude Code hooks: UserPromptSubmit handles explicit requests; UserPromptExpansion handles direct /skill commands; PostToolUse matching Skill handles agent-selected skills, and Read/Bash supports portable fallback; Stop requests one final review; SessionEnd removes state. Recent CLI versions are required for newer hook events.

A session-specific private temporary state file deduplicates activations and tracks the stop continuation, with a one-hour staleness check. It is removed on normal Stop completion/SessionEnd; a crash or interruption can leave stale local state until cleanup. It may contain a bounded excerpt (1500 characters) of the user prompt for recommendation context. No transcript file is read or stored. Do not enter secrets into prompts.

The Stop hook returns one native continuation per detected skill-using turn. It includes candidate patterns, guidance, trade-offs and tests, and requests actual evidence-aware review by the current agent. It respects stop_hook_active; no infinite self-continuation. It does not block unrelated turns, grant permissions, claim visual tests were run, or automatically change a repository. Rule-based proposals are not proven defects.

The native adapter reads canonical Markdown at runtime through the shared engine. If native hooks are unavailable or fail, follow the skill-level review commands and disclose the limitation.

## Native source references

- Codex hooks: https://developers.openai.com/codex/hooks
- Codex skills: https://developers.openai.com/codex/skills
- Claude Code hooks: https://code.claude.com/docs/en/hooks
- Claude Code skills: https://code.claude.com/docs/en/skills

## Test

python3 -m unittest discover -s tests -p test_native_review.py

This test suite simulates documented native event payloads. It does not start an LLM session, certify all versions, or test enterprise policies. Review the CLI hook status and conduct a real smoke test after installation.
