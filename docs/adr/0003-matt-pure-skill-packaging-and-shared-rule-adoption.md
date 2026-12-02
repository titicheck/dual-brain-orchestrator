# Single-Manifest Pure-Skill Packaging, Unified Official Mode, and Static Scope-Precedence Tiering

## Context

In Antigravity, plugin enable/disable is atomic and any bundled top-level `rules/` folder injects globally into every session (`agy-customizations/docs/plugins.md`), while maintaining separate "manual" vs "global" modes or conversational `/orchestrator <tier>` overrides creates tier drift.

## Decision

Ship a single-manifest pure-skill package rooted at [plugin.json](../../plugin.json) with **zero** bundled `rules/`, `hooks.json`, sidecars, or `.claude-plugin`/`.codex-plugin` directories, keeping harness-neutral protocol rules in [execution-protocol.md](../../skills/orchestrator/references/execution-protocol.md) separated from Antigravity runtime bindings in [harnesses.md](../../skills/orchestrator/references/harnesses.md). The development repository retains root `AGENTS.md` (Matt template) with zero `rules/` directory, whereas local plugin installation (`~/.gemini/config/plugins/orchestrator`) syncs **only** the runtime allowlist (`plugin.json`, `README.md`, `skills/orchestrator/**`, excluding dev-repo `AGENTS.md`, `.scratch/`, `tests/`, and `docs/`) so the installed plugin passes `agy plugin validate --strict` with zero warnings.

Model-invocable [SKILL.md](../../skills/orchestrator/SKILL.md) frontmatter (omitting `disable-model-invocation` and casual name triggers) runs one unified Official Orchestrator workflow across explicit `AGENTS.md`/`GEMINI.md` thin-pointer adoption (`< 1,000`-byte pre-load gate pointing to `SKILL.md`), literal `/orchestrator` turns (including continuations and approvals), and inbound wakeups when `state.json` holds a non-null `bound_subagent_id`. Execution tier locks exclusively to static `orchestrator-tier:` directives in strict specificity order (**workspace `AGENTS.md`/`GEMINI.md` > global `~/.gemini/GEMINI.md` > `@[...]` shared rules > default `"flash"`**, last declaration winning within a rendered block); conversational requests never override it, and invalid directives halt dispatch.

## Consequences

Everyday projects importing shared rules need zero `orchestrator` config while per-project overrides take effect automatically on the next stateless dispatch, without breaking `agy plugin validate --strict` on the installed plugin. Tool availability (`invoke_subagent`, `manage_subagents`) is verified only after Entry Gates and the Direct Answer Q&A fast-path pass.
