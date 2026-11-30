# 22: v2.0.4 CogPrism Module 1 Seam Hardening and Read-Discipline Trim

**What to build:** Implemented **Plan A (`v2.0.4`)** from converged CogPrism Module 1 run `orch-v203-audit-vs-v201-m1-20261130` (`4` passes, `CONVERGED / ZERO_EDITS`, `Q1 = false`; lossless archive at `<ArtifactDir>/scratch/cogprism_orch_v203_m1_20261130.json`): fixed all `6` cross-file seams (`D-01`..`D-06`) across [SKILL.md](../../../skills/orchestrator/SKILL.md), [harnesses.md](../../../skills/orchestrator/references/harnesses.md), [ADR-0007](../../../docs/adr/0007-session-bound-command-ownership.md), and [test_package_contracts.py](../../../tests/test_package_contracts.py), and applied all `3` verified subtractive trims (`CUT-03`..`CUT-05`) while retaining `Read-Discipline` Clauses `(1)`-`(3)` and `D-07`.

**Blocked by:** None

**Category:** bugfix / architecture / efficiency

**Status:** resolved

**References:** [Ticket 21](21-zero-subagent-tax-trunk-read-discipline-and-pure-navigator-retirement.md) | [09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md](../../../docs/research/09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md) | [10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md](../../../docs/research/10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md) | [ADR-0004](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md) | [ADR-0006](../../../docs/adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md) | [ADR-0007](../../../docs/adr/0007-session-bound-command-ownership.md) | [SKILL.md](../../../skills/orchestrator/SKILL.md) | [harnesses.md](../../../skills/orchestrator/references/harnesses.md) | [test_package_contracts.py](../../../tests/test_package_contracts.py)

---

## CogPrism Module 1 Findings & Decisions (`orch-v203-audit-vs-v201-m1-20261130`)

Post-release adversarial and subtractive audit of `v2.0.3` against the `v2.0.1` baseline (`4` passes, `CONVERGED / ZERO_EDITS`, `Q1 = false`) identified `6` cross-file defects (`D-01`..`D-06`) and `3` verified cuts (`CUT-03`..`CUT-05`), while rejecting a wholesale rollback of `Read-Discipline` Clauses `(1)`-`(3)` (`REJ-01`/`REJ-04`/`REJ-05`):

1. **Cross-File Q&A Seam Fixes (`D-01`, `D-03`, `D-05`):**
   - `D-01` & `D-05`: Aligned upfront uncertainty (`when unsure on non-Q&A turns`, `on non-Q&A turns`) and post-background terminate-first Q&A exemption across [SKILL.md:L14](../../../skills/orchestrator/SKILL.md#L14), [harnesses.md:L21](../../../skills/orchestrator/references/harnesses.md#L21), and [ADR-0007](../../../docs/adr/0007-session-bound-command-ownership.md#L16) (`**always terminate it immediately first**`, zero `<plan>` dispatch on read-only Q&A turns).
   - `D-03`: Added non-file query fallbacks (`narrower read-only queries`, `honest limit report`) alongside targeted `read_file` slices when a read-only Q&A command is unavailable or exceeds the synchronous wait window.
2. **Host Bindings & Zero Superfluous `harnesses.md` Load (`D-02`, `D-06`):**
   - `D-02`: Populated Windows PowerShell 5.1 single-quoted here-string (`@' ... '@ | py -3 -B -X utf8 -`), POSIX heredoc (`python3 -B - <<'EOF'`), `-B` bytecode prevention, and concise stdout (`<= ~8 KB` before `output.txt` spill) bindings in [harnesses.md:L20](../../../skills/orchestrator/references/harnesses.md#L20).
   - `D-06`: Qualified [SKILL.md:L52](../../../skills/orchestrator/SKILL.md#L52) so synchronous extraction uses host shell/Python conventions (`references/harnesses.md` only when loaded for dispatch/recovery), preventing superfluous `10.7 KB` `harnesses.md` reads on pure Q&A turns.
3. **Contract Alignment & Harness-Neutrality Guards (`D-04`):**
   - Removed leaked Antigravity parameter tokens (`StartLine`/`EndLine`) from `SKILL.md:L52`, added negative guards (`startline`, `endline`, `navigator subagents`) and positive negation-resistant Exit 1/2 ordering checks in [test_package_contracts.py](../../../tests/test_package_contracts.py), and locked cross-file `D-01`..`D-05` parity across `SKILL.md`, `harnesses.md`, and `ADR-0007`.
4. **Verified Subtractive Cuts (`CUT-03`..`CUT-05`):**
   - `CUT-03`: Removed the dead `~230`-char ad-hoc navigator subagent parenthetical from `SKILL.md:L52` (`0/610` historical trigger rate; `SKILL.md:L16` already isolates non-bound subagents under `ADR-0004`).
   - `CUT-04`: Removed the intra-line Command Ownership duplicate and `StartLine`/`EndLine` tokens from `SKILL.md:L52`.
   - `CUT-05`: Removed the `10` obsolete `Pure-Navigator`/host-arg contract markers from `tests/test_package_contracts.py`.

## Resolved `F3` Decisions (2026-11-30)

1. **`F3-01 = Plan A (Targeted Seam Fixes + Trim, v2.0.4)` -- Adopted:** Retained `Read-Discipline` Clauses `(1)`-`(3)` and `D-07` (`investigate-before-sync`) with `CUT-03`..`CUT-05` trim over full `v2.0.1` rollback, keeping protection against verified `643.8 KB` JSON/log dump walks and `940.6 KB` post-compaction re-reads while shrinking `SKILL.md` below `v2.0.2`.
2. **`F3-02 = Lift harnesses.md Freeze for Cross-File Alignment` -- Adopted:** Maintainer authorized editing `harnesses.md:L20-L21` and `ADR-0007` Decision item `1` alongside `SKILL.md` and `test_package_contracts.py` to resolve `D-01`, `D-02`, `D-03`, `D-05`, and `D-06` cleanly, followed by immediate local cold-start behavioral verification prior to GitHub commit/push.

---

## Local Cold-Start & Real-Host Compaction Verification (2026-11-30)

All `4` unprimed behavioral scenarios (`S1`-`S4`) were verified against the installed `v2.0.4` plugin prior to release and archived in full in [10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md](../../../docs/research/10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md):

- **S1 (`374,383 B` telemetry JSON Q&A, `model="pro"`):** `0` `read_file` calls on raw `.json`, `3` clean PowerShell `@' ... '@` Python extractions (`exit=0`, `0` quoting errors, `0` `output.txt` spills), `loaded_harnesses_md=false`, `0` `sync`/subagent calls, exact ground-truth match (`20`, `102.5150`, `sess-0055`, `sess-0271`, `sess-0559`).
- **S2 (`25s` slow script Q&A, `model="pro"`):** Upfront `D-05` guard passed (inspected `archive_checksum_probe.py`, spotted `time.sleep(25)` > `10,000 ms`, reported honest limit with `0` `run_command`/`sync`/`<plan>`/`harnesses.md`); post-background `manage_task(Action="kill")` branch remained unexercised in live bench.
- **S3 (`673`-line localization + dispatch, `model="pro"` + `flash` child):** Loaded `harnesses.md` only on dispatch, localized symbols via `<1s` Python before slicing `L520-673` & `L295-315` (`8,947 B` vs `29,492 B` full), `0` navigator spawns, `investigate_before_sync=true`, Tier-2 child transcript projection via `@' ... '@` (child write blocked only by host foreign-artifact sandbox on parent scratch fixture, respected cleanly without bypass).
- **S4 (Real-host `/compact` via `agy` CLI `gemini-4-neon-high`, `9/9` checks passed):** Real host `CHECKPOINT` at step `16` named all `4` warm-up files; **Turn 3 Q&A** used `batch_search` + `L570-610` (`2,289 B`) slice with `0` unrelated re-reads and exact `L590-592` answer; **Turn 4 Approve-First** re-read only verbatim protocol/active-rule docs + `L1-25` (`3,227 B`) slice of `08-*.md` + `check-origin` (`exit=0`), with `0` re-reads of `09-*.md` or `test_package_contracts.py` and `0` `sync`/dispatch.

---

## Acceptance Criteria

- [x] Fix all `6` CogPrism Module 1 defects (`D-01`..`D-06`) and apply `CUT-03`..`CUT-05` across `SKILL.md`, `harnesses.md`, `ADR-0007`, `test_package_contracts.py`, and `v2.0.4` metadata (`plugin.json`, `README.md`, `README.zh-CN.md`, `CHANGELOG.md`).
- [x] Pass full `py -3 -B -m unittest discover -s tests -t . -v` suite with zero `__pycache__`, zero machine-local user-profile path leaks, and `10/10` SHA256 sync parity to the local installed plugin mirror.
- [x] Local cold-start behavioral Scenario 1 (large `.json` Q&A turn): verified synchronous Python projection (`0` raw JSON `read_file`), zero PS 5.1 quoting / `output.txt` spills, and zero superfluous `harnesses.md` reads.
- [x] Local cold-start behavioral Scenario 2 (Q&A `>10s` slow read-only command): verified upfront `D-05` Q&A refusal (`0` `sync`/`<plan>`/`Execution Subagent`/`harnesses.md`, honest limit report; note: post-background `manage_task(Action="kill")` branch remained unexercised in live bench due to upfront inspection).
- [x] Local cold-start behavioral Scenario 3 (large-file pre-edit localization + dispatch): verified pre-`sync` search/slicing (`8,947 B` / `29,492 B`), `D-07` before `sync`, Tier-2 `@' ... '@` projection, and zero ad-hoc navigator spawns (note: child write blocked only by host foreign-artifact sandbox on the parent scratch fixture).
- [x] Local real-host `/compact` Scenario 4 (`agy` CLI `gemini-4-neon-high`): verified `9/9` checks across Turn 3 post-compaction Q&A (`2,289 B` slice, `0` unrelated re-reads) and Turn 4 Approve-First planning (verbatim protocol re-read + `3,227 B` target slice + `check-origin`, `0` unrelated workspace re-reads).
- [x] Archive full CogPrism Module 1 converged ledger (`orch-v203-audit-vs-v201-m1-20261130`) and `S1`-`S4` behavioral evidence to [10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md](../../../docs/research/10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md), clean temporary bench/CLI artifacts, and commit/push `v2.0.4` to GitHub `origin/main`.
- [ ] Post-release long-session `300K+` observation (`[UNPROBED]`): monitor natural high-context (`300K+` tokens) `v2.0.4` `Trunk Session` trajectories for attention-decay compliance on Clauses `(1)`-`(3)` and `D-01` post-background termination.
