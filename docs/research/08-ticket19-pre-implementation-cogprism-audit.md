# Ticket 19 Pre-Implementation CogPrism Module 1 Audit Ledger

Pre-implementation blind audit of [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md) (Part 1 `C1+` Pure-Navigator + Part 2 `300K` soft `/compact` reminder) against live runtime contracts, ADRs, unit/contract tests, and local production transcript probes (`Q2`).

> **Audit Metadata:**
> - **Run ID:** `orch-t19-pre-impl-m1`
> - **Date:** `2026-11-29`
> - **Mode:** `MODULE_1_FIXED_BOUNDARY_PRISM_CHAMBER` (`M = 1`, `q2 = true`, `max_passes = 8`, `models = {"op2": "flash", "op3": "flash", "recombine": "flash"}`, isolated read-only `cogprism-worker`)
> - **Total Elapsed:** `1,409.09s` across `3` passes
> - **Final Status:** **`CONVERGED`** (`ZERO_EDITS`, `p_chars = 9,117`)
> - **Frame Ceiling (`Q1`):** `q1_frame_ceiling_confirmed: true` (Part 2 only; Part 1 = `false`)
> - **Workspace Hygiene & Baseline:** `0` target file edits, `0` `__pycache__` artifacts, `33/33` unit/contract tests passing (`PYTHONDONTWRITEBYTECODE=1 py -3 -B -m unittest discover -s tests -t . -v`)

---

## 1. Immutable Scope (`G_0`, `X_0`) and Convergence Trajectory

- **Normative Rulers (`G_0`):**
  - ADRs: [ADR-0001](../adr/0001-unified-subagent-report-return-into-plan-review.md), [ADR-0002](../adr/0002-checkpoint-bounded-living-memory-inheritance.md), [ADR-0004](../adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md), [ADR-0006](../adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md), and [ADR-0007](../adr/0007-session-bound-command-ownership.md).
  - Package & runtime contracts: [test_package_contracts.py](../../tests/test_package_contracts.py), [test_sync_memory.py](../../tests/test_sync_memory.py), [plugin.json](../../plugin.json), [README.md](../../README.md), and [host-physical-ux-and-runtime-ceilings.md](../../.out-of-scope/host-physical-ux-and-runtime-ceilings.md).
  - Exclusions: [Ticket 20](../../.scratch/orchestrator-v1/issues/20-right-brain-mega-dispatch-tail-and-trunk-30m-ttl-breach.md) (`Status: wontfix`) and [Ticket 13](../../.scratch/orchestrator-v1/issues/13-v113-empirical-watch-and-residual-boundaries.md) (`Status: resolved`).
- **Audited Artifact Boundary (`X_0`):**
  - [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md) and [07-v2-live-production-telemetry-and-l0-5-validation.md](07-v2-live-production-telemetry-and-l0-5-validation.md) (Sections 6-7) evaluated against live [SKILL.md](../../skills/orchestrator/SKILL.md), [harnesses.md](../../skills/orchestrator/references/harnesses.md), [execution-protocol.md](../../skills/orchestrator/references/execution-protocol.md), [sync_memory.py](../../skills/orchestrator/scripts/sync_memory.py), and `tests/*`.

| Pass | Elapsed | Status / Equivalence Class | `op2` Findings | `op3` Cuts | Seams Verified | `P` Size (chars) | Key Progression |
|---|---:|---|---:|---:|---:|---:|---|
| Pass 1 | `551.89s` | `REVISED / STRUCTURAL_CHANGE` | `6` | `2` | `4` | `8,248` | Verified `D-01..D-06`, `CUT-01..CUT-02`, `F3-01..F3-02`, `Q1 = true` (Part 2 only), and rejected `OP3-CUT-2` overreach |
| Pass 2 | `492.31s` | `REVISED / STRUCTURAL_CHANGE` | `1` | `0` | `6` | `9,117` | Added `D-07` (`SKILL.md:L52 -> L53` sync-before-research ordering seam) and cross-verified `Q2` probes |
| Pass 3 | `364.87s` | **`CONVERGED / ZERO_EDITS`** | `0` | `0` | `4` | `9,117` | Full primary-source & `Q2` re-verification with zero remaining defects or cuts |

---

## 2. Converged Pointer-to-Fact Ledger (`P*`)

### Section 1 -- Verified Defects

#### Slice 1 (Urgent)

- **`D-01 [MAJOR/SILENT_FAIL_OPEN]`**
  - *Target:* [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L44-L45); [SKILL.md](../../skills/orchestrator/SKILL.md#L52), [SKILL.md](../../skills/orchestrator/SKILL.md#L66-L70)
  - *Ruler:* `G_0` Ticket 19 Part 2 & [ADR-0001](../adr/0001-unified-subagent-report-return-into-plan-review.md#L3)
  - *Finding:* Part 2 reads `trunk_ctx_tokens` pre-dispatch ([SKILL.md](../../skills/orchestrator/SKILL.md#L52)) and triggers at Exit 3 ([SKILL.md](../../skills/orchestrator/SKILL.md#L70)) without re-running `sync`. `Q2` probe on `4` clean `v2.0.1` roots (`131` dispatches, `105` Exit 3) measured `6` FN (`L0-5:436->451` `299,413->313,153`; `cogprism-1:401->427` `279,339->351,815`; `cogprism-1:1415->1470` `194,068->312,468` [`+118.4K`]; `cogprism-2:443->458` `299,898->307,001`; `cogprism-2:760->779` `287,520->301,537`; `cogprism-2:1739->1757` `281,589->322,014`) + `2` FP after mid-cycle `CHECKPOINT` (`L0-5:770->815` `486,793->76,810`; `cogprism-1:1662->1696` `504,700->51,717`) = `8/56` (`14.3%`) `>=300K` errors, plus `cogprism-1 ckpt@255` (`356,878` tok) compacting with `0` triggered Exit 3s.

- **`D-02 [MAJOR/SILENT_FAIL_OPEN]`**
  - *Target:* [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L17), [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L33), [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L40); [SKILL.md](../../skills/orchestrator/SKILL.md#L34), [SKILL.md](../../skills/orchestrator/SKILL.md#L49-L61), [SKILL.md](../../skills/orchestrator/SKILL.md#L66-L69)
  - *Ruler:* `G_0` Ticket 19 Goal
  - *Finding:* Part 1 scopes edits solely to `SKILL.md` `Trunk Session Planning Turn` (`L40`), leaving Route 1 `[plan review]` chained Exit 1/2 dispatches ([SKILL.md](../../skills/orchestrator/SKILL.md#L68-L69); [07-...md](07-v2-live-production-telemetry-and-l0-5-validation.md#L182-L183): `221/1,212 = 18.2%` reads, `dispatch_next` `n=22` avg `6.59` `read_file`/review) and `Direct Answer Gate` read-only code reviews ([SKILL.md](../../skills/orchestrator/SKILL.md#L34)) unoffloaded.

- **`D-03 [MAJOR/PERF_OOM_SCALE]`**
  - *Target:* [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L19), [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L33); [SKILL.md](../../skills/orchestrator/SKILL.md#L1-L71); [harnesses.md](../../skills/orchestrator/references/harnesses.md#L1-L104)
  - *Ruler:* `G_0` Ticket 19 Goal
  - *Finding:* `C1+` routes `>=10 KB` unknown files to `research` Pure Navigator (`28s+/$0.065+` per [07-...md](07-v2-live-production-telemetry-and-l0-5-validation.md#L256)), but `SKILL.md` (`14,030 B`, `71` lines) and `harnesses.md` (`10,770 B`, `104` lines) both exceed `10 KB` while requiring verbatim protocol/envelope text ([harnesses.md](../../skills/orchestrator/references/harnesses.md#L66-L83)) across compaction re-reads (`82` calls / `864.5 KB` per [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L19)).

- **`D-04 [MAJOR/SILENT_FAIL_OPEN]`**
  - *Target:* [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L44); [sync_memory.py](../../skills/orchestrator/scripts/sync_memory.py#L704-L708)
  - *Ruler:* [ADR-0002](../adr/0002-checkpoint-bounded-living-memory-inheritance.md#L18) & `G_0` Ticket 19 Part 2
  - *Finding:* Ticket 19 `L44` specifies scanning the latest `PLANNER_RESPONSE` without restricting `step_idx >= window_start` ([sync_memory.py](../../skills/orchestrator/scripts/sync_memory.py#L705-L706)); when `CHECKPOINT` follows the latest `PLANNER_RESPONSE` ([test_sync_memory.py](../../tests/test_sync_memory.py#L386-L393)), an unbounded scan leaks pre-compaction tokens instead of failing open to `null`.

#### Slice 2 (Polish)

- **`D-05 [MINOR/FAIL_SAFE]`**
  - *Target:* [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L44); [sync_memory.py](../../skills/orchestrator/scripts/sync_memory.py#L649-L661), [sync_memory.py](../../skills/orchestrator/scripts/sync_memory.py#L688), [sync_memory.py](../../skills/orchestrator/scripts/sync_memory.py#L701), [sync_memory.py](../../skills/orchestrator/scripts/sync_memory.py#L723); [test_sync_memory.py](../../tests/test_sync_memory.py#L202-L210), [test_sync_memory.py](../../tests/test_sync_memory.py#L236-L239)
  - *Ruler:* `G_0` [test_sync_memory.py](../../tests/test_sync_memory.py#L202-L210), [test_sync_memory.py](../../tests/test_sync_memory.py#L236-L239)
  - *Finding:* Ticket 19 `L44` (`"optional ... trunk_ctx_tokens: <int | null>"`) conflicts with `_emit_action` sharing across all `3` `sync` exits because `tests/test_sync_memory.py` asserts exact 4-key dict equality on `SKIP_SUBAGENT_SESSION` (`L202-L210`) and empty-transcript `SPAWN_NEW` (`L236-L239`).

- **`D-06 [MINOR/SILENT_FAIL_OPEN]`**
  - *Target:* [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L25), [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L33), [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L40); [SKILL.md](../../skills/orchestrator/SKILL.md#L16), [SKILL.md](../../skills/orchestrator/SKILL.md#L37); [harnesses.md](../../skills/orchestrator/references/harnesses.md#L3), [harnesses.md](../../skills/orchestrator/references/harnesses.md#L97-L104)
  - *Ruler:* [ADR-0004](../adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md#L24) & [harnesses.md](../../skills/orchestrator/references/harnesses.md#L3)
  - *Finding:* Part 1 embeds Antigravity-specific FastKit/`research` routing solely in `SKILL.md` without harness isolation or fallback when FastKit MCP or `TypeName="research"` is unavailable ([SKILL.md](../../skills/orchestrator/SKILL.md#L37) checks only `invoke_subagent`/`manage_subagents`), and `L25` assumes `flash` tier via workspace rule despite [SKILL.md](../../skills/orchestrator/SKILL.md#L16) leaving `research` untouched by `orchestrator-tier:`.

- **`D-07 [MINOR/SILENT_FAIL_OPEN]`**
  - *Target:* [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L33), [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L40); [SKILL.md](../../skills/orchestrator/SKILL.md#L52-L53), [SKILL.md](../../skills/orchestrator/SKILL.md#L61); [sync_memory.py](../../skills/orchestrator/scripts/sync_memory.py#L704-L723); [test_package_contracts.py](../../tests/test_package_contracts.py#L501-L510)
  - *Ruler:* [ADR-0002](../adr/0002-checkpoint-bounded-living-memory-inheritance.md#L18) & Ticket 19 Part 1 single-sync planning assumption
  - *Finding:* [SKILL.md](../../skills/orchestrator/SKILL.md#L52) (`Synchronize First`) runs before `L53` (`Depth Matching`), staging `pending_sync={"synced_through": S_0}` and `pages/` up to `S_0`; when `L53` spawns async `invoke_subagent(TypeName="research")` under `C1+` and resumes on Route 3 ([SKILL.md](../../skills/orchestrator/SKILL.md#L33)) at `S_1 > S_0`, proceeding directly to `L61` leaves `pages/` missing `[S_0+1..S_1]` `PLANNER_RESPONSE`s and `pending_sync`/`trunk_ctx_tokens` stale (or dangling if aborted), whereas re-running `L52` pays double `list+sync` (`~2.5s` CLI latency) on every research-assisted planning turn.

---

### Section 2 -- Verified Cuts

- **`CUT-01` (Gated by `F3-01`)**
  - *Target:* [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L42-L50), [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L55-L56)
  - *Evidence:* Pre-implementation (`0` live callers); `sync` stdout consumed solely by `Trunk Session` ([SKILL.md](../../skills/orchestrator/SKILL.md#L52), [SKILL.md](../../skills/orchestrator/SKILL.md#L68-L69)) under exact 4-key contract ([test_sync_memory.py](../../tests/test_sync_memory.py#L202-L210), [test_sync_memory.py](../../tests/test_sync_memory.py#L236-L239)); `Q2` probe shows `8/56` (`14.3%`) `>=300K` Exit 3 error, `50/105` (`47.6%`) Exit 3 banner rate, and `24/26` (`92.3%`) `200K` crossings outside `ROUTE1_RB` ([07-...md](07-v2-live-production-telemetry-and-l0-5-validation.md#L303)).
  - *Rulers / Anchors:* [ADR-0002](../adr/0002-checkpoint-bounded-living-memory-inheritance.md#L18) (`LMW`-only sync), [README.md](../../README.md#L44) (manual `/compact` tip), [ADR-0006](../adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md#L15) & [host-physical-ux-and-runtime-ceilings.md](../../.out-of-scope/host-physical-ux-and-runtime-ceilings.md#L8-L11).

- **`CUT-02` (Gated by `F3-02`)**
  - *Target:* [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L33), [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L40) (FastKit coupling, rigid `<300L/<10KB/<=2` numeric caps, and single large-file `research` routing)
  - *Evidence:* `0` `fastkit`/`outline`/`batch_search` references in `skills/` or `tests/`; [plugin.json](../../plugin.json) & [README.md](../../README.md#L69) declare a standalone zero-dependency skill; `Q2` probe shows `128/128` (`41/41` `L0-5`, `33/33` `cogprism-1`, `54/54` `cogprism-2`) `>=10KB` full workspace reads use `.py`/`.pyi`/`.md`/`.json`/`.toml` supported by FastKit `outline` (`outline` calls: `L0-5=0`, `cogprism-1=2`, `cogprism-2=4`), while [07-...md](07-v2-live-production-telemetry-and-l0-5-validation.md#L256-L258) never benchmarked `outline` on `S2`/`S3`.
  - *Rulers / Anchors:* external FastKit plugin `rules/AGENTS.md` (`Rules 1-3`, when FastKit is installed), [Ticket 15](../../.scratch/orchestrator-v1/issues/15-tier1-verification-blind-spot-and-trunk-overread.md#L27) (rejecting rigid `read_file` caps).

---

### Section 3 -- F3 Authority Gates & Q1 Status

- **`F3-01 [SCOPE/DESIGN GATE]`**
  - *Scope:* [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L42-L50), [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L55), [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L65) vs [ADR-0002](../adr/0002-checkpoint-bounded-living-memory-inheritance.md#L18), [ADR-0006](../adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md#L15), [host-physical-ux-and-runtime-ceilings.md](../../.out-of-scope/host-physical-ux-and-runtime-ceilings.md#L8-L11)
  - *Gate Condition:* Maintainer locked Part 2 (`300K` Exit 3 reminder via `sync_memory.py sync`) in Ticket 19 `L55`/`L65`; applying `CUT-01` requires maintainer confirmation to drop Part 2 (or accept `Q1` sensor limits + fix `D-04`/`D-05` and mid-cycle compaction invalidation).

- **`F3-02 [SCOPE/PACKAGING GATE]`**
  - *Scope:* [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L33), [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L40) vs [plugin.json](../../plugin.json#L1-L6) & [harnesses.md](../../skills/orchestrator/references/harnesses.md#L3), [harnesses.md](../../skills/orchestrator/references/harnesses.md#L97-L104)
  - *Gate Condition:* Accepting `CUT-02` drops FastKit-specific tool names/caps from standalone `orchestrator/SKILL.md` while retaining non-FastKit cross-file/Wave N+1 Pure-Navigator `research` guidance (`D-02`) within [ADR-0004](../adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md#L25)/[ADR-0006](../adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md) boundaries; requires maintainer sign-off because `C1+` was marked `[DECIDED]` at Ticket 19 `L32`, `L63`.

- **`Q1 = true (Part 2 only; Part 1 = false)`**
  - *Scope:* [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L27), [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L44-L45); [ADR-0006](../adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md#L15); [SKILL.md](../../skills/orchestrator/SKILL.md#L34), [SKILL.md](../../skills/orchestrator/SKILL.md#L52), [SKILL.md](../../skills/orchestrator/SKILL.md#L68-L70); [07-...md](07-v2-live-production-telemetry-and-l0-5-validation.md#L303)
  - *Diagnosis:* Under `X_0`'s inherited [ADR-0006](../adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md#L15) (zero hooks/sidecars), Antigravity non-exposure of prompt token counts ([Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md#L44)), and zero-extra-CLI-calls constraint (`L27`, `L44`), `sync_memory.py sync` runs strictly pre-dispatch and never at Exit 3, Q&A, or Route 3. Binding an Exit 3 `>=300K` UX trigger to a pre-dispatch sensor is a structural framing contradiction: `Q2` probe across `4` clean `v2.0.1` roots (`131` dispatches, `105` Exit 3) confirmed `8/56` (`14.3%`) `>=300K` Exit 3 error (`6` FN up to `+118.4K`, `2` FP post-`CHECKPOINT` down to `51.7K`/`76.8K`) and `cogprism-1 ckpt@255` (`356,878` tok) compacting with `0` triggered Exit 3s, while [07-...md](07-v2-live-production-telemetry-and-l0-5-validation.md#L303) shows `24/26` (`92.3%`) `200K` crossings occur outside `ROUTE1_RB`. Part 1 has no frame ceiling once `D-02`/`D-03`/`D-06`/`D-07`/`CUT-02` are resolved.

---

### Section 4 -- Load-Bearing Walls & Rejected Register

- **Load-Bearing Wall 1:** `[skills/orchestrator/scripts/sync_memory.py:L649-L661, L704-L708] <- [ADR-0002:L18; tests/test_sync_memory.py:L202-L210, L236-L239, L386-L393]`
- **Load-Bearing Wall 2:** `[skills/orchestrator/SKILL.md:L16, L34, L37; plugin.json:L1-L6] <- [ADR-0004:L24-L25; ADR-0006:L15; tests/test_package_contracts.py:L116-L128, L167, L199]`
- **Rejected Cut:** `[REJECTED-CUT: OP3-CUT-2 partial overreach on .scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md:L25] <- [07-...md:L155 (trunk_research_spawns = 0 across 7 clean v2.0.1 Trunks despite SKILL.md:L16); 07-...md:L182-L183 (dispatch_next avg 6.59 read_file/review); plugin.json (external FastKit plugin rules/AGENTS.md is not bundled in standalone orchestrator)]`
- **Rejected Q1 Dismissal:** `[REJECTED-Q1-DISMISSAL: OP-2 S1 frame_ceiling_in_x0=false] <- [19-...md:L27, L44-L45; SKILL.md:L52, L70; 07-...md:L303; Q2 probe 4 v2.0.1 roots 8/56 (14.3%) >=300K Exit 3 error + ckpt@255 0 triggers]`

---

## 3. Verified `Q2` Live Probe & Cross-Seam Evidence Summary

- **Schema & Token Integrity (`150` transcripts):** Verified `3,085` `PLANNER_RESPONSE` records (`0` missing/zero token fields, `statuses={'DONE': 3085}`), plus `1,831` `PLANNER_RESPONSE` entries across the `4` `v2.0.1` roots (`L0-5` `4980f614`, `cogprism-1` `e12a468a`, `cogprism-2` `9621ad41`, `R76S` `10f57cd5`) with `0` missing token records and `SYSTEM_MESSAGE` step-0 origin checks on `80ee03f2`, `d374649a`, and `aa9e6f1b`.
- **Exit 3 Pre-Dispatch Sensor Replay (`4` clean `v2.0.1` roots):** Across `131` dispatches and `105` Exit 3 returns, pre-dispatch `sync` watermarks yielded `48` TP, `49` TN, `6` FN (up to `+118.4K` at `cogprism-1:1415->1470`), and `2` FP (`486.8K -> 76.8K`, `504.7K -> 51.7K` after mid-cycle `CHECKPOINT`) = `8/56` (`14.3%`) error on `>=300K` predictions, while `cogprism-1` reached `356,878` tokens at `ckpt@255` (`351,780` input+cache at step `253`) with `0` triggered Exit 3 reminders.
- **FastKit `outline` Coverage & `D-07` Ordering Seam:** `128/128` `>=10KB` full workspace reads in `L0-5` (`41/41`), `cogprism-1` (`33/33`), and `cogprism-2` (`54/54`) targeted `.py`/`.pyi`/`.md`/`.json`/`.toml` extensions supported by FastKit `outline`, yet `outline` calls totaled `L0-5=0`, `cogprism-1=2`, `cogprism-2=4`. Cross-seam inspection confirmed `SKILL.md:L52` (`Synchronize First`) precedes `L53` (`Depth Matching`), while [test_package_contracts.py](../../tests/test_package_contracts.py#L501-L510) enforces `manage_subagents(Action="list")` before `sync` and [sync_memory.py](../../skills/orchestrator/scripts/sync_memory.py#L704-L723) stages `pending_sync`/`pages/` up to `max_folded_step` before `L53` async `research` wakeup on Route 3.
- **Read-Only Contract Baseline:** `PYTHONDONTWRITEBYTECODE=1 py -3 -B -m unittest discover -s tests -t . -v` passed `33/33` tests in `11.332s`-`12.618s` with `0` FastKit/outline/batch_search/`trunk_ctx_tokens` references in `skills/` or `tests/` and verified file sizes `SKILL.md = 14,030 B / 71 lines`, `harnesses.md = 10,770 B / 104 lines`, `execution-protocol.md = 5,614 B / 53 lines`.

---

## 4. Maintainer F3 Resolution and Implementation Status (2026-11-29)

- **`F3-01 = Option A` (`CUT-01` Accepted -- Part 2 Dropped):** The maintainer confirmed dropping Part 2 (`sync_memory.py` `"trunk_ctx_tokens"` and Exit 3 soft `/compact` reminder) due to the `Q1 = true` pre-dispatch sensor ceiling (`8/56 = 14.3%` Exit 3 error, `24/26 = 92.3%` `200K` crossings outside `ROUTE1_RB`, `50/105 = 47.6%` repeat banner rate). Both [sync_memory.py](../../skills/orchestrator/scripts/sync_memory.py) and [test_sync_memory.py](../../tests/test_sync_memory.py) remain untouched, and users rely on the native real-time UI context meter plus [README.md](../../README.md) manual `/compact` guidance.
- **`F3-02 = Option A` (`CUT-02` Accepted -- Standalone Pure-Navigator Implemented):** Part 1 was implemented surgically in [SKILL.md](../../skills/orchestrator/SKILL.md) without FastKit coupling or rigid numeric read caps, resolving all four Part 1 audit defects (`D-02`, `D-03`, `D-06`, `D-07`):
  - **`D-02`:** Pure-Navigator guidance applied to Direct Answer Gate Step 6 read-only reviews/explanations and `[plan review]` Exit 1 / Exit 2 follow-up dispatches as well as `Trunk Session` planning.
  - **`D-03`:** Small known targets, already-localized line slices, and verbatim protocol/reference documents explicitly exempted for direct reads in `Trunk Session`.
  - **`D-06`:** Smooth fallback to direct read-only search and targeted reads when an isolated read-only navigator subagent is unavailable in the host client (plus full-read fallback when returned coordinates miss).
  - **`D-07`:** `Depth Matching & Read-Only Investigation` moved strictly before `Synchronize Before Dispatch` (`Then run \`sync\``) in `Trunk Session Planning Turn` and before `sync` in `[plan review]` Exit 1 / Exit 2.
- **Verification & Ticket Closure:** Contract test `test_ticket19_pure_navigator_and_investigate_before_sync_contracts` in [test_package_contracts.py](../../tests/test_package_contracts.py) locks all `CUT-01`/`CUT-02`/`D-02`/`D-03`/`D-06`/`D-07` invariants, the full `34/34` test suite passes, and [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md) is closed as `resolved`.
