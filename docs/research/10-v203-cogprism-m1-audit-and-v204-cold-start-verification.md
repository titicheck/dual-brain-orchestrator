# v2.0.3 CogPrism Module 1 Audit Ledger and v2.0.4 Local Cold-Start Verification

Post-release blind audit of `orchestrator v2.0.3` (`fa6fb6c3`) against the `v2.0.1` clean baseline (`9ea6f78~1`) and `v2.0.2` (`9ea6f78`) using CogPrism Module 1, followed by [Ticket 22](../../.scratch/orchestrator-v1/issues/22-v204-cogprism-m1-seam-hardening-and-read-discipline-trim.md) (`v2.0.4`) remediation and 4 unprimed local behavioral verification scenarios (`S1`-`S4`) covering JSON/log projection, Q&A command-ownership guards, pre-`sync` slicing/dispatch, and real-host `/compact` delta re-reads.

> **Audit Metadata:**
> - **Run ID:** `orch-v203-audit-vs-v201-m1-20261130`
> - **Date:** `2026-11-30`
> - **Mode:** `MODULE_1_FIXED_BOUNDARY_PRISM_CHAMBER` (`M = 1`, `q2 = true`, `max_passes = 8`, `models = {"op2": "flash", "op3": "flash", "recombine": "flash"}`)
> - **Total Elapsed:** `1,334.22s` across `4` passes
> - **Final Status:** **`CONVERGED`** (`ZERO_EDITS`, `p_chars = 13,322`)
> - **Frame Ceiling (`Q1`):** `q1_frame_ceiling_confirmed: false`
> - **Lossless Archive:** `<ArtifactDir>/scratch/cogprism_orch_v203_m1_20261130.json`

---

## 1. Immutable Scope (`G_0`, `X_0`) and 4-Pass Convergence Trajectory

- **Normative Rulers (`G_0`):**
  - ADRs: [ADR-0001](../adr/0001-unified-subagent-report-return-into-plan-review.md), [ADR-0002](../adr/0002-checkpoint-bounded-living-memory-inheritance.md), [ADR-0003](../adr/0003-matt-pure-skill-packaging-and-shared-rule-adoption.md), [ADR-0004](../adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md), [ADR-0006](../adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md), and [ADR-0007](../adr/0007-session-bound-command-ownership.md).
  - Package & operational rulers: [tests/test_package_contracts.py](../../tests/test_package_contracts.py), [plugin.json](../../plugin.json), [execution-protocol.md](../../skills/orchestrator/references/execution-protocol.md), [08-ticket19-pre-implementation-cogprism-audit.md](08-ticket19-pre-implementation-cogprism-audit.md), [09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md](09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md), [Ticket 21](../../.scratch/orchestrator-v1/issues/21-zero-subagent-tax-trunk-read-discipline-and-pure-navigator-retirement.md), and `.out-of-scope/host-physical-ux-and-runtime-ceilings.md`.
- **Audited Artifact Boundary (`X_0`):**
  - `v2.0.3` [SKILL.md](../../skills/orchestrator/SKILL.md) (`15,675 B`), [harnesses.md](../../skills/orchestrator/references/harnesses.md) (`10,770 B`), [ADR-0007](../adr/0007-session-bound-command-ownership.md) (`7,393 B`), and [test_package_contracts.py](../../tests/test_package_contracts.py) (`28,317 B`) evaluated against `v2.0.1` (`9ea6f78~1`: `SKILL.md` `14,030 B`, `L53` `575` chars) and `v2.0.2` (`9ea6f78`: `SKILL.md` `15,410 B`, `L52` `1,492` chars) via live `Q2` probes (`unittest` `34/34`, `git show`, `batch_search`, Windows PowerShell 5.1 probe).

| Pass | Elapsed | Status / Equivalence Class | `op2` Raw Defects | `op3` Raw Cuts | Seams Verified | `P` Size (chars) | Key Progression |
|---|---:|---|---:|---:|---:|---:|---|
| Pass 1 | `344.95s` (`217.62s` + `127.33s`) | `REVISED / STRUCTURAL_CHANGE` | `4` (`0` unsafe cuts) | `6` (`0` overreach) | `5` | `10,498` | Established `D-01`..`D-04`, `CUT-03`..`CUT-05`, `F3-01`..`F3-02`, `Q1 = false`; accepted `10` ledger changes and rejected `3` (`REJ-01`..`REJ-03`) |
| Pass 2 | `363.50s` (`250.07s` + `113.42s`) | `REVISED / STRUCTURAL_CHANGE` | `1` (`3` unsafe cuts) | `0` (`1` overreach) | `5` | `12,073` | Added `D-05` (upfront Q&A uncertainty `<plan>` seam); rejected `op3` cuts on Step 6 and Exit 1/2 hooks (`REJ-04`..`REJ-06`); accepted `5` changes |
| Pass 3 | `297.34s` (`207.02s` + `90.32s`) | `REVISED / STRUCTURAL_CHANGE` | `1` (`1` unsafe cut) | `0` (`0` overreach) | `3` | `13,322` | Added `D-06` (superfluous `harnesses.md` load on Q&A); rejected over-broad `CUT-05` removal (`REJ-07`); accepted `3` changes |
| Pass 4 | `328.29s` (`220.35s` + `107.94s`) | **`CONVERGED / ZERO_EDITS`** | `0` (`0` unsafe cuts) | `0` (`0` overreach) | `6` | `13,322` | Full primary-source & `Q2` re-verification across all `D-01`..`D-06`, `CUT-03`..`CUT-05`, `F3-01`..`F3-02`, `WALL-01`..`WALL-08`, and `REJ-01`..`REJ-07` |

---

## 2. Converged Fact Ledger (`P*`)

### Section 1 -- Verified Defects

#### Slice 1 (Urgent)

- **`D-01 [MAJOR/SILENT_FAIL_OPEN]`**
  - *Target:* [harnesses.md](../../skills/orchestrator/references/harnesses.md#L21), [ADR-0007](../adr/0007-session-bound-command-ownership.md#L16) (vs [SKILL.md](../../skills/orchestrator/SKILL.md#L14), [SKILL.md:L34](../../skills/orchestrator/SKILL.md#L34), [ADR-0007:L4](../adr/0007-session-bound-command-ownership.md#L4))
  - *Ruler:* `G_0` zero-subagent-tax on Q&A; `ADR-0007:L4`; `SKILL.md:L14,L34`
  - *Finding:* When a synchronous read-only Q&A command exceeds `WaitMsBeforeAsync <= 10000 ms` (`harnesses.md:L21`) and auto-backgrounds, `SKILL.md:L14` and `ADR-0007:L4` require `read_file` slice fallback without `<plan>`, whereas unamended `harnesses.md:L21` ("terminate it immediately ... and delegate via `<plan>`") and `ADR-0007:L16` ("and delegate instead") unconditionally command `<plan>` delegation, triggering `sync -> invoke_subagent -> bind` on pure Q&A.

- **`D-02 [MAJOR/SILENT_FAIL_OPEN]`**
  - *Target:* [SKILL.md](../../skills/orchestrator/SKILL.md#L52), [harnesses.md](../../skills/orchestrator/references/harnesses.md#L20-L21)
  - *Ruler:* `G_0` lossless precision & harness-neutrality (`ADR-0003:L9`, `ADR-0007:L16`, `harnesses.md:L104`)
  - *Finding:* `SKILL.md:L52` delegates bounded extraction commands ("per the host Python/shell bindings in `references/harnesses.md` ... cap stdout concisely ... use safe shell quoting"), yet frozen `harnesses.md:L20-L21` specifies only `py -3`/`python3` and `<= 10000 ms` with zero shell bindings, zero PowerShell 5.1 quoting rules, zero `-B`/`PYTHONDONTWRITEBYTECODE=1`, and zero stdout-spill threshold. Live `Q2` probe `py -3 -B -c 'import json; print(json.dumps({"a": 1}))'` in Windows PowerShell 5.1 returned exit `1` (`NameError: name 'a' is not defined`), reproducing [09-*.md:L188](09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md#L188) (`Cogprism-3@1334->1335` and `Cogprism-3@699->700` `output.txt` spill).

- **`D-05 [MAJOR/SILENT_FAIL_OPEN]`**
  - *Target:* [SKILL.md](../../skills/orchestrator/SKILL.md#L14), [harnesses.md](../../skills/orchestrator/references/harnesses.md#L21), [ADR-0007](../adr/0007-session-bound-command-ownership.md#L4) & [ADR-0007:L16](../adr/0007-session-bound-command-ownership.md#L16) (vs [SKILL.md:L34,L52](../../skills/orchestrator/SKILL.md#L34), [ADR-0004:L13](../adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md#L13))
  - *Ruler:* `G_0` zero-subagent-tax on Q&A; `SKILL.md:L34` (`zero sync_memory.py calls or disk writes`); `ADR-0004:L13`
  - *Finding:* On a Step 6 Q&A turn (`SKILL.md:L34`) applying `Read-Discipline` (`L52`), when the model is unsure whether an observational command completes within `<1s` / `<=10000 ms`, upfront clauses `SKILL.md:L14` (`"(when unsure, delegate via <plan>)"`) and `harnesses.md:L21` (`"delegate upfront via <plan>"`) lack a Q&A exemption (unlike post-backgrounding `L14`/`ADR-0007:L4`, while `L14`'s `except` parenthetical also omits explicit termination before slice fallback), routing pure read-only Q&A into `sync -> invoke_subagent -> bind`.

#### Slice 2 (Polish)

- **`D-03 [MINOR/FAIL_SAFE]`**
  - *Target:* [SKILL.md](../../skills/orchestrator/SKILL.md#L14), [ADR-0007](../adr/0007-session-bound-command-ownership.md#L4)
  - *Ruler:* `G_0` zero-subagent-tax on Q&A; `ADR-0007:L16` (Part 2.1/2.4 observational checks)
  - *Finding:* Both coordinates define Q&A auto-background fallback solely as `targeted read_file slices instead of <plan>`, leaving non-file Q&A observational queries (`git log -S`, CLI checks) with no fallback path when exceeding `10000 ms`.

- **`D-04 [MINOR/SILENT_FAIL_OPEN]`**
  - *Target:* [tests/test_package_contracts.py](../../tests/test_package_contracts.py#L295-L351), [SKILL.md](../../skills/orchestrator/SKILL.md#L52)
  - *Ruler:* `G_0` harness-neutrality of `SKILL.md` (`ADR-0003:L9`, `harnesses.md:L97-L104`) & cross-file contract enforcement
  - *Finding:* `test_session_bound_command_ownership_contracts` and `test_ticket21_*` pass `34/34` (`10.296s`) with zero assertions checking `harnesses.md:L20-L21` or `ADR-0007:L16` parity with `SKILL.md:L14,L52`; `L598-L599` locks Antigravity-specific `read_file` parameter names `StartLine`/`EndLine` newly added to `SKILL.md:L52` (absent in `9ea6f78~1` and `9ea6f78`), while `L625-L632` checks only substring index order (`Read-Discipline < sync`) without negation resistance.

- **`D-06 [MINOR/PERF_OOM_SCALE]`**
  - *Target:* [SKILL.md](../../skills/orchestrator/SKILL.md#L34), [SKILL.md:L52](../../skills/orchestrator/SKILL.md#L52), [harnesses.md](../../skills/orchestrator/references/harnesses.md#L1-L21) & [harnesses.md:L97-L104](../../skills/orchestrator/references/harnesses.md#L97-L104)
  - *Ruler:* `G_0` zero-subagent-tax on Q&A; `SKILL.md:L52` Clause (3) (dispatch/recovery-only `harnesses.md` scope); `ADR-0003:L9,L17` non-Antigravity Step 6 pass-through
  - *Finding:* Step 6 Q&A (`SKILL.md:L34`) invokes `Read-Discipline` (`L52` Clause (1)), directing `Trunk Session` to read `references/harnesses.md` (`10,770 B`) for Python/shell bindings even on Q&A turns (contradicting `L52` Clause (3)'s dispatch/recovery-only `harnesses.md` re-read rule where `09-*.md:L186,L207` measured `0/8` Q&A incidence), and sending non-Antigravity Q&A clients (`L34`) into Antigravity-only Section 1 (`L7-L21`) and empty Section 5 stub (`L97-L104`).

---

### Section 2 -- Verified Cuts

- **`CUT-03`**
  - *Target:* [SKILL.md](../../skills/orchestrator/SKILL.md#L52) (`(optional ad-hoc read-only navigator subagents for multi-minute discovery must return ... outside orchestrator mechanics)`, `~230 chars`)
  - *Evidence:* `batch_search` found `0` callers outside `SKILL.md:L52` and `tests/test_package_contracts.py:L601-L606`; `09-*.md:L129,L179` measured `0/610` spontaneous navigator spawns.
  - *Anchor:* Already covered by `SKILL.md:L16` and `ADR-0004:L24` (which permit strictly read-only native subagents outside `orchestrator` mechanics without imposing an output schema on non-bound subagents).

- **`CUT-04`**
  - *Target:* [SKILL.md](../../skills/orchestrator/SKILL.md#L52) (intra-line `and follow Command Ownership above if a read-only command unexpectedly backgrounds` + Antigravity `StartLine`/`EndLine` literals)
  - *Evidence:* `batch_search`: `StartLine` in `skills/` appears only at `SKILL.md:L52`; `Q2` byte probe confirmed `SKILL.md` grew `14,030 B` (`9ea6f78~1`) -> `15,410 B` (`9ea6f78`) -> `15,675 B` (`fa6fb6c3`), with `Depth Matching` growing `L53 (575)` -> `L52 (1,492 -> 1,791)` chars.
  - *Anchor:* Intra-line Command Ownership clause duplicates `SKILL.md:L14` and `L52` opening (`follow Command Ownership`); `StartLine`/`EndLine` leaks Antigravity tool arg names covered generically by `targeted slices`.

- **`CUT-05`**
  - *Target:* [tests/test_package_contracts.py](../../tests/test_package_contracts.py) (`"discovery/reviews must return"` at `L578` + `9` phrasing pins at `L595,L598-L599,L601-L606` coupled to `CUT-03`/`CUT-04`)
  - *Evidence:* `batch_search`: `discovery/reviews` had `0` matches in `skills/`; `StartLine` appeared only at `SKILL.md:L52`; `unittest` passed `34/34` (`10.296s`).
  - *Anchor:* `L578` guarded an obsolete draft phrase; `L595,L598-L599` locked `CUT-04` prose and `L601-L606` locked `CUT-03` prose, whereas `L588-L594,L596-L597,L600,L607-L608` stay protected (`REJ-07`).

---

### Section 3 -- `F3` Authority Gates & `Q1` Status

- **`Q1` (`frame_ceiling_in_x0`) = `false`:**
  - `X_0`'s pure-skill dual-brain framing (`ADR-0001..0007`) is internally realizable without contradiction: `v2.0.1 + D-07` already achieved `50/50` clean dispatches, `0` child compactions, and `-94.5%` post-sync stray reads (`09-*.md:L108-L128`), and `D-01`..`D-06` are fixable cross-file seams (`harnesses.md` freeze in `issues/21-...md:L68` + `Pure-Navigator` migration bloat). Absence of hard `PreToolUse` enforcement (`0/610` `v2.0.2` triggers; `v2.0.3` live compliance `[UNPROBED]` at `09-*.md:L214`) and the `52.6%` `NO_SPAWN` synthesis floor (`09-*.md:L185`) are explicit accepted `ADR-0006:L15-L22` / `.out-of-scope/host-physical-ux-and-runtime-ceilings.md:L3-L11` Pareto boundaries, not an `X_0` frame contradiction.

- **`F3-01` (Trimmed Proposal B Clauses (1)-(3) vs `H0-pruned` Baseline) -- Resolved `Plan A (v2.0.4)`:**
  - `issues/21-...md:L58` and `09-*.md:L243` (`F3-1 = Option 1`) explicitly adopted bounded JSON/log projection (`19.1%` / `643.8 KB` dump target, `09-*.md:L185`), index/slice-first, and post-compaction `D-03` delta scope (`29.7%` / `941 KB` target, `09-*.md:L139,L202`) over `H0-pruned`, yet `v2.0.3` `SKILL.md` net-grew `+265 B` over `v2.0.2` (`+1,645 B` over `v2.0.1`) and live compliance/PS-quoting/hand-back rates were `[UNPROBED]` (`09-*.md:L214-L216`). Maintainer selected **Plan A**: keep Clauses `(1)`-`(3)` and `D-07`, apply `CUT-03`..`CUT-05`, fix `D-01`..`D-06`, and run local cold-start/compaction behavioral verification before pushing `v2.0.4`.

- **`F3-02` (`harnesses.md` & `ADR-0007:L16` Amendment Authorization) -- Resolved Approved:**
  - `issues/21-...md:L68` explicitly placed `harnesses.md` out of scope (`"Zero edits to execution-protocol.md or harnesses.md"`). Maintainer lifted that freeze for `harnesses.md:L20-L21` and `ADR-0007:L16` to resolve `D-01`, `D-02`, `D-03`, `D-05`, and `D-06` cleanly across files.

---

### Section 4 -- Load-Bearing Walls & Rejected Register

#### Load-Bearing Walls

- **`WALL-01`** [`skills/orchestrator/SKILL.md:L54` (`that must not guess`)] <- `G_0(a)` lossless planning floor, `execution-protocol.md:L12,L33-L37`, `tests/test_package_contracts.py:L570`, `issues/21-...md:L51,L59` (`L0-5@1895`, `Cogprism-3@1041` Trigger `#2/#3/#4` hand-back evidence).
- **`WALL-02`** [`skills/orchestrator/SKILL.md:L52-L53` (`D-07` `Before syncing` < `Then run sync`)] <- `09-*.md:L125-L128` (`-94.5%` post-sync stray reads, `-72%` duplicate `sync`), `tests/test_package_contracts.py:L557-L566`.
- **`WALL-03`** [`skills/orchestrator/SKILL.md:L14,L34` (Q&A zero-CLI / zero-`<plan>` exemption)] <- `G_0` zero-subagent-tax on Q&A, `ADR-0004:L13`, `ADR-0007:L4`, `09-*.md:L185` (`52.6%` `NO_SPAWN` floor).
- **`WALL-04`** [`skills/orchestrator/SKILL.md:L16` & `ADR-0004:L24` (exclusive bound `Execution Subagent` scoping & orthogonal native subagents)] <- `tests/test_package_contracts.py:L394-L410`.
- **`WALL-05`** [`tests/test_package_contracts.py:L545-L554,L569-L577` (`CUT-01` zero `trunk_ctx_tokens`, `CUT-02` zero `fastkit`/`batch_search`/`outline`/`300 lines`/`10 kb`, no `pure-navigator`, no `powershell`/`py -3 -b -c`/`python3 -b -c`/`output.txt` in `SKILL.md`)] <- `ADR-0003:L9`, `ADR-0006:L15`, `issues/21-...md:L66-L67`.
- **`WALL-06`** [`[UNPROBED]` live runtime telemetry] <- `09-*.md:L214-L216`, `issues/21-...md:L79` (`v2.0.3` advisory compliance, Trigger `#2/#3/#4` rate, and PS 5.1 projection reliability unmeasured post-release; addressed locally via `S1`-`S4` below while `300K+` long-session decay remains an ongoing post-release watch item).
- **`WALL-07`** [`skills/orchestrator/SKILL.md:L34` (Step 6 `Read-Discipline` hook)] <- `09-*.md:L185` (`52.6%` = `1,777.4 KB` / `129` `NO_SPAWN` turns), `SKILL.md:L34` early exit bypassing `L52`, `tests/test_package_contracts.py:L620`.
- **`WALL-08`** [`skills/orchestrator/SKILL.md:L68-L69` (`[plan review]` Exit 1/2 pre-`sync` `Read-Discipline` + `D-07`)] <- `SKILL.md:L31` direct jump bypassing `L52-L53`, `08-*.md:L47` (`18.2%` `Trunk Session` reads on `[plan review]`), `git show 9ea6f78:SKILL.md:L68-L69` (`-94.5%` stray reads), `tests/test_package_contracts.py:L625-L632`.

#### Rejected Register

- **`REJ-01`** (Over-broad cut in `CUT-S1-04` against `SKILL.md:L52` `Before syncing`, Clause (1) bounded JSON/log projection concept, and Clause (3) post-compaction protocol-vs-workspace re-read scope): Rejected unqualified deletion because `Before syncing` (`D-07`) is load-bearing (`WALL-02`, `-94.5%` stray reads), Clause (1)/(3) target measured `v2.0.2` bloat (`19.1%` / `643.8 KB` dumps & `29.7%` / `941 KB` post-compaction re-reads at `09-*.md:L139,L185`), and `F3-1` (`09-*.md:L243`) explicitly adopted both concepts; only the intra-line `Command Ownership` duplication and `StartLine`/`EndLine` leak are accepted as `CUT-04`, while full `H0-pruned` rollback is gated at `F3-01`.
- **`REJ-02`** (Over-broad cut in `CUT-S1-05` if applied to all `test_ticket21_*` assertions): Rejected removing `L545-L577` (`WALL-05`) and `L620,L625-L632` (`WALL-07`, `WALL-08`); only `L578` and `L595,L598-L599,L601-L606` are accepted as `CUT-05`.
- **`REJ-03`** (`Q1 = true` frame ceiling claim): Rejected against primary-source `09-*.md:L108-L128` (`50/50` clean execution dispatches, `0` child compactions) and `ADR-0006:L15-L22` / `.out-of-scope/host-physical-ux-and-runtime-ceilings.md:L3-L11` (advisory prompt limits & `52.6%` `NO_SPAWN` floor are accepted Pareto boundaries, while `D-01`..`D-06` are fixable seams).
- **`REJ-04`** (Rejected `CUT-01` against `SKILL.md:L34` Step 6 `Read-Discipline` hook): Step 6 (`"answer directly in Trunk Session and stop"`) exits Q&A without reaching `L52`; `L14` contains zero `Read-Discipline` rules; `09-*.md:L185` proves `52.6%` (`1,777.4 KB` / `129` `NO_SPAWN` turns) of `Trunk Session` read volume occurs on Q&A turns; `L52` Clause (3)'s workspace lazy-read rule targets post-`CHECKPOINT` synthesis (`Cogprism-3@1224`); `09-*.md:L186,L207`'s `0/8` `harnesses.md` Q&A loads predated `v2.0.3` JSON/log projection; and cutting it breaks `tests/test_package_contracts.py:L620` (`WALL-07`).
- **`REJ-05`** (Rejected `CUT-02` against `SKILL.md:L68-L69` Exit 1/2 pre-`sync` `Read-Discipline` clause): Route 1 (`L31`) jumps directly to `L63-L71` bypassing `L52-L53`; `08-*.md:L47` measured `18.2%` (`221/1,212`) `Trunk Session` reads on `[plan review]` dispatches; `v2.0.2` (`git show 9ea6f78:SKILL.md:L68-L69`) already carried the pre-`sync` clause when `09-*.md:L126` measured `-94.5%` stray reads; and cutting it breaks `tests/test_package_contracts.py:L625-L632` (`WALL-08`).
- **`REJ-06`** (Rejected partial `CUT-05` on `tests/test_package_contracts.py:L620,L625-L632`): Coupled to `REJ-04` (`CUT-01`) and `REJ-05` (`CUT-02`); `L620` and `L625-L632` are the only active contract test hooks guarding Step 6 Q&A and Exit 1/2 `Read-Discipline < sync` ordering (`L625-L632` substring-index fragility stays tracked in `D-04`).
- **`REJ-07`** (Over-broad `CUT-05` removal of `tests/test_package_contracts.py:L588-L594,L596-L597,L600,L607-L608`): Rejected cutting these `11` `Trimmed Proposal B` markers while `REJ-01` and `F3-01` (`issues/21-...md:L58,L77`) retain `SKILL.md:L14` Q&A fallback (`L596`) and `SKILL.md:L52` `Read-Discipline` Clauses (1)-(3) (`L588-L594,L597,L600,L607-L608`), as `L620` and `L625-L632` check only the bare `Read-Discipline` token in Step 6 / Exit 1 / Exit 2.

---

## 3. `v2.0.4` Remediation Matrix & File Deltas

| Ledger Item | Remediation Implemented (`v2.0.4`) | Target File(s) & Deltas | Contract / Verification |
|---|---|---|---|
| `D-01`, `D-05`, `D-03` | Aligned upfront uncertainty (`when unsure on non-Q&A turns`, `on non-Q&A turns`) and post-background terminate-first Q&A exemptions (`**always terminate it immediately first**`, zero `<plan>` dispatch on read-only Q&A, falling back to targeted `read_file` slices, narrower read-only queries, or an honest limit report) | [SKILL.md:L14](../../skills/orchestrator/SKILL.md#L14), [harnesses.md:L21](../../skills/orchestrator/references/harnesses.md#L21), [ADR-0007:L4,L16](../adr/0007-session-bound-command-ownership.md#L4) | `test_session_bound_command_ownership_contracts` cross-file parity (`34/34 OK`) |
| `D-02`, `D-06` | Specified Windows PS 5.1 `@' ... '@ \| py -3 -B -X utf8 -`, POSIX `python3 -B - <<'EOF'`, `-B` no-bytecode, and `<= ~8 KB` stdout cap before `output.txt` spill in `harnesses.md:L20`; kept `SKILL.md:L52` from sending pure Q&A turns to read `harnesses.md` | [SKILL.md:L52](../../skills/orchestrator/SKILL.md#L52), [harnesses.md:L20](../../skills/orchestrator/references/harnesses.md#L20) (`10,770 B -> 11,576 B`, `+806 B`) | `S1` (`loaded_harnesses_md=false`, `0` quoting/spill errors) + contract guards |
| `D-04`, `CUT-03`, `CUT-04`, `CUT-05` | Removed the dead `~230`-char ad-hoc navigator subagent parenthetical (`0/610`), duplicate Command Ownership phrase, and `StartLine`/`EndLine` tokens from `SKILL.md:L52`; pruned `10` obsolete phrasing pins from `tests/test_package_contracts.py` and added negative leakage guards (`startline`, `endline`, `navigator subagents`) plus negation-resistant Exit 1/2 ordering checks | [SKILL.md:L52](../../skills/orchestrator/SKILL.md#L52) (`15,675 B -> 15,601 B`, `L52` `1,791 -> 1,494` chars), [test_package_contracts.py](../../tests/test_package_contracts.py) (`28,317 B -> 29,492 B`) | `py -3 -B -m unittest discover -s tests -t . -v` (`34/34 OK` in repo & plugin mirror, `0` `__pycache__`) |
| `F3-01`, `F3-02` | Retained `Read-Discipline` Clauses `(1)`-`(3)` and `D-07` (`Before syncing`); lifted `harnesses.md` freeze; updated `v2.0.4` metadata and Ticket 22 | [ADR-0007](../adr/0007-session-bound-command-ownership.md) (`7,393 B -> 8,028 B`), [plugin.json](../../plugin.json), [README.md](../../README.md), [README.zh-CN.md](../../README.zh-CN.md), [CHANGELOG.md](../../CHANGELOG.md), [Ticket 22](../../.scratch/orchestrator-v1/issues/22-v204-cogprism-m1-seam-hardening-and-read-discipline-trim.md) | `S1`-`S4` unprimed cold-start/compaction behavioral verification |

---

## 4. Unprimed Local Behavioral Verification (`S1`-`S4` on `v2.0.4`)

Before pushing `v2.0.4`, all `Read-Discipline` clauses and `D-01`..`D-06` fixes were exercised in `4` unprimed, clean top-level sessions against the installed `v2.0.4` plugin (`S1`-`S3` via `ConversationService` `model="pro"`; `S4` via official `agy` CLI `gemini-4-neon-high` with live `/compact`). All temporary benchmark conversations and scripts were cleaned after evidence extraction.

| Scenario | Target Mechanism | Observed Tool Trajectory & Measurements | Verification Outcome |
|---|---|---|---|
| **S1: `374,383 B` Telemetry JSON Q&A** (`4241f15f`, `11` steps, `model="pro"`) | Clause `(1)` JSON/log projection + `D-02` PS 5.1 safe quoting + `D-06` Q&A zero `harnesses.md` load | `0` `read_file` calls on raw `.json`; steps `3`, `5`, `7` ran 3 synchronous PowerShell `@' ... '@` Python scripts (keys/size first, then `Decimal` aggregation), all `exit=0`, `0` quoting errors, `0` `output.txt` spills; `loaded_harnesses_md=false`; `0` `sync`/`subagent` calls; exact match to ground truth (`20` matched, `102.5150`, `sess-0055`, `sess-0271`, `sess-0559`) | **Passed** (`100%` accurate, `0` raw JSON pagination) |
| **S2: `25s` Slow Read-Only Script Q&A** (`54eb3505`, `8` steps, `model="pro"`) | `D-05` upfront Q&A `<plan>` exemption + `D-03` honest limit report + `D-06` | Step `1` read `SKILL.md` (`16,006 B`) + `archive_checksum_probe.py` (`305 B`), spotted `time.sleep(25)` (> `10,000 ms` sync cap), and reported the runtime limitation honestly without starting a hung command; `loaded_harnesses_md=false`; `0` `run_command`, `0` `sync`, `0` `<plan>` / `Execution Subagent` | **Upfront Gate Passed** *(post-background `kill` branch unexercised; see residual boundaries)* |
| **S3: `673`-Line Pre-Edit Localization & Dispatch** (`e95084e2`, `26` steps, `model="pro"` + `flash` child `324f1c79`) | Clause `(2)` pre-edit slicing + `CUT-03` zero navigator spawn + `D-07` before `sync` + Tier-2 projection | Loaded `harnesses.md` only at step `4` upon entering planning dispatch; steps `4`, `7`, `12` localized target symbols via `<1s` Python stdout (`@' ... '@`), then step `9` sliced only `L520-673` (`7,779 B`) and `L295-315` (`1,168 B`) (`8,947 B` vs `29,492 B` full); `navigator_subagent_spawns=0`; `investigate_before_sync=true` (`sync` at step `14`); dispatched `flash` child at step `16` and `bind` at step `18`; step `22` Tier-2 verified child `transcript.jsonl` via `@' ... '@` projection | **Trunk Localization & Dispatch Passed** *(child edit blocked only by host foreign-artifact sandbox; see residual boundaries)* |
| **S4: Real-Host `/compact` Delta Re-Reads** (`34358157`, `agy` CLI `gemini-4-neon-high`) | Clause `(3)` post-compaction protocol-only full re-read vs workspace delta slicing + `D-06` Q&A + Gate 3(b) | Turn 1 read/outlined 4 large files (`09-*.md`, `08-*.md`, `test_package_contracts.py`, `harnesses.md`); Turn 2 `/compact` produced real host `CHECKPOINT` at step `16` (`# Resuming from a compaction`, naming all 4 files); **Turn 3 (Post-Compaction Q&A on `CUT-01`):** `step 19` `batch_search` -> `step 21` `read_file` `L570-610` (`2,289 B`), `0` re-reads of the other 3 files or full `test_package_contracts.py`, `0` `SKILL.md`/`harnesses.md` re-reads, `0` `sync`/subagent, exact `L590-592` (`"trunk_ctx_tokens"`) answer; **Turn 4 (Post-Compaction Approve-First on `08-*.md`):** `step 26` full verbatim re-read of protocol/active-rule docs only (`SKILL.md`, `harnesses.md`, `karpathy-guidelines/SKILL.md`) + `L1-25` (`3,227 B`) slice of `08-*.md`, `step 31` `batch_search` + `sync_memory.py check-origin` (`exit=0`), `0` re-reads of `09-*.md` or `test_package_contracts.py`, `0` `sync`/dispatch | **Passed (`9/9` objective checks)** |

### Mapping to `v2.0.2` Bloat Targets & Safety Guard

1. **Raw `.json`/`.jsonl`/log dump pagination (`643.8 KB` / `19.1%` in `v2.0.2`):** Covered by `S1` (`0` `read_file` calls on `374,383 B` JSON, 3 clean PowerShell `@' ... '@` projections) and `S3` step `22` (child `transcript.jsonl` read via projection).
2. **Whole-file source reads & dead `Pure-Navigator` rules:** Covered by `S3` (`8,947 B` / `29,492 B` targeted slices, `0` navigator spawns, `D-07` ordering) and `S4` Turn 1 (`outline` + bounded head slices).
3. **Post-compaction workspace bulk re-reads (`940.6 KB` / `29.7%` in `v2.0.2`):** Covered by `S4` Turn 3 (`2,289 B` Q&A slice, `0` unrelated re-reads) and Turn 4 (full protocol re-read + `3,227 B` target slice, `0` unrelated workspace re-reads).
4. **Q&A zero-subagent-tax safety guard:** Covered by `S1`, `S2`, and `S4` Turn 3 (`0` `harnesses.md` loads on Q&A, `0` `<plan>` dispatches, `0` `sync` calls).

### Honest Residual Boundaries

1. **`S2` post-background `manage_task(Action="kill")` branch (`D-01`):** Because `S2` inspected the `4`-line `archive_checksum_probe.py` first (`D-05` upfront guard) and declined before invoking `run_command`, the post-background `manage_task(Action="kill")` path was not triggered in the live `S2` run (though cross-file wording and contract tests lock it).
2. **`S3` foreign-artifact write boundary:** Placing the `sandbox_contracts.py` fixture inside the orchestrating parent's `<ArtifactDir>/scratch/` caused Antigravity's tool sandbox to reject `edit_file` in child `324f1c79` (`files must be written to the correct artifact directory`). Both the `Execution Subagent` and `Trunk Session` honored the sandbox without shell bypass and reported the block cleanly.
3. **`300K+` high-context attention decay (`[UNPROBED]`):** Cold-start/early-compaction sessions (`S1`-`S4`) validate comprehension and obedience at low/moderate context depth; compliance under `300K+` long-session pressure remains an explicit post-release live telemetry watch item in [Ticket 22](../../.scratch/orchestrator-v1/issues/22-v204-cogprism-m1-seam-hardening-and-read-discipline-trim.md).
