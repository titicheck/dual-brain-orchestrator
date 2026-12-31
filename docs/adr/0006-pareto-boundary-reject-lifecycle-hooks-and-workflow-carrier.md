# Pareto Boundary: Reject Lifecycle Hooks, Workflow Carrier, Child Stripping, and Trunk Micro-Edit Exemptions

## Context

Following V1 benchmarking ([03-ab-benchmark-and-kv-cache-telemetry.md](../../.scratch/archive/research/03-ab-benchmark-and-kv-cache-telemetry.md)), a post-V1 architectural audit ([04-post-v1-host-primitives-and-model-matrix-audit.md](../../.scratch/archive/research/04-post-v1-host-primitives-and-model-matrix-audit.md)) evaluated adding `hooks.json` (`PreToolUse`) edit guards, replacing `invoke_subagent` with `run_workflow`, stripping inherited workspace rules from `Execution Subagent`, exempting `<= 5`-line micro-edits directly inside `Trunk Session`, and adding a conditional host transcript schema probe plus `Orchestrator (Neon)` checklist coverage.

## Decision

Freeze the pure-skill single-manifest architecture at its Pareto boundary: reject `hooks.json` (global synchronous `cmd /c` overhead and false-positive block hazards on unconfigured or native Orchestrator runs), reject `run_workflow` (denies non-preapproved tool calls and explicitly excludes single-task delegations), retain `TypeName="self"` inheritance without redundant `AGENTS.md` child-suppression prose (no `inheritCustomizations` flag exists in `agy.exe`), reject any `Trunk Session` micro-edit loophole so the zero-edit boundary stays strict and binary, and add only the zero-overhead conditional host transcript schema probe plus `Orchestrator (Neon)` documentation sync.

## Consequences

Preserves pure-skill zero-global-side-effect packaging (`ADR-0003`), keeps prefix-cached engineering skill inheritance (`karpathy-guidelines`, `verification-before-completion`) intact on `Execution Subagent`, protects frontier `Trunk Session` quota on follow-ups, and catches upstream JSONL schema drift without failing clean CI runs. Primary-source inspection proofs live in [04-post-v1-host-primitives-and-model-matrix-audit.md](../../.scratch/archive/research/04-post-v1-host-primitives-and-model-matrix-audit.md).
