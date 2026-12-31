# v2.0.7 Ticket 27 Deadlock Airbags and Option B CogPrism Chamber Audit Ledger

> **Historical snapshot (2026-12-08, v2.0.7):** Chronological empirical record only; active contracts live in `skills/orchestrator/` and `docs/adr/`.

Zero-exemption, blind full-repository audit of `orchestrator` on top of `v2.0.7` (`2581022`) after applying [Ticket 27](../../orchestrator-v1/issues/27-deadlock-timeout-airbags-and-windows-stdin-guard.md) Option B deadlock-timeout airbags and Windows multiprocessing stdin guards, executed with `CogPrism v2.6.0 Chamber` (`M = 1`, clean `G_0` with zero in-repo ruler exemptions so all `43` tracked/working-tree artifacts enter `X_0` on equal footing).

> **Audit Metadata:**
> - **Run ID:** `orch-v207-t27-optionb-chamber-20261208`
> - **Date:** `2026-12-08`
> - **Target Baseline:** `v2.0.7` (`2581022`) + Ticket 27 Option B working-tree changes (`plugin.json` kept at `"2.0.7"`)
> - **Mode:** `MODULE_1_FIXED_BOUNDARY_PRISM_CHAMBER` (`CogPrism v2.6.0`, `M = 1`, `wave2_skipped_reason = single_shard`, `max_parallel_workers = 2`, `q2 = true`, `max_passes = 8`, `models = {"op2": "flash", "op3": "flash", "recombine": "flash"}`)
> - **Packing Load:** `43` files, `own_bytes = 557,797 B` (`544.7 KB`), `g0_doc_raw_bytes = 0 B` (zero in-repo ruler exemptions), `base_overhead_bytes = 179,200 B`, `load_bytes = 815,088.58 B` (`796.0 KB <= 1,100 KB`)
> - **Total Elapsed:** `923.97s` across `3` passes (`Pass 1: 379.83s REVISED / STRUCTURAL_CHANGE / op2=2, op3=0 / accepted=5, rejected=1 / p_chars=6,038`; `Pass 2: 324.95s REVISED / STRUCTURAL_CHANGE / op2=1, op3=0 / accepted=1, rejected=0 / p_chars=7,781`; `Pass 3: 219.18s CONVERGED / ZERO_EDITS / op2=0, op3=0 / accepted=0, rejected=0 / p_chars=7,781`)
> - **Final Status:** **`CONVERGED (ZERO_EDITS)`** | **`Q1 (frame_ceiling_confirmed)`:** `false` | **`m_shards`:** `1` | **`budget_gate_triggered`:** `false` | **Baseline Tests:** `39/39 OK` (`14.937s`)
> - **Lossless Archive Pointer:** `<ArtifactDir>/scratch/cogprism_orch_t27_optionb_20261208.json`

---

## 1. Empirical Trigger and Live Host Probe Verification

1. **Production Deadlock Incident (`L0-5` Wave 6, `2026-12-08`):**
   - `Execution Subagent` `7a036d66` (`step 196`, `20:23 -> 22:18 UTC+8`, ~2h stall) piped `run_update_chain(...)` (`ProcessPoolExecutor`) via PowerShell `@'...'@ | python -` (`<stdin>`) on Windows without `if __name__ == "__main__":`, causing a Windows `spawn` deadlock (`task-197`).
   - That `run_command` omitted `NotificationTimeoutSeconds` (`args = ['CommandLine', 'WaitMsBeforeAsync', 'toolSummary']`), leaving `Execution Subagent` (`waiting_for_dependents`) and `Trunk Session` waiting silently with zero stall wakeup.
2. **Live Antigravity `v2.39.0` `schedule(TimerCondition)` Probes (Zero `[UNPROBED]` Host Behavior):**
   - **Probe 1 (Race case -- child already replied before `schedule`):** `23a527b1` -> host returned `Wait cancelled (agent already has undelivered messages from 23a527b1-...)` synchronously (zero leaked timer).
   - **Probe 2 (In-flight case -- timer armed with `bind`):** `task-1003` (`180s`, `TimerCondition="070e0edc-..."`) auto-cancelled silently upon `<report>` delivery (`manage_task(Action="list")` returned `No background tasks are currently running`).
   - **Dogfood Self-Hosted Option B Dispatch (`task-1031` / `250c44aa`):** `Trunk Session` armed `task-1031` (`3600s` / `1h` `TimerCondition="250c44aa-..."`) in parallel with `sync_memory.py bind` (`step 1030-1031`); upon `<report>` arrival (`step 1033`), `manage_task(Action="list")` again confirmed silent host auto-cancel (`No background tasks are currently running`).

---

## 2. Converged Fact Ledger (`orch-v207-t27-optionb-chamber-20261208`)

- **Audited Subject (`X_0`):** `43` files (`docs/` `26` files / `322,599 B` / `57.83%`, `tests/` `3` files / `116,593 B` / `20.90%`, `skills/` `4` files / `64,626 B` / `11.59%`, root `.` `8` files / `50,144 B` / `8.99%`, `.out-of-scope/` `1` file / `3,386 B` / `0.61%`, `.github/` `1` file / `449 B` / `0.08%`).
- **Slice 1 (Urgent):** `(none)` (`39/39` baseline tests pass in `14.937s`).
- **Verified Cuts:** `(none)` (`OP-3` proposed `0` cuts; AST probe confirmed zero unused defs/constants across `sync_memory.py`, `test_package_contracts.py`, and `test_sync_memory.py`, and zero redundant Option B assertions).
- **Slice 2 (Polish):**
  - **`D-01 [MINOR/SILENT_FAIL_OPEN]`:** In [harnesses.md](../../../skills/orchestrator/references/harnesses.md#L92-L93) and [test_package_contracts.py](../../../tests/test_package_contracts.py#L403-L427), pre-fix `L92` (quota/API stop) and `L93` (plain-text `<report>` salvage or respawn) did not cancel an armed `Trunk Session` outer watchdog timer via `manage_task(Action="kill")` (contrasting with `L46` and `L90`), while `test_package_contracts.py` checked only `manage_task(Action="kill")` across all of Section 4 (`L90` alone satisfied it).
  - **`D-02 [MINOR/FAIL_SAFE]`:** Host task wakeups arrive as `<SYSTEM_MESSAGE> [Message] ... sender=<TrunkID>/task-N` (observed live on `task-25`), outside `execution_subagent_ids`, so they enter Route 3 ([SKILL.md:L33](../../../skills/orchestrator/SKILL.md#L33), [ADR-0004:L9](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md#L9)). Pre-fix Route 3 mandated zero `orchestrator` state mutation and zero `[plan review]` gating unconditionally, conflicting with [harnesses.md:L94](../../../skills/orchestrator/references/harnesses.md#L94) routing outer watchdog wakeups to recovery or Route 1 / Tier 2 salvage ([SKILL.md:L72](../../../skills/orchestrator/SKILL.md#L72) also sat solely under `[plan review]`).
  - **`D-03 [MINOR/FAIL_SAFE]`:** Pre-fix [harnesses.md:L92](../../../skills/orchestrator/references/harnesses.md#L92) stopped on child quota/capacity/API error without `manage_subagents(Action="kill")` (if `"idle"`) or `sync_memory.py reset`. That kept `bound_subagent_id` stuck on the aborted child (holding Gate 0(c) active at [SKILL.md:L25](../../../skills/orchestrator/SKILL.md#L25)), causing Turn N+1 prompts to re-enter `L92` and halt even after quota recovery or static `orchestrator-tier:` changes ([SKILL.md:L47](../../../skills/orchestrator/SKILL.md#L47)).
- **`Q1` & `F3` Authority Gates:** `Q1 = false`; accepted host ceilings remain bounded out-of-scope in [host-physical-ux-and-runtime-ceilings.md](../../../.out-of-scope/host-physical-ux-and-runtime-ceilings.md), [ADR-0006](../../../docs/adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md), and [ADR-0007](../../../docs/adr/0007-session-bound-command-ownership.md).
- **Load-Bearing Walls (`WALL-01..04`) & Rejected Register (`REJ-01`):**
  - `WALL-01` ([SKILL.md:L52-L54](../../../skills/orchestrator/SKILL.md#L52-L54)), `WALL-02` ([sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py)), `WALL-03` ([sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py)), and `WALL-04` ([execution-protocol.md:L1-L53](../../../skills/orchestrator/references/execution-protocol.md#L1-L53) and [harnesses.md:L20-L21](../../../skills/orchestrator/references/harnesses.md#L20-L21)) all held.
  - **`REJ-01`:** Refuted an `OP-2` sub-claim that `L93` needed `sync_memory.py reset` before respawn (`cmd_bind` atomically retires `prev_id` at `pending["synced_through"]` during `sync -> invoke_subagent -> bind`).

---

## 3. Post-Audit `D-01..D-03` Remediation (Pre-Closing-Verification)

Applied in the working tree while keeping [plugin.json](../../../plugin.json#L3) at `"2.0.7"` (no installed-plugin sync, commit, or push yet pending closing `CogPrism Chamber` verification):

1. **`D-01` & `D-03` ([harnesses.md](../../../skills/orchestrator/references/harnesses.md#L92-L94)):**
   - **`L92` (Quota / API error check first):** Cancels any armed `Trunk Session` watchdog timer via `manage_task(Action="kill")` (checking `manage_task(Action="list")` if needed after compaction), kills `"idle"` `<id>` via `manage_subagents(Action="kill")`, and runs `sync_memory.py reset` (clearing `bound_subagent_id` while retaining `execution_subagent_ids`) before reporting and stopping (still never silently switching `Model` and never respawning).
   - **`L93` (Stalled `"idle"` or `"stopped"`):** Cancels any armed `Trunk Session` watchdog timer via `manage_task(Action="kill")` before either salvaging completed work / a plain-text `<report>` (Route 1 / Tier 2, never respawn) or killing `"idle"` `<id>` and respawning via `sync -> invoke_subagent -> bind`.
   - **`L94` (Outer watchdog timer wakeup):** Explicitly ignores and stops if `bound_subagent_id` is already null or already reported; otherwise routes `"idle"`/`"stopped"` to `L92`/`L93` and `"running"`/`"waiting_for_dependents"` to bounded transcript-tail inspection (`kill` + `reset` if deadlocked/stalled, or yield/report without re-arming if actively progressing).
2. **`D-02` ([SKILL.md:L33](../../../skills/orchestrator/SKILL.md#L33), [SKILL.md:L72](../../../skills/orchestrator/SKILL.md#L72), and [ADR-0004:L9](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md#L9)):**
   - Added a narrow, client-neutral outer-watchdog exception to Route 3 for the active `bound_subagent_id` (passing Gate 3(b) first if compacted, routed to [harnesses.md Section 4](../../../skills/orchestrator/references/harnesses.md#4-recovery--model-quota-errors-on-antigravity)) and updated `SKILL.md:L72` to `Interrupts, Crashes & Outer Watchdog`, keeping `WaitMsBeforeAsync`, `10000`, `manage_task`, `schedule`, and `TimerCondition` absent from `SKILL.md` and `ADR-0004`.
3. **Non-Redundant Contract Coverage ([test_package_contracts.py](../../../tests/test_package_contracts.py#L330-L437)):**
   - Replaced the coarse Section 4 `manage_task(Action="kill")` check with per-bullet assertions across `Mid-flight` (`L90`), `Quota / API error` (`L92`), and `Stalled` (`L93`), locked `L92` `manage_subagents(Action="kill"` + `sync_memory.py reset`, locked `L94` already-null/reported stop behavior, locked Route 3 (`SKILL.md:L33` + `ADR-0004:L9`) and `SKILL.md:L72` wording, and asserted `schedule`/`TimerCondition` absence in `SKILL.md`.

---

## 4. Closing Chamber Audit (`orch-v207-t27-closing-chamber-20261208`), `D-01`/`D-02` Fixes, and `2880s` Sweet-Spot Calibration

### 4.1 Converged Fact Ledger (`orch-v207-t27-closing-chamber-20261208`)

- **Run ID & Config:** `orch-v207-t27-closing-chamber-20261208` (`CogPrism v2.6.0`, `M = 1`, `wave2_skipped_reason = single_shard`, `max_parallel_workers = 2`, `q2 = true`, `max_passes = 8`, `models = {"op2": "flash", "op3": "flash", "recombine": "flash"}`).
- **Packing Load:** `44` files, `own_bytes = 570,424 B`, `g0_doc_raw_bytes = 0 B`, `base_overhead_bytes = 179,200 B`, `load_bytes = 829,483.36 B <= 1,100 KB`.
- **Total Elapsed & Convergence:** `529.83s` across `2` passes (`Pass 1: 332.45s REVISED / STRUCTURAL_CHANGE / op2=2, op3=0 / accepted=4, rejected=0 / p_chars=3,868`; `Pass 2: 197.37s CONVERGED / ZERO_EDITS / op2=0, op3=0 / accepted=0, rejected=0 / p_chars=3,868`).
- **Outcome:** **`CONVERGED (ZERO_EDITS)`**, `Q1 (frame_ceiling_confirmed) = false`, `m_shards = 1`, `budget_gate_triggered = false`, baseline tests `39/39 OK` (`15.149s`), `0` Rejected, `WALL-01..04` all held.
- **Slice 1 (Urgent):** `(none)` (`0` urgent defects, `0` regressions on `D-01..D-03`).
- **Verified Cuts:** `(none)` (`OP-3` proposed `0` cuts; Q2 AST probe confirmed `0` duplicate defs across `sync_memory.py`, `test_package_contracts.py`, and `test_sync_memory.py`).
- **Slice 2 (Polish):**
  - **`D-01 [MINOR/SILENT_FAIL_OPEN]` ([harnesses.md:L59](../../../skills/orchestrator/references/harnesses.md#L59)):** Pre-fix `L59` checked `(a)` `"running"`/`"waiting_for_dependents"` and `(b)` retired `execution_subagent_ids`, without routing an un-reported `"idle"`/`"stopped"` `bound_subagent_id` through Section 4 (`L92-L93` quota-first / transcript-salvage / `manage_task(kill)`) before dispatching a new `Execution Subagent`.
  - **`D-02 [MINOR/SILENT_FAIL_OPEN]` ([harnesses.md:L84](../../../skills/orchestrator/references/harnesses.md#L84), [L94](../../../skills/orchestrator/references/harnesses.md#L94)):** Pre-fix `L94` checked only `"already null or already reported"`, which failed to ignore a still-armed timer from `sub-1` after `bound_subagent_id` rotated to `sub-2`.
- **Lossless Archive Pointer:** `<ArtifactDir>/scratch/cogprism_orch_t27_closing_20261208.json`.

### 4.2 Empirical `2880s` (`48 min`) Sweet-Spot Calibration

1. **Dec 2026 `Trunk Session` KV-Cache TTL Curve (`>= 30K` context same-model intervals, 5-min bins):**
   - `25-30m`: `n=13`, `0` cold (`<20%` hit), `0.0%` cold rate, `98.7%` avg hit.
   - `30-35m`: `n=38`, `2` cold, `5.3%` cold rate, `93.5%` avg hit.
   - `35-40m`: `n=4`, `0` cold, `0.0%` cold rate, `98.4%` avg hit.
   - `40-45m`: `n=5`, `1` cold (`40.3m`), `20.0%` cold rate, `80.6%` avg hit.
   - **`45-50m`:** `n=5`, `0` cold, **`0.0%` cold rate**, **`98.5%` avg hit** (`5/5` warm, up to `49.2m`).
   - **`50-55m`:** `n=4`, `2` cold, **`50.0%` cold rate**, **`49.1%` avg hit** (eviction cliff at `50.0m`: `51.9m -> 0.0%`, `52.5m -> 0.0%`).
   - `55-60m`: `n=5`, `2` cold, `40.0%` cold rate, `59.1%` avg hit (`>120m`: `n=22`, `95.5%` cold rate, `4.5%` avg hit).
2. **Post-`v2.0.4` `Execution Subagent` Wall-Clock Duration CDF (`n = 262` dispatches):**
   - `p50 = 2.3m`, `p75 = 5.4m`, `p90 = 14.7m`, `p95 = 30.8m`.
   - `> 30m`: `14/262` (`5.3%`); `> 45m`: `11/262` (`4.2%`); **`> 48m`: `10/262` (`3.8%`)**; `> 50m`: `8/262` (`3.1%`); `> 55m`: `8/262` (`3.1%`); `> 60m`: `8/262` (`3.1%`, with `0` tasks between `49.5m` and `60.1m` and `5` heavy waves in `60.1m-76.6m`).
3. **Pareto Dominance of `2880s` (`48 min`) Over `3600s` (`60 min`):**
   - `2880s` (`48 min`) wakes `2 min` inside the measured `45-50m` warm zone (`5/5` warm, `98.5%` avg hit) before the `50.0m` KV-cache eviction cliff while adding only `2/262` wakeups (`3.8%` vs `3.1%`), rescuing stalled dispatches `12 min` sooner, and refreshing the warm KV-cache window for `60-77m` waves so the subsequent `<report>` lands warm (`~$0.05` cache read vs `~$0.92` cold load). Note that the `45-55m` bin sample (`n=9`) remains small and can be refined as further telemetry accumulates.

### 4.3 Post-Audit `D-01`/`D-02` and `2880s` Remediation

Applied in the working tree while keeping [plugin.json](../../../plugin.json#L3) at `"2.0.7"` (no installed-plugin sync, commit, or push yet pending follow-up closing `CogPrism Chamber` pass):

1. **`D-01` ([harnesses.md:L59](../../../skills/orchestrator/references/harnesses.md#L59)):** Added explicit branch `(b)` routing un-reported `"idle"` or `"stopped"` `bound_subagent_id` through Section 4 (quota-first / transcript-salvage / watchdog cleanup) before proceeding, re-labeling retired cleanup as `(c)`.
2. **`2880s` Sweet Spot + `D-02` ([harnesses.md:L84](../../../skills/orchestrator/references/harnesses.md#L84), [L94](../../../skills/orchestrator/references/harnesses.md#L94)):** Switched default `DurationSeconds=3600` to `DurationSeconds=2880` (`48 min`), required `Prompt` to name `<conversationId>` verbatim (`Prompt="Outer watchdog for <conversationId>: ..."`), and updated `L94` to ignore the stale timer and stop when `bound_subagent_id` is already null, has already reported, or does not match the `<conversationId>` named in the watchdog `Prompt`.
3. **Non-Redundant Contract Coverage ([test_package_contracts.py](../../../tests/test_package_contracts.py#L388-L433)):** Switched `DurationSeconds=3600` to `DurationSeconds=2880` and added non-redundant checks for `L59(b)`, `L84` `<conversationId>` in `Prompt`, and `L94` stale-timer ID mismatch ignore.

---

## 5. Grand-Slam Chamber Audit (`orch-v207-t27-grand-slam-20261208`), `1,724`-Command Tier Validation, and `v2.0.8` Release

### 5.1 Converged Fact Ledger (`orch-v207-t27-grand-slam-20261208`)

- **Run ID & Config:** `orch-v207-t27-grand-slam-20261208` (`CogPrism v2.6.0`, `M = 1`, `wave2_skipped_reason = single_shard`, `max_parallel_workers = 2`, `q2 = true`, `max_passes = 8`, `models = {"op2": "flash", "op3": "flash", "recombine": "flash"}`).
- **Packing Load:** `44` files, `own_bytes = 576,730 B`, `g0_doc_raw_bytes = 0 B`, `base_overhead_bytes = 179,200 B`, `load_bytes = 836,672.2 B <= 1,100 KB`.
- **Total Elapsed & Convergence:** `468.67s` across `2` passes (`Pass 1: 332.09s REVISED / STRUCTURAL_CHANGE / op2=0/0, op3=0/0 / accepted=6, rejected=0 / p_chars=3,498`; `Pass 2: 136.57s CONVERGED / ZERO_EDITS / op2=0/0, op3=0/0 / accepted=0, rejected=0 / p_chars=3,498`).
- **Outcome:** **`CONVERGED (ZERO_EDITS)`**, `Q1 (frame_ceiling_confirmed) = false`, `m_shards = 1`, `budget_gate_triggered = false`, baseline tests `39/39 OK` (`14.976s`), `0` Urgent, `0` Polish, `0` Cuts, `0` Rejected, `WALL-01..04` all certified (`0` regressions).
- **Slice 1 (Urgent) & Slice 2 (Polish):** `(none)` (`0` defects).
- **Verified Cuts:** `(none)` (`0` cuts; Q2 AST probe across [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py#L1-L865), [test_package_contracts.py](../../../tests/test_package_contracts.py#L1-L740), and [test_sync_memory.py](../../../tests/test_sync_memory.py#L1-L1581) confirmed `top_defs=60/18/24 unused=[]` and `0` unused locals in `sync_memory.py`).
- **Lossless Archive Pointer:** `<ArtifactDir>/scratch/cogprism_orch_t27_grand_slam_20261208.json`.

### 5.2 Empirical `1,724`-Command `NotificationTimeoutSeconds` Tier Validation and `v2.0.8` Release Summary

1. **Post-`v2.0.4` `Execution Subagent` `run_command` Duration Telemetry (`n = 1,724`):**
   - **Synchronous fast-path (`<= 10s`):** `1,631 / 1,724` (`94.6%`) finished synchronously without backgrounding (`NotificationTimeoutSeconds` never triggered).
   - **Backgrounded commands (`> 10s`, `n = 93` / `5.4%`):**
     - `script_probe` (`n = 1`, `p50/p90/p95/max = 24s`): `0/1` (`0.0%`) false wakeup at `60s`.
     - `unit_test` (`n = 42`, `p50 = 58s`, `p90 = 163s`, `p95 = 175s`, `max = 266s`): `2/42` (`4.8%`) false wakeup at `180s`, `0/42` (`0.0%`) at `300s`.
     - `heavy_test` (`n = 48`, `p50 = 44s`, `p90 = 305s`, `p95 = 306s`, `max = 456s`): `0/48` (`0.0%`) false wakeup at `600s`.
     - `other` batch loop (`n = 2`, `p50 = 994s`, `max = 1,385s`): `1/2` (`1/1,724` or `0.06%` overall) at `1200s`.
   - The `60 / 180-300 / 600-1200` tier reference keeps aggregate false wakeups `< 0.2%` across all `1,724` commands (one-shot, waking only `Execution Subagent` for a single `manage_task(Action="status")` check) while catching genuine `spawn`/stdin deadlocks in `60s` instead of multi-hour silent stalls.
2. **`v2.0.8` Fixed-Tax & Release Closure:**
   - Static prompt delta vs `v2.0.7`: `+236 B` in [SKILL.md](../../../skills/orchestrator/SKILL.md), `+3,473 B` in [harnesses.md](../../../skills/orchestrator/references/harnesses.md) (loaded on demand for dispatch/recovery), and `+301 B` in [execution-protocol.md](../../../skills/orchestrator/references/execution-protocol.md) (`+0.12%` / `+$0.08` per `1k` core steps under `512K flat1m`), offset by net KV-cache warm-refresh savings on `60-77m` waves via the `2880s` outer watchdog (`48 min` < `50.0 min` eviction cliff).
   - Bumped version metadata to `2.0.8` across [plugin.json](../../../plugin.json#L3), [README.md](../../../README.md#L5), [README.zh-CN.md](../../../README.zh-CN.md#L5), [tests/test_package_contracts.py](../../../tests/test_package_contracts.py#L112), and [CHANGELOG.md](../../../CHANGELOG.md), resolved [Ticket 27](../../orchestrator-v1/issues/27-deadlock-timeout-airbags-and-windows-stdin-guard.md), synced the 8-file runtime allowlist to the local plugin directory with `agy plugin validate --strict` and CLI smoke verification, and committed and pushed to `origin/main`.
