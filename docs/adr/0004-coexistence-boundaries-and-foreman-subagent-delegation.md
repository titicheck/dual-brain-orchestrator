# Coexistence Boundaries, Three-Way Inbound Routing, and Isolated Subagent Orthogonality

## Context

In Antigravity workspaces, `AGENTS.md`/`GEMINI.md` rules propagate into child subagents, native `Orchestrator` sessions expose `exit_plan_mode`/`enter_plan_mode`, `/swarm` coordinates multi-agent boards, and native subagents (`research`, `code-review`, plugin/skill reviewers, parallel slice workers) run alongside the dual-brain primary agent. Without strict entry gating, sender-scoped routing, and a clear logical-vs-physical boundary, `orchestrator` risks recursing in children, starving orthogonal delegation, or colliding with non-bound replies.

## Decision

Enforce a single ordered Entry Gate where zero-CLI fast-paths precede one unified fail-closed `Gate 3(b)` funnel:
- **Activation & deference (`Gate 0`–`Gate 3(a)`):** Scope activation per **Target-Scoped Rule Resolution**, yield unconditionally to exact lowercase `exit_plan_mode`/`enter_plan_mode` and `/swarm` (including headerless forked-swarm framing), and verify uncompacted root origin with zero CLI calls.
- **Three-Way Inbound Routing & Fast-Path Ordering:** Classify `[Message]` replies strictly by `sender` (`bound_subagent_id` -> Route 1 `[plan review]`; other `execution_subagent_ids` -> Route 2 orphan `kill`; all others -> Route 3 normal `Trunk Session` handling except active-`bound_subagent_id` outer watchdogs). Route pure Q&A, stale watchdogs, and zero-mutation Route 3 replies straight through the zero-CLI fast-path; funnel every stateful action—edits/dispatches, Route 1, Route 2, and active-`bound_subagent_id` outer watchdogs—through one unified `Gate 3(b)` post-compaction origin and tool check.

Scope `orchestrator` mechanics (`orchestrator-model:`, `Living Memory Window`, `<plan>`/`<report>`, `[plan review]`, and orphan cleanup) exclusively to the single bound `Execution Subagent`, treating its `invoke_subagent` call purely as a physical transport carrier. All other native subagents remain orthogonal with zero `Living Memory Window` injection and native parent attribution.

## Consequences

Pure Q&A and zero-mutation replies incur zero CLI or subagent overhead before and after compaction, cross-route `Gate 3(b)` omissions are eliminated by construction, and orthogonal native subagents coexist cleanly. Normative rules and empirical recovery details live in [SKILL.md](../../skills/orchestrator/SKILL.md), [execution-protocol.md](../../skills/orchestrator/references/execution-protocol.md), [harnesses.md](../../skills/orchestrator/references/harnesses.md), [04-post-v1-host-primitives-and-model-matrix-audit.md](../../.scratch/archive/research/04-post-v1-host-primitives-and-model-matrix-audit.md), and [11-v1-to-v205-archived-telemetry-and-negative-results.md](../../.scratch/archive/research/11-v1-to-v205-archived-telemetry-and-negative-results.md).
