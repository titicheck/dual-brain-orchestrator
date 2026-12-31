# v2.0.5 Clean Full-Repository CogPrism v2.6.0 Chamber Audit Ledger

> **Historical snapshot (2026-12-07, v2.0.5):** Chronological empirical record only; active contracts live in `skills/orchestrator/` and `docs/adr/`.

Zero-exemption, blind full-repository audit of `orchestrator` at commit `6530309` (`v2.0.5` plus `8d353e7` `O(N)` `fold_jsonl_file` optimization, Windows retry hardening, and Matt SSOT cleanup) executed with `CogPrism v2.6.0 Chamber` (`M = 1`, clean `G_0` with zero in-repo ruler exemptions so all `41` tracked artifacts enter `X_0` on equal footing).

> **Audit Metadata:**
> - **Run ID:** `orch-full-repo-v260-chamber-clean-20261207`
> - **Date:** `2026-12-07`
> - **Target Commit:** `6530309` (`v2.0.5` + `8d353e7` `O(N)` `fold_jsonl_file` / Windows retry hardening & Matt SSOT cleanup)
> - **Mode:** `MODULE_1_FIXED_BOUNDARY_PRISM_CHAMBER` (`CogPrism v2.6.0`, `M = 1`, `wave2_skipped_reason = single_shard`, `max_parallel_workers = 2`, `q2 = true`, `max_passes = 8`, `models = {"op2": "flash", "op3": "flash", "recombine": "flash"}`)
> - **Packing Load:** `41` files, `own_bytes = 491,054 B` (`479.5 KB`), `g0_doc_raw_bytes = 0 B` (zero in-repo ruler exemptions), `base_overhead_bytes = 179,200 B`, `load_bytes = 739,001.56 B` (`721.7 KB <= 1,100 KB`)
> - **Total Elapsed:** `813.67s` across `2` passes (`Pass 1: 496.72s REVISED / STRUCTURAL_CHANGE / op2=2, op3=5 / p_chars=5,237`; `Pass 2: 316.94s CONVERGED / ZERO_EDITS / op2=0, op3=0 / p_chars=5,237`)
> - **Final Status:** **`CONVERGED (ZERO_EDITS)`** | **`Q1 (frame_ceiling_in_x0)`:** `false` | **Baseline Tests:** `36/36 OK`
> - **Lossless Archive Pointer:** `<ArtifactDir>/scratch/cogprism_orch_full_v260_clean_20261207.json`

---

## 1. Immutable Scope (`G_0`, `X_0`) and 2-Pass Convergence Trajectory

- **Objective Task Direction (`G_0`):** `Full-repository audit of <RepoRoot>.` (Zero preset defect hints and zero in-repo ruler exemptions; Layer-1 operators `OP-1`, `OP-2`, `OP-3` and `L-1`..`L-3` serve as the sole objective rulers.)
- **Audited Subject (`X_0`):** `Full repository <RepoRoot> at HEAD commit 6530309.`
  - Single shard `S1` (`41` tracked files, `491,054 B` across `docs/` `24` files / `279,500 B` / `56.92%`, `tests/` `3` files / `103,102 B` / `21.00%`, `skills/` `4` files / `61,043 B` / `12.43%`, root `.` `8` files / `43,574 B` / `8.87%`, `.out-of-scope/` `1` file / `3,386 B` / `0.69%`, `.github/` `1` file / `449 B` / `0.09%`; `.scratch/` parked observation [Ticket 24](../../orchestrator-v1/issues/24-v204-high-context-stdout-spills-and-markdown-reread-watch.md) excluded per default `Chamber` scratch rules).

| Pass | Elapsed | Status / Equivalence Class | `op2` Raw Defects | `op3` Raw Cuts | Accepted / Rejected | `P` Size (chars) | Key Progression |
|---|---:|---|---:|---:|---:|---:|---|
| Pass 1 | `496.72s` (`352.47s` + `144.25s`) | `REVISED / STRUCTURAL_CHANGE` | `2` (`0` unsafe cuts) | `5` (`0` overreach) | `9` accepted / `0` rejected | `5,237` | Established `D-01`, `D-02`, `CUT-01`..`CUT-05`, `Q1 = false`, `WALL-01`..`WALL-04`; `0` Slice 1 urgent defects |
| Pass 2 | `316.94s` (`216.41s` + `100.52s`) | **`CONVERGED / ZERO_EDITS`** | `0` (`0` unsafe cuts) | `0` (`0` overreach) | `0` accepted / `0` rejected | `5,237` | Re-verified all primary-source coordinates, `Q2` probes, and load-bearing walls with `0` edits and `0` rejections |

---

## 2. Converged Fact Ledger (`P*`)

### 2.1 Verified Defects

#### Slice 1 (Urgent)
- `(none)` (`8d353e7` `O(N)` `fold_jsonl_file` optimization, Windows retry hardening, and Matt SSOT cleanup passed with `0` Urgent defects).

#### Slice 2 (Polish)

- **`D-01 [MINOR/SILENT_FAIL_OPEN]`**
  - *Target:* [SKILL.md](../../../skills/orchestrator/SKILL.md#L52-L53)
  - *Counterparts:* [harnesses.md:L59](../../../skills/orchestrator/references/harnesses.md#L59), [harnesses.md:L90-L91](../../../skills/orchestrator/references/harnesses.md#L90-L91), and [SKILL.md:L54](../../../skills/orchestrator/SKILL.md#L54)
  - *Finding:* On a non-Route-1 turn when `bound_subagent_id` is non-null, [SKILL.md:L52](../../../skills/orchestrator/SKILL.md#L52) (`Depth Matching & Read-Only Investigation`) executes before [SKILL.md:L53](../../../skills/orchestrator/SKILL.md#L53) (`After read-only investigation completes ... run the pre-dispatch manage_subagents(Action="list") check`). As a result, `Trunk Session` can inspect workspace state concurrently with an active child writer or before Section 4 yield/`kill` (`tests/test_package_contracts.py` at [L554-L560](../../../tests/test_package_contracts.py#L554-L560) and [L612-L616](../../../tests/test_package_contracts.py#L612-L616) guard only `< Then run sync`).

- **`D-02 [MINOR/FAIL_SAFE]`**
  - *Target:* [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py#L395-L413) (specifically [L408-L413](../../../skills/orchestrator/scripts/sync_memory.py#L408-L413))
  - *Counterpart:* [SKILL.md:L29](../../../skills/orchestrator/SKILL.md#L29) (`excluding ... ordinary subagent [Message] payloads`)
  - *Finding & `[UNPROBED]` Disclosure:* A `Q2` live probe confirmed `classify_origin({0: USER_INPUT(USER_EXPLICIT), 1: SYSTEM_MESSAGE([Message] sender=research-subagent-1 content=You have just started. Your assignment (recorded on the board as #5): quoted literal)}) -> SUBAGENT`. [test_sync_memory.py](../../../tests/test_sync_memory.py#L824-L851) verifies `step 1` board-assignment (`SUBAGENT`) and `step 962` forked-swarm spoof (`TRUNK`), but omits a board-assignment prefix inside an ordinary subagent `[Message]` payload. This is strictly `FAIL_SAFE` (no state mutation or stray child dispatch; `sync_memory.py` exits with `SKIP_SUBAGENT_SESSION`). Live Antigravity `/swarm` board-assignment wire metadata (`sender` / fork step position vs ordinary subagent `[Message]`) is `[UNPROBED]`.

---

### 2.2 Verified Cuts

- **`CUT-01`**
  - *Target:* [test_package_contracts.py](../../../tests/test_package_contracts.py#L485-L486)
  - *Evidence:* `PackageContractTests` ([L437-L491](../../../tests/test_package_contracts.py#L437-L491)); `py -3 -B -m unittest discover -s tests -t . -v` (`36/36 OK`).
  - *Anchor:* [test_package_contracts.py:L563-L564](../../../tests/test_package_contracts.py#L563-L564) already runs duplicate `assertNotIn("--force-spawn", harnesses_text)` and `assertNotIn("RESUME_EXISTING", harnesses_text)` checks.

- **`CUT-02`**
  - *Target:* [harnesses.md](../../../skills/orchestrator/references/harnesses.md#L60) (`(because prior ... named artifact)`, `337` UTF-8 bytes)
  - *Evidence:* Loaded solely via [SKILL.md:L52-L53](../../../skills/orchestrator/SKILL.md#L52-L53) and [L61](../../../skills/orchestrator/SKILL.md#L61); `0` test assertions target this parenthetical ([L374-L380](../../../tests/test_package_contracts.py#L374-L380), [L475-L484](../../../tests/test_package_contracts.py#L475-L484), [L500-L534](../../../tests/test_package_contracts.py#L500-L534), [L567-L574](../../../tests/test_package_contracts.py#L567-L574)).
  - *Anchor:* Already covered by [SKILL.md:L54](../../../skills/orchestrator/SKILL.md#L54), [L68-L69](../../../skills/orchestrator/SKILL.md#L68-L69), and [harnesses.md:L93](../../../skills/orchestrator/references/harnesses.md#L93).

- **`CUT-03`**
  - *Target:* [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py#L516-L517) (`if cleaned.endswith("</SYSTEM_MESSAGE>"):` guard)
  - *Evidence:* Single caller at [sync_memory.py:L644](../../../skills/orchestrator/scripts/sync_memory.py#L644); covered by [test_sync_memory.py:L524-L529](../../../tests/test_sync_memory.py#L524-L529) and [L574-L575](../../../tests/test_sync_memory.py#L574-L575) (`36/36 OK`).
  - *Anchor:* [.github/workflows/test.yml:L13](../../../.github/workflows/test.yml#L13) requires Python `>=3.10`, where `str.removesuffix` at [L517](../../../skills/orchestrator/scripts/sync_memory.py#L517) is a safe no-op when absent.

- **`CUT-04`**
  - *Target:* [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py#L735-L736) (`exists` binding and `not exists or` check in `cmd_bind`)
  - *Evidence:* Single caller at [sync_memory.py:L824](../../../skills/orchestrator/scripts/sync_memory.py#L824); covered by [test_sync_memory.py:L230](../../../tests/test_sync_memory.py#L230) (`36/36 OK`).
  - *Anchor:* [sync_memory.py:L86-L92](../../../skills/orchestrator/scripts/sync_memory.py#L86-L92) and [L143-L145](../../../skills/orchestrator/scripts/sync_memory.py#L143-L145) (`not exists` already returns `default_state()` with `pending_sync=None`).

- **`CUT-05`**
  - *Target:* [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py#L827) (`raise CliError(1, f"unknown command: {args.command}")`)
  - *Evidence:* [sync_memory.py:L815-L826](../../../skills/orchestrator/scripts/sync_memory.py#L815-L826); covered by [test_sync_memory.py:L46-L59](../../../tests/test_sync_memory.py#L46-L59) (`36/36 OK`).
  - *Anchor:* [sync_memory.py:L61-L63](../../../skills/orchestrator/scripts/sync_memory.py#L61-L63) and [L791-L812](../../../skills/orchestrator/scripts/sync_memory.py#L791-L812) (`subparsers` `required=True` plus `CliArgumentParser.error` already exit `1` during `parse_args`).

*(Maintenance note: if `CUT-03`..`CUT-05` alter `sync_memory.py` line count, keep the line count noted in [README.md](../../../README.md) and [README.zh-CN.md](../../../README.zh-CN.md) synchronized.)*

---

### 2.3 `F3` Authority Gates, `Q1 = false`, and `[UNPROBED]` Boundaries

- **`Q1` (`frame_ceiling_in_x0`) = `false`:** `X_0` at commit `6530309` (`SKILL.md`, `execution-protocol.md`, `harnesses.md`, `sync_memory.py`, `plugin.json`, `docs/adr/0001..0007`, `tests/*`) is mutually realizable without internal framing contradiction (`36/36` unit/contract tests pass). Accepted host UX and runtime ceilings (`S1` micro-task overhead, no soft mid-flight `[plan review due]`, hidden child traces, no cross-dispatch daemons, no keepalive heartbeats) are explicitly bounded out-of-scope in [.out-of-scope/host-physical-ux-and-runtime-ceilings.md](../../../.out-of-scope/host-physical-ux-and-runtime-ceilings.md#L1-L20), [ADR-0006](../../../docs/adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md#L1-L13), and [ADR-0007](../../../docs/adr/0007-session-bound-command-ownership.md#L1-L15).
- **`F3` / `[UNPROBED]` Boundaries:** No blocking ADR/scope gate halts verification (`D-01` aligns with [ADR-0004](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md) and [harnesses.md:L59](../../../skills/orchestrator/references/harnesses.md#L59), [L90-L91](../../../skills/orchestrator/references/harnesses.md#L90-L91); `CUT-01`..`CUT-05` preserve all ADR and contract walls). Live Antigravity `/swarm` board-assignment `SYSTEM_MESSAGE` wire metadata (`sender` / fork step vs ordinary subagent `[Message]`) relevant to `D-02` remains `[UNPROBED]`.

---

### 2.4 Load-Bearing Walls & Rejected Register

#### Load-Bearing Walls

- **`WALL-01`:** [[SKILL.md:L52-L53](../../../skills/orchestrator/SKILL.md#L52-L53)] <- [[test_package_contracts.py:L554-L560](../../../tests/test_package_contracts.py#L554-L560); [L612-L616](../../../tests/test_package_contracts.py#L612-L616); [ADR-0007:L9](../../../docs/adr/0007-session-bound-command-ownership.md#L9)] (`list < sync` and `Depth Matching < sync` ordering + `Read-Discipline`).
- **`WALL-02`:** [[sync_memory.py:L395-L413](../../../skills/orchestrator/scripts/sync_memory.py#L395-L413)] <- [[test_sync_memory.py:L808-L852](../../../tests/test_sync_memory.py#L808-L852); [SKILL.md:L28-L29](../../../skills/orchestrator/SKILL.md#L28-L29); [ADR-0004:L9](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md#L9)] (forked-swarm and board-assignment detection vs spoofed payloads).
- **`WALL-03`:** [[harnesses.md:L59](../../../skills/orchestrator/references/harnesses.md#L59), [L73](../../../skills/orchestrator/references/harnesses.md#L73), [L78](../../../skills/orchestrator/references/harnesses.md#L78), [L84](../../../skills/orchestrator/references/harnesses.md#L84)] <- [[test_package_contracts.py:L374-L379](../../../tests/test_package_contracts.py#L374-L379), [L475-L484](../../../tests/test_package_contracts.py#L475-L484), [L500-L534](../../../tests/test_package_contracts.py#L500-L534), [L567-L574](../../../tests/test_package_contracts.py#L567-L574); [11-*.md:L76](11-v1-to-v205-archived-telemetry-and-negative-results.md#L76)] (`<600 B` `SPAWN_NEW` re-read offset, `waiting_for_dependents`, `kill`-before-`reset`, `retired_subagent_id` tokens).
- **`WALL-04`:** [[sync_memory.py:L143-L145](../../../skills/orchestrator/scripts/sync_memory.py#L143-L145), [L494-L526](../../../skills/orchestrator/scripts/sync_memory.py#L494-L526), [L730-L833 (v2.0.5)](../../../skills/orchestrator/scripts/sync_memory.py)] <- [[test_sync_memory.py:L46-L59](../../../tests/test_sync_memory.py#L46-L59), [L230](../../../tests/test_sync_memory.py#L230), [L524-L529](../../../tests/test_sync_memory.py#L524-L529), [L574-L575](../../../tests/test_sync_memory.py#L574-L575)] (parser exit-1 override, `cmd_bind` `pending_sync` guard, `extract_system_report` envelope stripping).

#### Rejected Register

- `(none -- 0 dismissed OP-2/OP-3 raw signals)`

---

## 3. Remediation Triage Pointer

Maintainer triage choices (`D-01` ordering fix, `D-02` root fix after empirical `/swarm` wire verification, and `CUT-01`..`CUT-05` zero-behavior-change cleanups) are tracked and resolved in [Ticket 25](../../orchestrator-v1/issues/25-v205-clean-full-repo-audit-remediation.md) (`Status: resolved` in `v2.0.6`).

---

## 4. Empirical Live `/swarm` Wire Verification (`147` Workers) and `v2.0.6` Resolution

Instead of guessing or keeping `[UNPROBED]` assumptions around `D-02`, all `147` local `/swarm` worker transcripts (`146` clean workers from `2026-11-21`..`2026-11-28`, `1` real `fork: "coordinator"` worker `f84130e1`, plus `9` coordinator transcripts) were inspected directly and verified with `sync_memory.py check-origin`, retiring the `[UNPROBED]` label:

1. **Clean `/swarm` workers (`146/146 = 100%`):** Every clean worker transcript starts at `step 0` with `type="SYSTEM_MESSAGE"`, `source="SYSTEM"`, and `[Message] ... content=[swarm] new board message #N`, followed by the board assignment at `step 1` (`"You have just started. Your assignment (recorded on the board as #N for @<worker>): ..."`). Because `min(folded)` at `step 0` is not `USER_INPUT` (`USER_EXPLICIT`), `classify_origin()` already classifies `146/146` clean `/swarm` workers as `SUBAGENT` at `step 0` without relying on the `step 1` `[Message]` board-assignment text.
2. **Forked `/swarm` worker (`f84130e1`, `fork: "coordinator"`):** Although a forked worker inherits the coordinator's `step 0` `USER_INPUT` (`USER_EXPLICIT`), the host injects three consecutive `SYSTEM_MESSAGE` records (`s=591..593`):
   - `s=591`: `[Message] ... content=[swarm] new board message #1`
   - `s=592`: `[Message] ... content=You have just started. Your assignment (recorded on the board as #1 for @probe-fork): ...`
   - `s=593` (**headerless, non-`[Message]`**): `"You are @probe-fork. Everything before this turn is @coordinator's memory, copied when you were started, and @coordinator is still working with its own copy ..."`
3. **Why `D-02` existed and root fix:** Ordinary native subagents (`research`, `code-review`, `Execution Subagent`) communicate exclusively inside `[Message] timestamp=... sender=... content=...` wrappers and cannot emit a headerless `<SYSTEM_MESSAGE>`. Removing the spoofable `[Message]` board-assignment heuristic from `classify_origin()` eliminates `D-02` completely while preserving `100%` detection of both clean `/swarm` workers (`step 0` `SYSTEM_MESSAGE`) and forked `/swarm` workers (headerless `s=593` framing).
4. **Live `check-origin` verification (`5/5` exact):** `f84130e1` (forked worker), `1e336cab` (clean worker), and `a174ee1b` (clean worker) -> `SUBAGENT`; `4980f614` and `8d058da7` (coordinators) -> `TRUNK` (`0` false hits across all `9` coordinators).

### Remediation Mapping (`v2.0.6`)

- **`D-01` (Fixed):** Added the pre-investigation `manage_subagents(Action="list")` active-child check ahead of `Depth Matching & Read-Only Investigation` in [SKILL.md](../../../skills/orchestrator/SKILL.md#L52-L54), aligned [harnesses.md:L59](../../../skills/orchestrator/references/harnesses.md#L59), and locked `list < Depth Matching < sync` ordering in [test_package_contracts.py](../../../tests/test_package_contracts.py).
- **`D-02` (Root-Fixed):** Removed the spoofable `[Message]` board-assignment heuristic from `classify_origin()` in [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py), aligned [SKILL.md:L28-L29](../../../skills/orchestrator/SKILL.md#L28-L29) and [ADR-0004:L9](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md#L9) with the real headerless `"You are @<worker>."` / `"Everything before this turn is @..."` framing, and updated [test_sync_memory.py](../../../tests/test_sync_memory.py) and [test_package_contracts.py](../../../tests/test_package_contracts.py) with real wire fixtures and ordinary `[Message]` board-quote spoof-resistance (`TRUNK` / `SPAWN_NEW`).
- **`CUT-01..05` (Cleaned):** Removed duplicate `--force-spawn` / `RESUME_EXISTING` assertions in [test_package_contracts.py](../../../tests/test_package_contracts.py) (`CUT-01`), trimmed `-337` B redundant `<plan>` parenthetical in [harnesses.md:L60](../../../skills/orchestrator/references/harnesses.md#L60) (`CUT-02`), and pruned the redundant `endswith("</SYSTEM_MESSAGE>")` guard, `exists` binding in `cmd_bind`, and unreachable `unknown command` `CliError` in [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) (`CUT-03..05`, `837 -> 828` lines).
