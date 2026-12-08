# Coexistence Boundaries, Three-Way Inbound Routing, and Isolated Subagent Orthogonality

## Context

In Antigravity workspaces, `AGENTS.md`/`GEMINI.md` rules propagate into child subagents, native `Orchestrator` sessions expose `exit_plan_mode`/`enter_plan_mode`, `/swarm` coordinates multi-agent boards, and native subagents (`research`, `code-review`, `egm-*` `Isolated Subagent`s, parallel slice workers) run alongside the dual-brain primary agent. Without strict entry gating, sender-scoped routing, and a clear logical-vs-physical boundary, `orchestrator` risks recursing in children, starving orthogonal subagent delegation, or colliding with non-bound replies.

## Decision

Enforce an ordered Entry Gate (Gate 0 activation authority -> Gate 1 unconditional deference to exact lowercase `exit_plan_mode`/`enter_plan_mode` -> Gate 2 `/swarm` and host-injected headerless forked-swarm deference -> Gate 3 uncompacted root check, zero-CLI Direct Answer Q&A fast-path, and fail-closed post-compaction `check-origin` before edits or dispatch) alongside Three-Way Inbound `[Message]` Routing (`sender == bound_subagent_id` -> `[plan review]`; `sender != bound_subagent_id` in `execution_subagent_ids` -> orphan `kill` without `[plan review]`; all other senders -> normal `Trunk Session` handling with zero `state.json` writes, except an outer watchdog wakeup for the active `bound_subagent_id` routed to harness recovery).

Scope `orchestrator` mechanics (`orchestrator-tier:`, `Living Memory Window`, `<plan>`/`<report>`, `[plan review]`, and orphan cleanup) **exclusively** to the single bound `Execution Subagent`, whose native `invoke_subagent` call is solely a physical transport carrier rather than a domain task subagent. All other native subagents (`research`, `code-review`, `egm-*`, in-plan parallel slices) remain orthogonal with zero `Living Memory Window` injection and untouched by `orchestrator-tier:`, with active-brain parent attribution (`Trunk Session` spawns read-only/review subagents; `Execution Subagent` delegates in-scope sub-tasks under native host tiering and `subagent-default-tier:`, no custom depth cap, and symmetric `waiting_for_dependents`/cascade-`kill` lifecycle recovery).

## Consequences

Pure Q&A turns execute with zero CLI or subagent overhead before and after compaction, while edits and `[plan review]` stay fail-closed and native engineering/`Isolated Subagent`s coexist cleanly. Normative rules and empirical `depth=2` / `waiting_for_dependents` / transcript-derived recovery details live in [SKILL.md](../../skills/orchestrator/SKILL.md), [execution-protocol.md](../../skills/orchestrator/references/execution-protocol.md), [harnesses.md](../../skills/orchestrator/references/harnesses.md), [04-post-v1-host-primitives-and-model-matrix-audit.md](../research/04-post-v1-host-primitives-and-model-matrix-audit.md), and [11-v1-to-v205-archived-telemetry-and-negative-results.md](../research/11-v1-to-v205-archived-telemetry-and-negative-results.md).
