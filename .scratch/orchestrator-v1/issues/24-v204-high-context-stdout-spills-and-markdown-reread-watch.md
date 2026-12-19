# 24: v2.0.4 High-Context Stdout Spills and Post-Compaction Markdown Re-Read Watch

**What to build:** Parked observation ticket tracking two residual high-context compliance tails observed in live `v2.0.4` telemetry (`be3088ce`). No protocol or `SKILL.md` prose changes are authorized under this ticket now (preserving `OP-3` prompt anti-bloat discipline); re-evaluate only when sufficient additional multi-hour sessions accumulate.

**Blocked by:** None

**Category:** efficiency / observation

**Status:** wontfix

**References:** [ADR-0006](../../../docs/adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md) | [09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md](../../../docs/research/09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md) | [10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md](../../../docs/research/10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md) | [11-v1-to-v205-archived-telemetry-and-negative-results.md](../../../docs/research/11-v1-to-v205-archived-telemetry-and-negative-results.md) | [SKILL.md](../../../skills/orchestrator/SKILL.md)

---

## Verified `v2.0.4` Live Production Baseline (`be3088ce`)

Measured `v2.0.4` telemetry (`be3088ce`, `488` `Trunk Session` steps + `23` `Execution Subagent` dispatches / `341` steps under `512K flat1m`, vs `Cogprism-3` `v2.0.2`) is archived in [11-v1-to-v205-archived-telemetry-and-negative-results.md](../../../docs/research/11-v1-to-v205-archived-telemetry-and-negative-results.md) §6.

---

## Parked Residual High-Context Tails (Observation Only)

1. **Tail 1 -- `run_command` Stdout Spills to `output.txt`:**
   - `18/261` (`6.9%`) `run_command` invocations exceeded the host stdout truncation cap and spilled to `output.txt`, triggering `4` follow-up `output.txt` `read_file` slices (`67.9 KB` total; `run_command` total output `683.4 KB` = `1.37 MB/1k`).
2. **Tail 2 -- High-Context Post-Compaction Markdown Full Re-Reads:**
   - Under `370K-512K` long-session compaction, `rf.markdown` accounted for `861.3 KB` (`57.3%` of all `read_file` volume, `30` `>=10KB` full reads = `61.5/1k`), and post-compaction workspace re-reads totaled `367.6 KB` (`753 KB/1k`, `73.5 KB/compaction` -- down `-18.2%` vs `Cogprism-3` and `-51.2%` vs `v2.0.2` cohort, but non-zero unlike cold-start `S4`).

---

## Re-Evaluation Trigger (Parked Criteria)

- [x] Accumulate `>= 3` additional multi-hour `v2.0.4+` / `v2.0.5` production sessions spanning both coding and analysis workloads, then re-open triage only if either residual tail drives repeatable compaction-freeze overhead large enough to justify an `OP-3`-approved minimal change without regressing `SKILL.md` size or compliance.

---

## Resolution (`2026-12-19`, `wontfix` at Pareto Floor)

Closed as `wontfix` per [docs/research/16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md](../../../docs/research/16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md) §3.2 and [Ticket 29](29-v208-full-telemetry-audit-and-residual-remediation-backlog.md) (`P5`). Across `10+` multi-hour `v2.0.4+`-`v2.0.8` sessions (`4,829` `Trunk Session` steps), [SKILL.md](../../../skills/orchestrator/SKILL.md) and [harnesses.md](../../../skills/orchestrator/references/harnesses.md) already encode the `<= ~8 KB` stdout cap, here-string piping, index slicing, and lazy post-compaction re-read bounds; residual `output.txt` spills (`8.9%`, `255 KB` read) cost `~$0.09` across `3,605` steps (`0.03%` of spend), so further prompt additions fail `OP-3` anti-bloat discipline.
