# 25: v2.0.5 Clean Full-Repository Audit Remediation (D-01, D-02, CUT-01..05)

**What to build:** Track maintainer triage and remediation for the `2` Minor defects (`D-01`, `D-02`) and `5` verified cuts (`CUT-01`..`CUT-05`) surfaced by the zero-exemption `CogPrism v2.6.0 Chamber` full-repository audit (`orch-full-repo-v260-chamber-clean-20261207`, `0` Urgent defects, `36/36` baseline tests passing) archived in [12-v205-cogprism-v260-clean-full-repo-audit.md](../../../docs/research/12-v205-cogprism-v260-clean-full-repo-audit.md).

**Blocked by:** None

**Category:** bugfix / cleanup / docs

**Status:** resolved

**References:** [12-v205-cogprism-v260-clean-full-repo-audit.md](../../../docs/research/12-v205-cogprism-v260-clean-full-repo-audit.md) | [SKILL.md](../../../skills/orchestrator/SKILL.md) | [harnesses.md](../../../skills/orchestrator/references/harnesses.md) | [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) | [test_package_contracts.py](../../../tests/test_package_contracts.py) | [test_sync_memory.py](../../../tests/test_sync_memory.py) | [ADR-0004](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md) | [ADR-0007](../../../docs/adr/0007-session-bound-command-ownership.md)

---

## Findings & Resolution (`v2.0.6`)

See [12-v205-cogprism-v260-clean-full-repo-audit.md](../../../docs/research/12-v205-cogprism-v260-clean-full-repo-audit.md) (Sections 2 and 4) for primary-source coordinates, `Q2` probes, `147`-worker `/swarm` wire evidence, and load-bearing walls (`WALL-01`..`WALL-04`).

| Item | Severity / Type | Target | Resolution (`v2.0.6`) |
|---|---|---|---|
| `D-01` | `MINOR / SILENT_FAIL_OPEN` | [SKILL.md](../../../skills/orchestrator/SKILL.md#L52-L54), [harnesses.md](../../../skills/orchestrator/references/harnesses.md#L59) | Added the pre-investigation `manage_subagents(Action="list")` active-child check ahead of `Depth Matching & Read-Only Investigation` while preserving `Depth Matching < Then run sync`, and locked `list < Depth Matching < sync` in [test_package_contracts.py](../../../tests/test_package_contracts.py). |
| `D-02` | `MINOR / FAIL_SAFE` | [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py), [SKILL.md](../../../skills/orchestrator/SKILL.md#L28-L29), [ADR-0004](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md#L9) | Verified `147` local `/swarm` workers (`146/146` clean workers start at `step 0` `SYSTEM_MESSAGE/SYSTEM`; forked worker `f84130e1` emits headerless `"You are @probe-fork. Everything before this turn is @coordinator's memory..."`). Removed the spoofable `[Message]` board-assignment heuristic from `classify_origin()`, aligned `SKILL.md:L28-L29` and `ADR-0004:L9`, and added real-wire + spoof-resistance tests in [test_sync_memory.py](../../../tests/test_sync_memory.py). |
| `CUT-01..05` | Zero-behavior-change cleanup | [test_package_contracts.py](../../../tests/test_package_contracts.py), [harnesses.md](../../../skills/orchestrator/references/harnesses.md#L60), [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) | Pruned duplicate `--force-spawn` / `RESUME_EXISTING` assertions (`CUT-01`), removed the redundant `-337` B `<plan>` parenthetical (`CUT-02`), and removed the redundant `endswith("</SYSTEM_MESSAGE>")` guard, `exists` binding in `cmd_bind`, and unreachable `unknown command` `CliError` (`CUT-03..05`, `837 -> 828` lines). |

---

## Acceptance Criteria

- [x] Maintainer confirmed root remediation for `D-01`, `D-02` (`147`-worker `/swarm` wire verification), and `CUT-01`..`CUT-05` in `v2.0.6`.
- [x] (`D-01`) Active-child `manage_subagents(Action="list")` check precedes `Depth Matching` in [SKILL.md](../../../skills/orchestrator/SKILL.md#L52-L54) while preserving `Depth Matching < sync`, locked in [test_package_contracts.py](../../../tests/test_package_contracts.py).
- [x] (`D-02`) Root fix applied in [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py), aligned across [SKILL.md:L28-L29](../../../skills/orchestrator/SKILL.md#L28-L29) and [ADR-0004:L9](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md#L9), verified against real `/swarm` transcripts (`5/5`) and [test_sync_memory.py](../../../tests/test_sync_memory.py) spoof-resistance tests.
- [x] (`CUT-01..05`) All 5 cuts landed cleanly and `36/36` tests pass in both repo and installed plugin mirror.
