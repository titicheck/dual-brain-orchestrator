# Single-Manifest Pure-Skill Packaging, Unified Official Mode, and Static Scope-Precedence Model Locking

## Context

In Antigravity, plugin enable/disable is atomic and any bundled top-level `rules/` folder injects globally into every session (`agy-customizations/docs/plugins.md`), while maintaining separate "manual" vs "global" modes or conversational model overrides creates tier drift.

## Decision

Ship a single-manifest pure-skill package rooted at [plugin.json](../../plugin.json) with zero bundled `rules/`, `hooks.json`, sidecars, or foreign-client plugin directories. Keep harness-neutral protocol rules in [execution-protocol.md](../../skills/orchestrator/references/execution-protocol.md) isolated from Antigravity bindings in [harnesses.md](../../skills/orchestrator/references/harnesses.md). The dev repo keeps root `AGENTS.md` without a `rules/` folder, while the local plugin mirror (`~/.gemini/config/plugins/orchestrator`) syncs strictly the 8-file runtime allowlist (`plugin.json`, `README.md`, `README.zh-CN.md`, `CHANGELOG.md`, `skills/orchestrator/**`) to pass `agy plugin validate --strict` cleanly.

Model-invocable [SKILL.md](../../skills/orchestrator/SKILL.md) unifies global/workspace thin-pointer adoption (`< 1,000` bytes), `/orchestrator` turns, and active-`bound_subagent_id` (or inbound `[Message]` wakeup with `sender in execution_subagent_ids`) wakeups under one **Target-Scoped Rule Resolution** law shared by `Gate 0` and two-stage **Static Execution Model Resolution** (target-workspace `<RULE[...]>` > global `~/.gemini/GEMINI.md` > `@[...]` shared rules > default `"flash"`, ignoring sibling workspaces and `plugins/*/rules/`). Stage 2 validates only the winning `Model` against live `invoke_subagent.Model` `enum` excluding `Orchestrator` virtual modes, failing closed on empty/invalid/excluded winners or unavailable `enum`; conversational requests never override static rules.

## Consequences

Projects importing shared rules need zero per-repo `orchestrator` config, target-workspace `orchestrator-model:` overrides apply automatically on the next stateless dispatch, and host model updates work without hardcoded allowlists. Full grammar, multi-target split/halt semantics, and tool-availability checks live in [SKILL.md](../../skills/orchestrator/SKILL.md) and [harnesses.md](../../skills/orchestrator/references/harnesses.md).
