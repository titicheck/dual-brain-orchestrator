# Checkpoint-Bounded Living Memory Inheritance (`v2.0.0` Stateless `Always-New` Snapshots)

## Context

An Antigravity `Execution Subagent` runs in its own native conversation rather than sharing the parent thread. Dumping full raw transcripts bloats context (`211-818 KB` vs Antigravity `read_file`'s `46,080`-byte / `800`-line limit) and lossy LLM summaries drop intent, while `L0-1` through `L0-4` measurements and `sim-vs-sim` backtests showed that an `Execution Subagent`'s memory after returning `<report>` carries zero net semantic value. `v2.0.0` therefore superseded `RESUME_EXISTING` incremental deltas, `prefix_digest` checks, and `Pure q=0` child-bloat heuristics with stateless one-shot `SPAWN_NEW` snapshots (`N_max = 1`), eliminating cross-dispatch `10 KB / N` compaction truncation.

## Decision

Provide a zero-dependency Python 3 stdlib CLI ([skills/orchestrator/scripts/sync_memory.py](../../skills/orchestrator/scripts/sync_memory.py)) exposing `check-origin`, `sync`, `bind`, and `reset` over `<Artifact Directory Path>/.system_generated/logs/transcript.jsonl` (with zero-copy sibling `transcript_full.jsonl` expansion) and a minimal 4-key `state.json` (`bound_subagent_id`, `execution_subagent_ids`, `retired_subagent_max_step`, `pending_sync`) under `<Artifact Directory Path>/scratch/orchestrator`. All `state.json` schema checks, transcript folding, and fail-closed `SKIP_SUBAGENT_SESSION` guards run before mutating state or clearing `pages/`.

On each `TRUNK` dispatch, `sync` exports the single lossless active-epoch `Living Memory Window` `[max(0, latest_checkpoint_step) .. max_folded_step]` paginated safely under `read_file` limits (`< 40,000` UTF-8 bytes and `<= 750` lines per page). Boundary-only `USER_INPUT` unwrapping and one-pass outer-envelope `SYSTEM_MESSAGE` quarantine (`execution_subagent_ids` + `retired_subagent_max_step`, including `-1` cancel-race isolation on `reset`) block spoofed payloads and late `<report>`s, while `state.json` tolerates and strips legacy `v1.1.x`/`v1.2.x` keys on read for seamless live upgrades.

## Consequences

Every `Execution Subagent` dispatch receives a fresh, lossless active-epoch `Living Memory Window` snapshot with zero `RESUME_EXISTING` delta tracking, `--force-spawn`, or `--tier` flags, and `v1.1.x`/`v1.2.x` sessions upgrade without `reset --purge`. Full CLI/parser contracts and empirical evidence live in [sync_memory.py](../../skills/orchestrator/scripts/sync_memory.py), [harnesses.md](../../skills/orchestrator/references/harnesses.md), [06-v2-stateless-benchmark-and-pareto-evaluation.md](../research/06-v2-stateless-benchmark-and-pareto-evaluation.md), and [11-v1-to-v205-archived-telemetry-and-negative-results.md](../research/11-v1-to-v205-archived-telemetry-and-negative-results.md).
