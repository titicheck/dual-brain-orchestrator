# 21: Zero-Subagent-Tax Trunk Read Discipline and Pure-Navigator Retirement

**What to build:** Implemented **Trimmed Proposal B** (`Screen` `RECOMMEND_B` from CogPrism Module 2 run `orch-v202-trunk-read-offload-m2-20261130`) in `v2.0.3`: retired the `0/610`-triggered [Ticket 19](19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md) `Pure-Navigator` `research`-routing clauses in [SKILL.md](../../../skills/orchestrator/SKILL.md) and replaced them with zero-subagent-tax, `100%` lossless read discipline targeting verified non-subagent `Trunk` read bloat (`.json`/`.jsonl`/oversized tool logs, unindexed multi-chunk walks, and post-compaction re-read snowballs) while preserving `D-07` (`investigate-before-sync`), `SKILL.md:L54` (`"that must not guess"`), `CUT-01`, and `CUT-02`.

**Blocked by:** None

**Category:** enhancement / efficiency

**Status:** resolved

**References:** [09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md](../../../docs/research/09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md) | [08-ticket19-pre-implementation-cogprism-audit.md](../../../docs/research/08-ticket19-pre-implementation-cogprism-audit.md) | [ADR-0001](../../../docs/adr/0001-unified-subagent-report-return-into-plan-review.md) | [ADR-0002](../../../docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md) | [ADR-0004](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md) | [ADR-0006](../../../docs/adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md) | [ADR-0007](../../../docs/adr/0007-session-bound-command-ownership.md) | [Ticket 19](19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md) | [Ticket 20](20-right-brain-mega-dispatch-tail-and-trunk-30m-ttl-breach.md) | [SKILL.md](../../../skills/orchestrator/SKILL.md) | [test_package_contracts.py](../../../tests/test_package_contracts.py)

---

## Problem & Post-`v2.0.2` Empirical Evidence

Full-corpus production telemetry (`1,180` valid DBs, `37,725` deduplicated steps, `512K flat1m` pricing) and `CogPrism Module 2` (`run_id: orch-v202-trunk-read-offload-m2-20261130`, `880.75s`, all-`flash`, `q2=true`, `verdict: RECOMMEND_B`) archived in [09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md](../../../docs/research/09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md) establish:

1. **`Execution Subagent` & `D-07` Are Solved; `Pure-Navigator` Triggered `0 / 610`:** Across `50` `v2.0.2` stateless `Execution Subagent` dispatches (`732` steps), `boot_read_ok = 50/50`, `report_ok = 50/50`, `compactions = 0`, `avgCtx = 118.8K` (`0.0% >300K`), and `D-07` (`investigate-before-sync`) cut post-`sync` stray reads by `-94.5%` (`0.79 -> 0.04/sync`) and duplicate `sync` calls by `-72%` (`7.9% -> 2.2%`). Meanwhile, `Ticket 19` `Pure-Navigator` had **`0 / 610` spontaneous triggers** (`L0-5`'s `4` `research` spawns were `code-review`; `0` in `Cogprism-3`, `EngKit-1`, `Orch-3`, `Fastkit-2`), leaving `Trunk` at `251.7K` avgCtx (`36.1% >300K`, `8` compactions = `~15.1 min` freeze).
2. **`Q2` Live Probe Explains Why `Pure-Navigator` Failed & Falsifies `Proposal A`:**
   - **`52.6%` `NO_SPAWN` Floor:** `1,777.4 KB` (`152` calls across `129` `no_exec_spawn` turns, including `7/11` monster turns `>=90 KB`) occurred on pure Q&A / synthesis turns (e.g., `Cogprism-3@1224` `190.1 KB`; `EngKit-1@0` `145.9 KB`) where `G_0(a)` requires verbatim text in `Trunk`.
   - **`Proposal A` Latency Breach (`G_0(b)`):** `Q2` counted `29` `>=3`-file turns (`26` `>=20 KB` = `2,280.4 KB`). Routing them to `46-74s` `research` spawns adds `~15-35 min` synchronous blocking wait--exceeding the `~15.1 min` freeze of all `8` `v2.0.2` compactions--while `flash`-assigned `[INDIRECT]` tags violate `G_0(a)` via silent omission ("unknown unknowns") or bloat return payloads.
3. **Real Non-Subagent Bloat Drivers Exposed by `Q2` (`319` `read_file` calls = `3,297.4 KB` raw GENERIC across `5` `v2.0.2` sessions):**
   - **Structured Machine Dumps (`19.1%` / `643.8 KB`):** `36` raw `read_file` calls on `.json` (`28` calls, `421.7 KB`), `.jsonl` (`3` calls, `85.8 KB`), and `steps/*/output.txt` (`5` calls, `136.2 KB`).
   - **Under-Indexed Multi-Chunk Walks:** `FastKit` `outline` was invoked only **`3` times** across `612` `PLANNER_RESPONSE` steps (`Cogprism-3 = 3`, all other `4` sessions `= 0`), while `11` monster turns (`90-217 KB`) accounted for `48%` of `Trunk` read volume (`8/11` already ran `batch_search` first).
   - **Post-Compaction Re-Read Snowball (`29.7%`):** `5-6` of the `11` monster turns occurred immediately after compaction `CHECKPOINT` boundaries (`Cogprism-3@1224` `190.1 KB`, `Cogprism-3@1373` `115.4 KB`, `Orch-3@409` `117.3 KB`, `L0-5@1872` `104.9 KB`, `L0-5@2101` `90.5 KB`).
4. **Falsified Premises in Un-Trimmed `Proposal B`:** `Q2` disproved `B Pillar 3`'s `316.4 KB` `Protocol_Rules` attribution (`20/28` `SKILL.md` reads = `196.7 KB` were other plugins' skills; `orchestrator/SKILL.md` was `8/28` = `127.3 KB`; `8/8` `harnesses.md` reads already occurred strictly on dispatch turns) and exposed `B Pillar 1`'s Trigger `#2/#3/#4` hand-back hazard (`L0-5@1895`, `Cogprism-3@1041`).

---

## Approved Trimmed `Proposal B` Scope ([DECIDED] Option 1: `F3-1=Option 1`, `F3-2=Preserve SKILL.md:L54`, `F3-3=Approve Contract Test Migration`)

Four surviving pillars vetted by `OP-2` + `OP-3` + `Screen` (`0s` subagent latency tax, `100%` verbatim precision, zero `sync_memory.py` / `execution-protocol.md` / `harnesses.md` / `plugin.json` edits):

1. **Retire Dead `0/610` `Pure-Navigator` Clauses While Preserving `D-07` & `ADR-0004` Optional Subagents:**
   - Remove the mandatory/preferential `Pure-Navigator` `research`-routing clauses from [SKILL.md](../../../skills/orchestrator/SKILL.md#L34) (`L34`, `L52`, `L68-L69`, saving `~1.2-1.4 KB`).
   - Retain `D-07` (`investigate-before-sync`, `-94.5%` post-sync stray reads) and `ADR-0004` permission for optional ad-hoc read-only `research` / review subagents on genuine multi-minute open-ended discovery or independent `code-review` (with `Proposal A` cherry-pick: if spawned ad-hoc as a navigator, request exact `path:Lstart-Lend` coordinates + objective symbol/heading anchors, zero prose summaries or silent pre-filtering).
2. **`ADR-0007` Synchronous Deterministic Projection for Machine Artifacts & Logs (`<0.5s`, targeting `643.8 KB` / `19.1%`) + All `4` `Screen` Safety Patches:**
   - Prefer synchronous read-only extraction (`py -3 -B -c` / `python3 -B -c`) over raw `read_file` pagination on machine-generated `.json` dumps, `.jsonl` transcripts, and `steps/*/output.txt` logs, subject to all `4` `must_fix_seams_if_adopted` guards:
     - **Schema/key-first guard (`G_0(a)`):** Inspect top-level keys/counts or dump complete relevant entries/slices verbatim, falling back to `read_file(StartLine, EndLine)` whenever structure is unfamiliar.
     - **Concise stdout cap:** Keep extracted stdout compact so ad-hoc projections never overflow into `46 KB` `output.txt` files (observed `Cogprism-3@699->700`).
     - **Windows PS 5.1 quoting hygiene:** Avoid fragile single-quoted inline double-quoting inside `'...'` (observed `Cogprism-3@1334->1335`).
     - **Bounded `<1s` files & `NO_SPAWN` auto-background safety:** Restrict synchronous projections to fast (`<1s`) bounded files; if a read-only Q&A projection unexpectedly auto-backgrounds, terminate via `manage_task(Action="kill")` and fall back to `read_file` slices (not `<plan>`).
3. **Harness-Agnostic Index/Outline-First + Targeted Slice Discipline (`CUT-02` Compliant):**
   - Without naming `fastkit`, `batch_search`, `outline`, `300 lines`, or `10 kb` (`test_package_contracts.py:L545`), instruct `Trunk` to map large known source/doc files via host-available structural/symbol indexing or search before `read_file(StartLine, EndLine)` slices--and pair index-first mapping with synchronous extraction--avoiding sequential multi-chunk file walks while keeping full-read fallback intact (`G_0(a)`).
4. **Post-Compaction `D-03` Scope Clarification & Delta Re-Read Discipline (`Proposal A` Cherry-Pick):**
   - Explicitly restrict post-`<CONTEXT_SUMMARY>` / `# Resuming from a compaction` full verbatim re-reads to protocol/reference files (`SKILL.md` / `harnesses.md`) when dispatching or recovering.
   - Treat workspace code, specs, and logs referenced only in the compaction summary as unlocalized: re-orient lazily on demand via index/slice or Pillar 2 projection rather than speculative bulk re-reads.

- **Explicitly Dropped from Un-Trimmed `Proposal B` (`must_fix_seams_if_adopted` #1 & #2):**
  - **Dropped `B Pillar 1`:** Do **not** weaken `SKILL.md:L54` (`"that must not guess"`) or blanket-ban reading unmodified helper internals (`L0-5@1895`, `Cogprism-3@1041`).
  - **Dropped `B Pillar 3` `8-9 KB` halving:** Do **not** attempt to halve `SKILL.md` (`15,410 B -> 8-9 KB`), which risks breaking contract-locked ADR invariants in `test_package_contracts.py:L130-L539`.

---

## Resolved `F3` Decisions (2026-11-30)

1. **`F3-1 = Option 1 (Trimmed Proposal B)` -- Adopted:** Under [ADR-0006](../../../docs/adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md#L15) (advisory prose without lifecycle hooks) and the `52.6%` (`1,777.4 KB`) `NO_SPAWN` verbatim synthesis floor documented in [09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md](../../../docs/research/09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md), adopt `Trimmed Proposal B`: retire `Pure-Navigator` mandatory routing, keep `D-07`, and add hardened `ADR-0007` JSON/log synchronous projection, `CUT-02` index/slice-first discipline, and post-compaction `D-03` delta discipline (rejected Option 2 `H0-pruned` and Option 3 `Pure H0`).
2. **`F3-2 = Preserve SKILL.md:L54 ("that must not guess")` -- Adopted:** Reject `B Pillar 1` blanket delegation; keep targeted verbatim slice reads of modified targets and contract-bearing unmodified helpers (`L0-5@1895`, `Cogprism-3@1041`).
3. **`F3-3 = Approve Contract Test Migration` -- Adopted:** Update [test_package_contracts.py](../../../tests/test_package_contracts.py#L540-L594) (`test_ticket19_pure_navigator_and_investigate_before_sync_contracts`) to retire `Pure-Navigator` markers, enforce `Trimmed Proposal B` invariants, and preserve `CUT-01`, `CUT-02`, and `D-07`.

---

## Explicitly Out of Scope

- **`CUT-01` (`sync_memory.py`):** Zero edits to [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) or [test_sync_memory.py](../../../tests/test_sync_memory.py) (`"trunk_ctx_tokens"` stays absent).
- **`CUT-02` (Standalone Packaging):** Zero FastKit tool names (`fastkit`, `batch_search`, `outline`) or rigid numeric caps (`300 lines`, `10 kb`) in [SKILL.md](../../../skills/orchestrator/SKILL.md) or [plugin.json](../../../plugin.json).
- **Zero Protocol / Adapter Churn:** Zero edits to [execution-protocol.md](../../../skills/orchestrator/references/execution-protocol.md) or [harnesses.md](../../../skills/orchestrator/references/harnesses.md) (including `B-CUT-3` `harnesses.md` Q&A restriction, `0/8` incidence).
- **Zero Reopening of [Ticket 20](20-right-brain-mega-dispatch-tail-and-trunk-30m-ttl-breach.md):** `Execution Subagent` (`50/50` clean, `118.8K` avgCtx, `0.0% >300K`, `0` compactions) remains closed `wontfix`.

---

## Acceptance Criteria

- [x] Maintainer resolves `F3-1` (Option 1 `Trimmed Proposal B` vs. Option 2 `H0-pruned` vs. Option 3 `Pure H0`), `F3-2` (`SKILL.md:L54` boundary), and `F3-3` (contract test migration) and advances status to `ready-for-agent` (or `wontfix`).
- [x] Apply the approved minimal edit in `skills/orchestrator/SKILL.md` (`L14`, `L34`, `L52`, `L68-L69`) with all `4` `Screen` seams addressed (`Pillar 1` & `Pillar 3` halving dropped; `Pillar 2` 4 safety guards included if Option 1; `CUT-01`, `CUT-02`, `D-07`, and `SKILL.md:L54` intact).
- [x] Update `tests/test_package_contracts.py` (`test_ticket19_pure_navigator_and_investigate_before_sync_contracts` and related assertions) in the same patch to enforce the surviving invariants.
- [x] Verify the full unit and contract suite passes (`PYTHONDONTWRITEBYTECODE=1 py -3 -B -m unittest discover -s tests -t . -v`, `0` failures, `0` broken relative links, `0` `__pycache__`).
- [ ] Post-release telemetry watch (`[UNPROBED]`): verify in subsequent `v2.0.3` sessions whether JSON/log projection, `outline`/slice-first usage, and post-compaction delta discipline measurably reduce `Trunk` monster turns and compaction cadence under `ADR-0006` advisory prompts.

---

## Comments

- 2026-11-30 (Intake): Opened at `needs-triage` following full-corpus `512K flat1m` telemetry (`1,180` DBs, `37,725` steps), `v2.0.2` `Pure-Navigator` `0/610` post-mortem, and CogPrism Module 2 (`orch-v202-trunk-read-offload-m2-20261130`, `880.75s`, all-`flash`, `q2=true`, `verdict: RECOMMEND_B`) archived in [09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md](../../../docs/research/09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md). Maintainer tentatively leans toward Option 1 (`Trimmed Proposal B`), pending plain-language walkthrough and `F3-1`..`F3-3` confirmation before moving to `ready-for-agent`.
- 2026-11-30 (F3 Decisions Locked -- Moved to ready-for-agent): Maintainer confirmed `F3-1 = Option 1 (Trimmed Proposal B)`, `F3-2 = Preserve SKILL.md:L54 ("that must not guess")`, and `F3-3 = Approve Contract Test Migration` (`tests/test_package_contracts.py:L540-L594` preserving `CUT-01`, `CUT-02`, and `D-07`). Ticket transitioned to `Status: ready-for-agent`; zero runtime or test files modified yet pending maintainer decision on an optional pre-implementation CogPrism Module 1 audit vs. direct execution.
- 2026-11-30 (Trimmed Proposal B Implemented -- Ready for Code Review): Implemented `Trimmed Proposal B` in [SKILL.md](../../../skills/orchestrator/SKILL.md) (`15,410 B -> 15,408 B`: `L14`, `L34`, `L52`, `L68-L69` updated with `Pure-Navigator` retired, all `4` `Screen` safety guards included, and `D-07` / `L54` `"that must not guess"` / `CUT-01` / `CUT-02` preserved), migrated [test_package_contracts.py](../../../tests/test_package_contracts.py) (`test_ticket21_trunk_read_discipline_and_investigate_before_sync_contracts` + `2.0.3` version check), and staged `v2.0.3` metadata (`plugin.json`, `CHANGELOG.md`, `README.md`, `README.zh-CN.md`). Held at `Status: ready-for-agent` pending dual-axis `code-review` before commit, GitHub push, and local plugin sync.
- 2026-11-30 (v2.0.3 Resolved & Dual-Axis Code-Review Verified): Addressed all Standards + Spec `code-review` findings: (1) scoped the `SKILL.md:L52` ad-hoc navigator rule strictly to optional multi-minute discovery navigators while keeping independent reviews orthogonal under `ADR-0004` §3 / `SKILL.md:L16`; (2) removed host-specific `py -3 -B -c`/`python3 -B -c`, `PowerShell`, and `output.txt` leakage from `SKILL.md:L52` (delegating to `[references/harnesses.md](../../../skills/orchestrator/references/harnesses.md)` per `ADR-0007` §1, deduplicating `L14` Command Ownership, and adding unfamiliar-structure fallback); (3) updated `test_ticket21_trunk_read_discipline_and_investigate_before_sync_contracts` in [test_package_contracts.py](../../../tests/test_package_contracts.py) with host-leakage and review-orthogonality negative assertions; (4) appended the `v2.0.3` amendment to [ADR-0007](../../../docs/adr/0007-session-bound-command-ownership.md); (5) normalized `GLOSSARY.md` canonical terminology (`Execution Subagent` / `Trunk Session`) across [CHANGELOG.md](../../../CHANGELOG.md), [09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md](../../../docs/research/09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md), and this ticket; and (6) redacted machine-local user-profile paths in the research doc. Transitioned to `Status: resolved`.
