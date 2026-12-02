# 24: v2.0.4 High-Context Stdout Spills and Post-Compaction Markdown Re-Read Watch

**What to build:** Parked observation ticket tracking two residual high-context compliance tails observed in live `v2.0.4` telemetry (`be3088ce`). No protocol or `SKILL.md` prose changes are authorized under this ticket now (preserving `OP-3` prompt anti-bloat discipline); re-evaluate only when sufficient additional multi-hour sessions accumulate.

**Blocked by:** None

**Category:** efficiency / observation

**Status:** needs-triage

**References:** [Ticket 22](22-v204-cogprism-m1-seam-hardening-and-read-discipline-trim.md) | [Ticket 23](23-v205-optb-single-repo-audit-cleanup-and-swarm-fork-doc-alignment.md) | [ADR-0006](../../../docs/adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md) | [09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md](../../../docs/research/09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md) | [10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md](../../../docs/research/10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md) | [SKILL.md](../../../skills/orchestrator/SKILL.md)

---

## Verified `v2.0.4` Live Production Baseline (`be3088ce`)

Measured from untruncated `transcript_full.jsonl` and local SQLite telemetry under strict `512K flat1m` pricing for `be3088ce` (`2026-11-30 22:10` to `2026-12-02 14:19 UTC+8`; `488` active `v2.0.4` `Trunk Session` steps + `23` `Execution Subagent` dispatches / `341` steps = `829` Core steps), compared against same-repo `Cogprism-3` (`v2.0.2`, `368` `Trunk Session` steps, same `Neon xhigh` model tier):

- **Total `Trunk Session` context growth:** `-20.9%` (`7.75 -> 6.13 MB/1k` steps).
- **`read_file` frequency & raw volume:** `-43.2%` frequency (`429.3 -> 243.9 / 1k`; `-53.4%` vs `v2.0.2` cohort) and `-37.9%` volume (`4.85 -> 3.01 MB/1k`; `-43.0%` vs `v2.0.2` cohort; `-72.2%` vs `v2.0.1`).
- **Raw `.json`/`.jsonl`/`output.txt` pagination:** `-70.6%` (`591.6 -> 173.8 KB/1k`; `-83.5%` vs `v2.0.2` cohort), with **`0` giant JSON/JSONL `read_file` walks**, `122` Python projections, and `181` PowerShell `@' ... '@` here-strings at `98.3%` first-try clean execution.
- **Hard protocol & invariant compliance:**
  - `D-07` (`investigate-before-sync`): `0/23` (`0.0%`) duplicate `sync` and `0/23` (`0.00`) post-`sync` stray reads.
  - `L14` command ownership: `3/3` (`100%`) immediate `manage_task(kill)` on auto-backgrounded `run_command`s with `0` `<plan>` leak.
  - `D-06` (`harnesses.md` Q&A isolation): `0` Q&A `harnesses.md` reads (`6/6` strictly on dispatch/post-compaction).
  - `CUT-03` navigator restraint: `0` ad-hoc navigator subagent spawns.
- **Brain health & cost (`512K flat1m`):**
  - `Execution Subagent`: `23/23` (`100%`) clean boot/`<report>`, `0` compactions, `$0.0201/1k out` (`257` cumulative stateless dispatches with `0` compactions).
  - `Trunk Session`: `96.87%` KV-cache hit rate and `$0.0453/1k out` (near parity with `$0.0446/1k out` in `Cogprism-3` `v2.0.2` despite heavy analysis/workflow workload shift and `3` late `501K-512K` compactions).

---

## Parked Residual High-Context Tails (Observation Only)

1. **Tail 1 -- `run_command` Stdout Spills to `output.txt`:**
   - `18/261` (`6.9%`) `run_command` invocations exceeded the host stdout truncation cap and spilled to `output.txt`, triggering `4` follow-up `output.txt` `read_file` slices (`67.9 KB` total; `run_command` total output `683.4 KB` = `1.37 MB/1k`).
2. **Tail 2 -- High-Context Post-Compaction Markdown Full Re-Reads:**
   - Under `370K-512K` long-session compaction, `rf.markdown` accounted for `861.3 KB` (`57.3%` of all `read_file` volume, `30` `>=10KB` full reads = `61.5/1k`), and post-compaction workspace re-reads totaled `367.6 KB` (`753 KB/1k`, `73.5 KB/compaction` -- down `-18.2%` vs `Cogprism-3` and `-51.2%` vs `v2.0.2` cohort, but non-zero unlike cold-start `S4`).

---

## Re-Evaluation Trigger (Parked Criteria)

- [ ] Accumulate `>= 3` additional multi-hour `v2.0.4+` / `v2.0.5` production sessions spanning both coding and analysis workloads, then re-open triage only if either residual tail drives repeatable compaction-freeze overhead large enough to justify an `OP-3`-approved minimal change without regressing `SKILL.md` size or compliance.
