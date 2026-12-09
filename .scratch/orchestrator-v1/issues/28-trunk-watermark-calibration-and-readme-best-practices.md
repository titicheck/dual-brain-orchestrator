# 28: Trunk Watermark Calibration, Non-Blocking Discussion, and README Best Practices

**What to build:** Archive the `19`-session / `7,240`-step / `513`-dispatch `v2.0.x` `Trunk Session` KV-cache watermark and manual `/compact` counterfactual calibration in a 100%-desensitized research ledger ([15-trunk-watermark-and-manual-compact-calibration.md](../../../docs/research/15-trunk-watermark-and-manual-compact-calibration.md)) plus a visual payback SVG ([compact-watermark-payback.svg](../../../docs/assets/compact-watermark-payback.svg)), re-confirm `CUT-01` compatibility with Antigravity's native UI context-meter widget, and update [README.md](../../../README.md) and [README.zh-CN.md](../../../README.zh-CN.md) with (1) the 13th comparison dimension (**Non-Blocking Discussion & Cache Keepalive**), (2) explicit natural-compaction baseline labeling in `Benchmarks and Cost Breakdown`, and (3) a concise **Active Watermark Control** best-practices section framing open-ended lower-bound break-even floors (`>= 150K` pre-break floor / `>= 200K` and `>= 250K+` open-ended golden floor / avoid `<= 100K`, never a closed range or upper cap) and the Cache Hit-Rate Denominator Paradox.

**Blocked by:** None

**Category:** docs / research

**Status:** resolved

**References:** [SKILL.md](../../../skills/orchestrator/SKILL.md) | [harnesses.md](../../../skills/orchestrator/references/harnesses.md) | [README.md](../../../README.md) | [README.zh-CN.md](../../../README.zh-CN.md) | [compact-watermark-payback.svg](../../../docs/assets/compact-watermark-payback.svg) | [08-ticket19-pre-implementation-cogprism-audit.md](../../../docs/research/08-ticket19-pre-implementation-cogprism-audit.md) | [14-v207-ticket27-deadlock-airbags-chamber-audit.md](../../../docs/research/14-v207-ticket27-deadlock-airbags-chamber-audit.md) | [15-trunk-watermark-and-manual-compact-calibration.md](../../../docs/research/15-trunk-watermark-and-manual-compact-calibration.md) | [test_package_contracts.py](../../../tests/test_package_contracts.py)

---

## Empirical Findings & Design Scope

1. **Natural-Compaction `Trunk Session` Baseline (`19` clean `v2.0.x` sessions, `7,240` steps, `513` dispatches, `67` checkpoints):**
   - Total prompt tokens `2,035.13M` (`1,943.72M` cached, `91.41M` uncached), `15.21M` output tokens, `95.51%` KV-cache hit rate, `$754.06` flat `512K` list spend (`$2.00/M` uncached input, `$0.20/M` cached read, `$12.00/M` output), with `explicit /compact = 0` (median pre-compact `504,227` tokens, median compaction output `7,946` tokens, median post-compact `30,065` tokens).
   - Just `122` `>= 200K` cold-start steps (`1.7%` of steps) consumed `39.90M` uncached tokens (`43.6%` of all uncached input) -- exceeding the `39.27M` uncached increment across all `6,968` warm steps (`96.2%` of steps). Crucially, `101 / 186` post-step-0 cold starts occurred inside `<10m` normal interaction (`1-10m` non-deterministic server eviction/replica routing), making high watermarks a severe cost amplifier even without long breaks.

2. **Lower-Bound Guidance (Not a Rigid Upper Cap) & Denominator Paradox:**
   - Single-compact break-even rises monotonically with watermark (`<= 100K`: net `-$0.044` to `-$0.080` loss even on immediate cold start; `150K`: `8.1` warm steps or `+$0.046` on 1 cold start; `250K`: `4.9` warm steps or `+$0.226` on 1 cold start; `400K`: `3.3` warm steps or `+$0.496` on 1 cold start).
   - Counterfactual trajectory replay shows `Auto 512K + PreBreak>45m` pushes headline hit rate to `95.95%` (`-14.4%` spend), while proactive milestone `/compact` once context crosses `>= 200K` / `>= 250K+` (`>= 40%-50%` on Antigravity's native UI context-meter, open-ended floor with no upper cap) cuts real spend `-31.7%` to `-36.5%` and uncached tokens down to `59.1M` (`-33.3%` vs `88.6M`) despite a lower headline `Hit%` (`92.98%-93.78%` vs `95.64%`) caused by shrinking the bloated `300K-500K` cached-read denominator.

3. **Non-Blocking Discussion Synergy & `CUT-01` Re-Confirmation:**
   - Dual-Brain's `Trunk Session` returns to idle right after `bind`, allowing zero-CLI Q&A and architecture brainstorming via Direct Answer Gate Fast-Path while strictly serializing workspace writes (`N_max = 1`) and organically resetting the `~50 min` KV-cache TTL timer.
   - `CUT-01` ([08-ticket19-pre-implementation-cogprism-audit.md](../../../docs/research/08-ticket19-pre-implementation-cogprism-audit.md)) remains unchanged: Antigravity's native UI context-meter is a frontend widget absent from `<ADDITIONAL_METADATA>`, and `sync_memory.py` pre-dispatch `trunk_ctx_tokens` was rejected (`14.3%` Exit 3 error, `92.3%` missed `200K` crossings outside Route 1, `47.6%` repeat banner rate). No changes to `plugin.json`, `SKILL.md`, `harnesses.md`, `execution-protocol.md`, `sync_memory.py`, or `tests/`.

---

## Acceptance Criteria

- [x] Archive the 100%-desensitized `19`-session / `7,240`-step telemetry, uncached decomposition, counterfactual replay, single-compact break-even table, Denominator Paradox, non-blocking cache keepalive, and `CUT-01` boundary analysis in [15-trunk-watermark-and-manual-compact-calibration.md](../../../docs/research/15-trunk-watermark-and-manual-compact-calibration.md).
- [x] Update [README.md](../../../README.md) and [README.zh-CN.md](../../../README.zh-CN.md) with the 13th comparison dimension (**Non-Blocking Discussion & Cache Keepalive**), natural-compaction baseline clarification + research link in `Benchmarks and Cost Breakdown`, and the **Best Practices for Active Watermark Control** section (with its localized Chinese counterpart) while preserving all `Seam 2B` and `< 1,000`-byte adoption-snippet contracts.
- [x] Pass all repository contract and unit tests (`py -3 -m unittest discover -s tests -v`: `39/39 OK`) plus desensitization, UTF-8/LF, and 8-file runtime allowlist parity checks (`agy plugin validate --strict` passes) after final edits.
- [x] Sync updated `README.md` and `README.zh-CN.md` to the local installed plugin directory, commit the 4 target files, and push `main` to `origin/main` cleanly.

---

## Comments

- **2026-12-09:** Claimed Ticket 28 to archive empirical `Trunk Session` watermark calibration and publish best-practices guidance across `docs/research/15`, `README.md`, and `README.zh-CN.md`.
- **2026-12-09 (Closure):** Archived the `19`-session / `7,240`-step / `513`-dispatch `v2.0.x` calibration in [15-trunk-watermark-and-manual-compact-calibration.md](../../../docs/research/15-trunk-watermark-and-manual-compact-calibration.md), updated [README.md](../../../README.md) and [README.zh-CN.md](../../../README.zh-CN.md) with the 13th comparison dimension, natural-compaction baseline notes, and lower-bound watermark best practices (`>= 150K` floor / `~250K` golden milestone / avoid `<= 100K` + Denominator Paradox), and scheduled full contract tests, desensitization checks, 8-file plugin sync (`agy plugin validate --strict`), and `origin/main` push. Resolved.
- **2026-12-09 (Update):** Added the desensitized payback curve chart ([compact-watermark-payback.svg](../../../docs/assets/compact-watermark-payback.svg)) across `README.md`, `README.zh-CN.md`, and `docs/research/15`, and clarified across all four documents that `>= 200K` / `>= 250K+` (`>= 40%-50%` UI meter) is an open-ended golden high-return floor with monotonically rising payback (`+$0.136` at `200K` -> `+$0.496` at `400K`, `3.3-6.0` warm steps to break even) rather than a closed `200K-250K` range.
