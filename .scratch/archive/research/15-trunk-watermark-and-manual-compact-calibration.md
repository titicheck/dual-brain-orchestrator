# Trunk Session Watermark Calibration, Manual Compaction Replay, and Non-Blocking Cache Synergy

> **Historical snapshot (2026-12-09, v2.0.x):** Chronological empirical record only; active contracts live in `skills/orchestrator/` and `docs/adr/`.

Empirical calibration study conducted on `2026-12-09` for [Ticket 28](../../orchestrator-v1/issues/28-trunk-watermark-calibration-and-readme-best-practices.md), analyzing `19` clean `v2.0.x` production `Trunk Session` transcripts (`7,240` LLM inference steps, `513` stateless `Execution Subagent` dispatches, and `67` host checkpoints) under natural auto-compaction (`explicit /compact = 0`).

> **Scope & Status Note:** This ledger is 100% desensitized (zero machine-local paths, zero session UUIDs, and zero internal project or model codenames). List-price figures use a uniform flat `512K` frontier rate card (`$2.00/M` uncached input, `$0.20/M` cached read, `$12.00/M` output) to isolate context-watermark and KV-cache mechanics cleanly. Runtime plugin code ([SKILL.md](../../../skills/orchestrator/SKILL.md), [harnesses.md](../../../skills/orchestrator/references/harnesses.md), [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py)) remains unchanged under `CUT-01`.

---

## 1. Cohort Summary & Natural-Compaction Baseline

Across `19` clean `v2.0.x` `Trunk Session` transcripts running under natural host auto-compaction (`explicit /compact = 0`), headline KV-cache efficiency is high, yet uncached cold-start spend concentrates disproportionately at elevated context watermarks:

| Metric | Observed Value (`v2.0.x` Natural-Compaction Baseline) |
|---|---|
| **Clean `Trunk Session` transcripts** | `19` sessions |
| **Total LLM inference steps / stateless dispatches** | `7,240` steps / `513` dispatches |
| **Total checkpoints (`explicit /compact = 0`)** | `67` natural auto-compactions |
| **Total prompt tokens** | `2,035.13M` (`1,943.72M` cached + `91.41M` uncached) |
| **Total output tokens** | `15.21M` |
| **Aggregate KV-cache hit rate** | `95.51%` |
| **Flat `512K` list spend (`$2.00 / $0.20 / $12.00`)** | `$754.06` |
| **Pre-compact context median** | `504,227` tokens (`36/67 >= 495K`; `31/67 < 495K`, sub-group median `419,169`) |
| **Compaction output / post-compact context medians** | `7,946` output tokens -> `30,065` post-compact tokens (`29,427` uncached) |

---

## 2. Uncached Input Decomposition (`91.41M` Total)

Breaking down all `91.41M` uncached input tokens across the `7,240` steps reveals that high-watermark cold starts (`>= 200K`) drive almost half of all uncached compute from a tiny fraction of turns:

| Uncached Source | Steps | Share of Steps | Uncached Tokens | Share of Uncached |
|---|---:|---:|---:|---:|
| `step0` (initial turn) | `19` | `0.3%` | `0.80M` | `0.9%` |
| `after_ckpt` (post-compaction reload) | `67` | `0.9%` | `1.85M` | `2.0%` |
| `ckpt_call` (compaction call input) | `70` | `1.0%` | `1.62M` | `1.8%` |
| `warm_inc` (normal warm-step increments) | `6,968` | `96.2%` | `39.27M` | `43.0%` |
| `cold_<100k` | `16` | `0.2%` | `0.97M` | `1.1%` |
| `cold_100-200k` | `48` | `0.7%` | `7.00M` | `7.7%` |
| `cold_200-300k` | `50` | `0.7%` | `12.16M` | `13.3%` |
| `cold_300-400k` | `44` | `0.6%` | `15.18M` | `16.6%` |
| `cold_400k+` | `28` | `0.4%` | `12.56M` | `13.7%` |
| **Subtotal: `>= 200K` high-watermark cold starts** | **`122`** | **`1.7%`** | **`39.90M`** | **`43.6%`** |

- **High-Watermark Amplification:** Only `122` steps (`1.7%`) suffered a `>= 200K` cold start, yet they burned `39.90M` uncached tokens (`43.6%`)—more than the `39.27M` cumulative warm delta across all `6,968` normal warm steps (`96.2%`).
- **Cold-Start Gap Distribution (`186` post-`step0` cold starts):** `<10m`: `101`, `10-30m`: `21`, `30-50m`: `7`, `>50m`: `57`. Contrary to assuming cold misses happen only after `>50 min` breaks ([14-v207-ticket27-deadlock-airbags-chamber-audit.md](14-v207-ticket27-deadlock-airbags-chamber-audit.md)), `101 / 186` cold misses occurred inside `<10 min` active interaction (`1-10m` non-deterministic server eviction or replica routing). Keeping context bloated magnifies every sporadic backend eviction into a `200K-500K` full uncached reload.

---

## 3. Counterfactual Trajectory Replay (`19` Sessions)

Using measured local compaction parameters (`POST_BASE=30,065`, `CKPT_OUT=7,946`, `CKPT_NEW=4,000`), replaying the exact `19`-session event stream across compaction policies isolates both the savings curve and the over-compaction inflection point:

| Policy (Same `19` Session Trajectories) | Checkpoints | Headline `Hit%` | Total Prompt | Uncached Input | List Spend | Delta vs `Auto 512K` |
|---|---:|---:|---:|---:|---:|---:|
| **`Auto 512K (natural)`** | `66` | `95.64%` | `2,033.6M` | `88.6M` | `$748.40` | `0.0%` |
| **`Auto 512K + PreBreak>45m`** | `126` | **`95.95%`** | `1,658.4M` | `67.2M` | `$640.59` | **`-14.4%`** |
| **`Manual cap 400K`** | `90` | `95.00%` | `1,580.4M` | `79.0M` | `$642.67` | `-14.1%` |
| **`Manual cap 300K`** | `129` | `94.13%` | `1,235.3M` | `72.5M` | `$565.77` | `-24.4%` |
| **`Manual cap 250K`** | `161` | `93.48%` | `1,057.7M` | `69.0M` | `$526.93` | **`-29.6%`** |
| **`Cap 250K + PreBreak>45m`** | `204` | `93.78%` | `1,012.9M` | `63.0M` | `$511.33` | **`-31.7%`** |
| **`Manual cap 200K`** | `213` | `92.55%` | `884.3M` | `65.9M` | `$491.70` | **`-34.3%`** |
| **`Cap 200K + PreBreak>45m`** | `255` | `92.98%` | `842.1M` | **`59.1M`** | **`$475.07`** | **`-36.5%`** |
| **`Cap 150K + PreBreak>45m`** | `341` | `91.12%` | `688.5M` | `61.1M` | `$456.17` | `-39.0%` |
| **`Manual cap 100K`** | `560` | `87.60%` | `541.8M` | `67.2M` *(rebounds)* | `$458.58` | `-38.7%` |

### The Cache Hit-Rate Denominator Paradox

Headline `Hit%` (`cached_input / total_prompt`) can be deeply misleading when evaluating manual compaction:
- Under `Auto 512K (natural)`, repeatedly paying `$0.20/M` to re-read `300K-500K` of accumulated context inflates the denominator to `2,033.6M` prompt tokens, producing an optically higher `95.64%` hit rate alongside `$748.40` spend and `88.6M` uncached tokens.
- Under `Cap 250K + PreBreak>45m` through `Cap 200K + PreBreak>45m`, total prompt reads drop `-50.2%` to `-58.6%` (`1,012.9M` to `842.1M`), absolute uncached tokens drop `-28.9%` to `-33.3%` (`63.0M` to `59.1M`), and real dollar spend drops **`-31.7%` to `-36.5%`**, even though headline `Hit%` displays as `93.78%` to `92.98%`.
- At `Manual cap 100K`, checkpoints surge to `560` and absolute uncached tokens rebound (`67.2M > 59.1M`)—even before accounting for unmodeled post-compact protocol/file re-read overhead and compaction wait freezes.

---

## 4. Single-Compact Break-Even Analysis & Open-Ended Lower-Bound Floors

![Manual /compact Payback Curve](../../../docs/assets/compact-watermark-payback.svg)

Each manual `/compact` pays a fixed tax (`~7,946` summary output tokens + `~30.1K` post-compact cold reload = `~$0.18-$0.24`). Break-even improves monotonically as context watermark rises—meaning higher watermarks (`>= 200K` / `>= 250K+`) form an open-ended high-return zone with no upper cap:

| Watermark at `/compact` | Fixed Compaction Tax | Warm Saving / Step | Warm Steps to Break Even | Net Gain if `1` Cold Start Follows | Policy Role |
|---|---:|---:|---:|---:|---|
| **`80K`** | `$0.179` | `$0.0100` | `18.0` steps | **`-$0.080` *(net loss)*** | Avoid |
| **`100K`** | `$0.183` | `$0.0140` | `13.1` steps | **`-$0.044` *(net loss)*** | Avoid |
| **`150K`** | `$0.193` | `$0.0240` | `8.1` steps | **`+$0.046`** | **Pre-break floor** (`>45m` breaks) |
| **`200K`** | `$0.203` | `$0.0340` | `6.0` steps | **`+$0.136`** | **High-return floor (`>= 200K`)** |
| **`250K`** | `$0.213` | `$0.0440` | `4.9` steps | **`+$0.226`** | **Golden milestone floor (`>= 250K+`, `>= 40%-50%` UI meter)** |
| **`300K`** | `$0.223` | `$0.0540` | `4.1` steps | **`+$0.316`** | Higher-payback milestone (`>= 250K+`) |
| **`400K`** | `$0.243` | `$0.0740` | `3.3` steps | **`+$0.496`** | Max single-rescue payback (no upper cap) |

### Recommended Guidance: Open-Ended Lower-Bound Floors, Never a Closed Range or Upper Cap

Because single-compact payback increases monotonically with context size (`+$0.046` at `150K` -> `+$0.136` at `200K` -> `+$0.226` at `250K` -> `+$0.316` at `300K` -> `+$0.496` at `400K`, breaking even in `3.3-6.0` warm steps once `>= 200K`), operational guidance intentionally specifies **open-ended minimum floors rather than a closed `200K-250K` range or hard upper cap**:
1. **Never compact `<= 100K`:** A compaction tax of `$0.179-$0.183` loses money even if a cold reload happens immediately afterward (`-$0.044` to `-$0.080`).
2. **`>= 150K` Pre-Break Floor:** Before stepping away for `>45 min` (past the `~50 min` TTL cliff in [05-production-telemetry-ttl-and-lifecycle-audit.md](05-production-telemetry-ttl-and-lifecycle-audit.md) / [14-v207-ticket27-deadlock-airbags-chamber-audit.md](14-v207-ticket27-deadlock-airbags-chamber-audit.md)), compact whenever context is `>= 150K` (`95.95%` hit rate, `-14.4%` Trunk spend).
3. **`>= 200K` / `>= 250K+` (`>= 40%-50%` on Antigravity's native UI context-meter) Open-Ended Golden Floor:** Any milestone compaction once context crosses `>= 200K`—and especially `>= 250K+`—delivers high and monotonically increasing payback (`+$0.136` at `200K` -> `+$0.226` at `250K` -> `+$0.316` at `300K` -> `+$0.496` at `400K`, `3.3-6.0` warm steps to break even) and **`-31.7%` to `-36.5%`** total Trunk savings (`$511.33–$475.07` vs `$748.40` in counterfactual replay) without inducing `<150K` over-compaction thrash.

---

## 5. Non-Blocking Discussion, Signal-to-Noise Fidelity, and `CUT-01`

1. **Signal-to-Noise Advantage Across `/compact`:** Official Native single-thread execution accumulates raw tool outputs, file dumps, and compiler errors inside one linear transcript (`264K` avg context, forcing lossy compactions every `44-58` steps). Dual-Brain's `Trunk Session` keeps execution artifacts out of the main thread and accumulates only compact decisions, five-section `<plan>` specs, and verified `<report>` summaries, preserving architectural truth across manual `/compact` with slower post-compact growth.
2. **Non-Blocking Parallel Discussion & Organic Cache Keepalive:** After `bind`, `Trunk Session` immediately returns to idle. While the stateless `Execution Subagent` runs asynchronously (`N_max = 1` serialized workspace writes), the user can ask read-only questions, review architecture, or sketch upcoming waves in `Trunk Session` via Direct Answer Gate Fast-Path (zero `sync_memory.py` calls, zero disk writes). Each interactive turn naturally resets the `~50 min` server KV-cache TTL timer without synthetic heartbeat calls.
3. **`CUT-01` Re-Confirmation & Native UI Context-Meter Widget:** Antigravity's native UI context-meter is a frontend visual widget that is **not** injected into `<ADDITIONAL_METADATA>`. Re-evaluating [08-ticket19-pre-implementation-cogprism-audit.md](08-ticket19-pre-implementation-cogprism-audit.md) confirms `CUT-01` remains the optimal boundary: pre-dispatch `sync_memory.py` `"trunk_ctx_tokens"` reminders suffered `14.3%` (`8/56`) `>=300K` prediction error, `92.3%` (`24/26`) missed `200K` crossings outside Route 1, and `47.6%` (`50/105`) repeat banner noise. Pairing the live native UI context-meter with empirical lower-bound `/compact` guidance in [README.md](../../../README.md) keeps `sync_memory.py` pure and zero-bloat unless the host later exposes real-time context metrics in `<ADDITIONAL_METADATA>`.
