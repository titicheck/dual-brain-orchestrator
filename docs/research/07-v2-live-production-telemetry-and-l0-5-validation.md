# `v2.0.1` Live Production Telemetry and `L0-5` Validation

Empirical full-corpus production audit covering **`2026-11-13 10:13` to `2026-11-28 23:46` (UTC+8)** across local Antigravity conversation SQLite databases, `transcript.jsonl` / `transcript_full.jsonl` logs, `conversation_summaries.db`, `orchestrator` `state.json` records, and `antigravity-pulse` pricing and quota calibration anchors. This report closes the live validation gap deferred in [06-v2-stateless-benchmark-and-pareto-evaluation.md](06-v2-stateless-benchmark-and-pareto-evaluation.md) across `161` stateless `Always-New` dispatches (`9` root trees, including clean Turn-0 `L0-5`).

> **Epistemic Tagging Legend:**
> - **`[Measured Production Telemetry]`**: Direct measurements from local Antigravity SQLite conversation DBs and on-disk `transcript.jsonl` / `transcript_full.jsonl` logs (`0` DB open errors, `0` unpriced steps, `+0.000%` surviving-step token reconciliation against `transcript_full.jsonl` across `5` flagship roots).
> - **`[Residual Watch Item]`**: Empirical boundary or follow-up optimization target remaining open after `v2.0.1` validation.

---

## 1. Corpus Anchor, Stratification, and Quota Calibration `[Measured Production Telemetry]`

To prevent automated experiment workers or upgrade-tail sessions from distorting human engineering comparisons, all `862` non-self conversations (`235` root trees; excluding the analysis session and its execution subagent) are partitioned into `6` mutually exclusive cohorts (`v2.0.0` stateless cutoff at `2026-11-22 22:27:36`; `FastKit` rollout at `2026-11-25 13:58:31`):

| Cohort | Convs | Roots | Inf Steps | Compactions | Total Tokens (M) | Output (M) | Cache Hit | AvgCtx | >200K Step% | Actual Spend | Neon 1x | N-2x (>200K) | Sub-3x (Carbon) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`Official_Native`** | 169 | 4 | 12,765 | 254 | 2,497.23 | 21.79 | 89.45% | 193.9K | 42.0% | $795.54 | $917.11 | $1,478.97 | $1,279.41 |
| **`Custom_Orch_v1x`** (`v1.0`–`v1.2`) | 136 | 5 | 5,891 | 28 | 1,264.61 | 9.32 | 92.76% | 213.1K | 48.2% | $435.61 | $445.78 | $729.48 | $476.31 |
| **`Custom_Orch_v2_Clean`** (`v2.0.1`) | 297 | 8 | 6,713 | 42 | 1,178.97 | 14.77 | 91.55% | **173.4K** | **34.0%** | $583.89 | $597.53 | $898.36 | $638.44 |
| **`Custom_Orch_v2_Tails`** (upgrade tail) | 32 | 2 | 966 | 10 | 171.31 | 1.61 | 91.95% | 175.7K | 33.2% | $73.05 | $74.58 | $112.37 | $79.17 |
| **`Standalone_Human`** (single / Swarm) | 16 | 6 | 1,028 | 7 | 234.59 | 2.09 | 90.32% | 226.2K | 50.0% | $129.66 | $130.27 | $224.21 | $132.09 |
| **`Cogprism_Workflow_Workers`** | 212 | 212 | 3,657 | 16 | 706.75 | 10.96 | 92.39% | 190.3K | 40.0% | $313.70 | $313.70 | $432.89 | $313.70 |
| **Full-Corpus Total (100% Additive)** | **862** | **235** | **31,020** | **357** | **6,053.46** | **60.53** | **91.00%** | **193.2K** | **41.2%** | **$2,331.45** | **$2,478.97** | **$3,876.28** | **$2,919.12** |

- **Output & Reconciliation Precision:** Total output across all `31,020` inference steps is `60.53M` tokens (`31.96M` visible response output). Across the `5` flagship roots (`L0-1`, `L0-2`, `L0-4`, `L0-5`, `cogprism-2`), SQLite `gen_metadata` matches surviving `step_type=15` records in `transcript_full.jsonl` with `+0.000%` token error (`cacheWriteTokens` = `0` across all rows).
- **Four Cost Lenses & Quota Calibration:** `Actual` uses list prices (`Neon $3/$0.15/$15`, `Hydrogen $1.50/$0.075/$7.50`, `Carbon $2/$0.10/$10`, `Opus 5.5 $4/$0.20/$20`); `Neon 1x` reprices Official `Carbon` steps at `Neon` rates to isolate architectural efficiency from model pricing; `N-2x` models `>200K` context `2x` tiers; `Sub-3x` reflects `Carbon 3.0x` subscription pool weight. Local `quota-calibration-v1.json` anchors calibrate **`gemini:5h` full pool at `~$114.66` (`208.2M` tokens)** and **`gemini:weekly` full pool at `~$401.02` (`996.2M` tokens)**.

---

## 2. Same-Codebase `L0-1`..`L0-5` Benchmark and Core Dual-Brain Decomposition `[Measured Production Telemetry]`

### Separating `Core Dual-Brain` (`Trunk` + `Right Brain`) from Orthogonal `/swarm`

At the full-tree level, `Custom_Orch_v2_Clean` averages `$89.01/1k` steps (`Neon 1x`) versus `Official_Native` `$71.85/1k`. Decomposing roles resolves this apparent gap immediately:

1. **Orthogonal `/swarm` and `egm-*` Multi-Model Reviews Dominate Full-Tree Spend:** In `cogprism-1`, **`70.7%` of total spend (`$173.13 / $244.88`)** came from orthogonal `/swarm` reviewers (`Opus 5.5`, `Neon XHigh`, `Carbon`), while `Right_Brain` execution accounted for only `6.2%` (`$15.14`). In `L0-5`, orthogonal `egm-*` / review subagents accounted for `32.7%` (`$39.73`) of full-tree spend. Official Native does not run `/swarm`, and `L0-1` (`7,955` steps) ran most subagents on `256K`-capped `worker-agy-hydrogen`.
2. **Higher Output Density per Step:** `Custom_Orch_v2_Clean` produces `2,200` output tokens per step (`+28.9%` over Official `1,707` and `+39.1%` over `v1.x` `1,582`), yielding the **lowest unit output cost** of all three camps (**`$0.0405/1k out`** vs Official `$0.0421` and `v1.x` `$0.0478`).

### Same-Codebase `GUIHENG-L0` Longitudinal Comparison (`L0-1`..`L0-5`) and Cross-Repo `v2.0.1`

On the `GUIHENG-L0` codebase, **`L0-2` (`Official 512K`) and `L0-5` (`Clean Turn-0 v2.0.1`) share the exact same `512K` context ceiling** (`L0-5`'s final `183` steps also overlapped post-Nov-25 FastKit usage):

| Session / Cohort (Core Dual-Brain = `Trunk + Right Brain`) | Inf Steps | Compactions | Output (K) | Cache Hit | AvgCtx | >200K Step% | `1x / 1k` Steps | `N-2x / 1k` Steps | `Sub-3x / 1k` Steps | `1x / 1k` Out | `5h` Quota / 1k (`Sub-3x`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `L0-1` (`24cd98b2`, Official `256K`) | 7,955 | 184 | 12,274 | 90.83% | 161.5K | 31.3% | $55.33 | $81.13 | $75.68 | $0.0359 | 66.0% |
| **`L0-2` (`d89020d4`, Official `512K` baseline)** | **3,687** | **64** | **6,484** | **89.35%** | **263.6K** | **64.6%** | **$91.56** | **$164.30** | **$123.42** | **$0.0521** | **107.6%** |
| `L0-3` (`d1e362b3`, `v1.0.0` Full / Core DB) | 1,409 / 959 | 9 / 5 | 2,049 / 1,371 | 91.0% / 90.4% | 230.1K / 246.2K | 56.6% / 59.5% | $89.64 / $93.63 | $155.86 / $168.65 | $93.65 / $93.63 | $0.0616 / $0.0655 | 81.7% |
| `L0-4a` (`fa0dc277` pre-cutoff, `v1.1.1` Core DB) | 1,904 | 14 | 2,788 | 94.71% | 261.7K | 62.2% | $62.12 | $111.18 | $62.12 | $0.0424 | 54.2% |
| `L0-4b` (`fa0dc277` `v2.0.x` tail Full / Core DB) | 656 / 451 | 7 / 2 | 1,016 / 671 | 91.1% / 92.5% | 175.3K / 188.8K | 32.8% / 37.3% | $78.18 / $67.12 | $117.88 / $104.96 | $82.06 / $67.12 | $0.0505 / $0.0451 | 58.5% |
| **`L0-5` (`4980f614`, Clean `v2.0.1` Full Tree)** | **1,493** | **12** | **2,610** | **91.79%** | **202.8K** | **44.9%** | **$81.27** (`-11.2%`) | **$131.83** (`-19.8%`) | **$82.57** (`-33.1%`) | **$0.0465** (`-10.7%`) | **72.0%** |
| **`L0-5` (`4980f614`, Core Dual-Brain `T+RB`)** | **1,186** | **5 (`RB=0`)** | **1,963** | **92.71%** | **206.3K** | **45.7%** | **$68.80** (`-24.9%`) | **$113.12** (`-31.2%`) | **$68.80** (`-44.3%`) | **$0.0416** (`-20.1%`) | **60.0%** |
| `cogprism-1` (`e12a468a`, `v2.0.1` Core DB) | 954 | 6 (`RB=0`) | 1,905 | 94.72% | 203.5K | 40.8% | $75.22 | $117.33 | $75.22 | $0.0377 | 65.6% |
| `cogprism-2` (`9621ad41`, `v2.0.1` Core DB) | 1,016 | 8 (`RB=0`) | 2,422 | 93.31% | 219.4K | 47.5% | $91.20 | $149.92 | $91.20 | $0.0383 | 79.5% |
| `R76S` (`10f57cd5`, `v2.0.1` Full / Core DB) | 641 / 531 | 2 / 2 (`RB=0`) | 1,275 / 963 | 88.6% / 89.2% | 154.8K / 164.4K | 29.6% / 31.8% | $91.97 / $87.49 | $144.61 / $144.46 | $101.31 / $87.49 | $0.0462 / $0.0482 | 88.4% |
| **`All Clean v2.0.1` Core Dual-Brain (`7` sessions)** | **4,072** | **22 (`RB=0`)** | **7,916** | **93.10%** | **199.2K** | **41.9%** | **$77.87** | **$125.59** | **$77.87** | **$0.0401** | **67.9%** |
| `All Official Native` | 12,765 | 254 | 21,790 | 89.45% | 193.9K | 42.0% | $71.85 | $115.86 | $100.23 | $0.0421 | 87.4% |
| `All Custom v1.x` | 5,891 | 28 | 9,319 | 92.76% | 213.1K | 48.2% | $75.67 | $123.83 | $80.85 | $0.0478 | 70.5% |
| `All Clean v2.0.1` (Full Tree) | 6,713 | 42 | 14,766 | 91.55% | 173.4K | 34.0% | $89.01 | $133.82 | $95.11 | $0.0405 | 83.0% |

*(Note: `L0-5` Core Dual-Brain comprises `377` `Trunk` steps + `809` `Right_Brain` steps; `All Clean v2.0.1` Core Dual-Brain comprises `2,048` `Trunk` steps + `2,024` `Right_Brain` steps across the `7` completed clean sessions, while the `161`-dispatch Right-Brain total across all `9` `v2.0.1` roots covers `2,357` steps.)*

### Left-Brain vs. Right-Brain Divergence

| Role Slice (`v2.0.1` vs `L0-4a v1.1.1`) | Inf Steps | Core DB Step% | Compactions | Cache Hit | AvgCtx | >200K Step% | `1x / 1k` Steps | `N-2x / 1k` Steps | `1x / 1k` Out |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`L0-4a` (`v1.1.1`) `Right_Brain`** (stateful reuse) | 1,572 | 82.6% | Multiple | 95.10% | 251.8K | 59.7% | $46.70 | $81.64 | $0.0343 |
| **`v2.0.1` `Right_Brain`** (`161` dispatches, `9` roots) | **2,357** | **49.7%** | **`0` (`0/2,357`)** | 90.35% (steady 91.56%) | **130.7K** (`-48%`) | **16.7%** (`-43 pp`) | **$40.33** (`-13.6%`) | **$49.60** (`-39.2%`) | **$0.0241** (`-29.7%`) |
| **`v2.0.1` `Trunk Session`** (`7` clean roots) | **2,048** | **50.3%** | 22 | **94.45%** | **266.8K** | **66.5%** | **$114.49** | **$199.62** | $0.0562 |

- **Right Brain Eliminates Bloat:** Stateless `Always-New` cuts Right-Brain `avgCtx` by `-48%` (`251.8K -> 130.7K`), drops `>200K` steps by `-43 pp` (`59.7% -> 16.7%`), delivers **`0` compactions across `2,357` steps**, and drives Right-Brain unit output cost down to **`$0.0241/1k out`**.
- **Trunk Context Retention Is Now the Sole Dominant Residual Cost Driver:** `All Clean v2.0.1` Core Dual-Brain `$77.87/1k` exceeds `L0-4a` `$62.12/1k` solely because `Trunk` step share rose from `17.4%` (`L0-4a`) to `50.3%` (due to heavy `/swarm` orchestration and planning reviews in `cogprism-1`/`cogprism-2`/`R76S`) while `Trunk` stayed at `266.8K` avgCtx (`66.5% >200K`), costing `2.84x` (`1x`) and `4.02x` (`N-2x`) as much per step as `Right_Brain`.

---

## 3. Speed, Switch Latency, Compaction Freeze, and Stream Stability `[Measured Production Telemetry]`

### Per-Model Inference Latency and Throughput (`31,020` Steps)

| Model | `N` | TTFT Mean | TTFT p50 | TTFT p90 | TTFT p95 | Stream TPS p50 | E2E TPS p50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`Gemini 4 Hydrogen`** | 18,071 | 5.51s | **4.27s** | 9.21s | 12.63s | **165.4** | **95.1** |
| **`Gemini 4 Neon`** | 8,957 | 7.92s | **6.73s** | 12.21s | 15.57s | **80.6** | **68.9** |
| **`Gemini 4 Carbon`** (Official planner) | 3,172 | **15.91s** | **11.08s** | **30.00s** | **41.02s** | 66.5 | **40.8** |
| `Claude Opus 5.5` (Swarm review) | 724 | 3.24s | 2.38s | 4.82s | 7.77s | 109.6 | 77.7 |

### Round-Trip Switch Overhead, Compaction Freeze, and `retryInfos` Anomalies

- **Official Same-Thread Switches (`335` measured switches) vs. `v2.0.1` Stateless Dispatches (`161` dispatches):**
  - Official `EXEC -> PLAN` (`n=167`): TTFT mean `21.78s` (`p50 16.08s`, `p90 36.70s`), `70.1%` zero-cache (`75.8%` even at `<180s`, `n=95`), mean `192.0K` uncached.
  - Official `PLAN -> EXEC` (`n=168`): TTFT mean `8.65s` (`p50 7.12s`, `p90 15.28s`), `67.3%` zero-cache (`62.4%` even at `<180s`, `n=141`), mean `157.1K` uncached.
  - Combined Official round-trip TTFT overhead: **`30.43s` mean (`23.20s` p50)**.
  - `v2.0.1` `SPAWN_NEW` (`n=161`): boot `3.29s` mean (`p50 2.65s`, `p90 5.02s`) + child Step-1 TTFT `3.34s` mean (`p50 3.19s`) = **`6.63s` LLM/boot overhead**. Including real CLI wall-clock (`sync` `n=148` p50 `2,555ms` and `bind` `n=143` p50 `2,155ms`, dominated by the `~2.1–2.4s` Windows PowerShell `run_command` startup floor while Python execution takes `~0.1–0.4s`), total round-trip is **`~11.3s`** (`~2.7x` faster than Official's `30.43s` mean).
- **Compaction Freeze & Stream Stability:**

| Stability Metric | `Official_Native` (`12,765` steps) | `Custom_Orch_v1x` (`5,891` steps) | `Custom_Orch_v2_Clean` (`6,713` steps) | `L0-2` vs. `L0-5` (Same `512K` Codebase) |
|---|---:|---:|---:|---|
| **Compaction Cadence** | `1 / 50.3` (`254`) | `1 / 210.4` (`28`) | **`1 / 159.8`** (`42`; `RB = 0`) | `L0-2`: `1/57.6` vs `L0-5`: `1/124.4` |
| **Compaction Freeze Lost Time** | `27.1 min / 1k` | `4.9 min / 1k` | **`8.9 min / 1k` (`-67.1%`)** | `L0-2`: `31.0m/1k` vs `L0-5`: `15.8m/1k` (`-49%`) |
| **`retryInfos` Stream Anomalies** | `23` (`1.80/1k`): **`7` 5-min timeouts**, `3` disconnects, `17` capacity | `3` (`0.51/1k`): `1` timeout, `2` cancelled | `10` (`1.49/1k`): **`0` timeouts**, `4` disconnects, `6` capacity | `L0-2`: `18` (`6` timeouts) vs `L0-5`: `3` (**`0` timeouts**) |

*(Note: Raw `Active Min/1k` — `Official` `522.9m`, `v1.x` `940.9m`, `v2.0.1` `810.9m` — aggregates parallel subagent and long test/diagnostic tool durations and is not a per-step latency penalty; per-output model inference time stays flat at `9.89s` vs `10.17s / 1k out` because `Neon` is `1.7x` faster than `Carbon`.)*

---

## 4. KV-Cache Physics and the `2026-11-21` Server TTL Step-Change `[Measured Production Telemetry]`

### Cohort Hit Rates and Corpus-Wide Zero-Cache Decomposition

| Cohort | Aggregate Hit% | `Trunk` Hit% | `Right_Brain` Hit% (All / Steady) | Zero-Cache Step% |
|---|---:|---:|---:|---:|
| **`Official_Native`** | 89.45% | 87.04% | 88.13% / 88.53% | 7.36% |
| **`Custom_Orch_v1x`** | 92.76% | 91.30% | 94.39% / 94.47% | 5.75% |
| **`Custom_Orch_v2_Clean`** | 91.55% | **94.38%** | 90.33% / 91.56% | 6.70% |

Across all `31,020` steps (`2,118` zero-cache events), uncached resets decompose cleanly into five causes:

1. **Same-model `>= 300s` idle expiration:** `413` events, `101.98M` uncached tokens (`$247.78` `1x`).
2. **Same-model `< 300s` LRU / anomaly jitter:** `315` events, `63.29M` tokens (`$158.01` `1x`).
3. **Official same-thread cross-model switches:** `227` events across just `4` Official sessions, `53.60M` tokens (`$129.63` `1x`). Crucially, even when switching within `< 180s`, Official `EXEC -> PLAN` misses `75.8%` (`n=95`) and `PLAN -> EXEC` misses `62.4%` (`n=141`)—proving structural model-bucket mismatch independent of idle time.
4. **Subagent Step-1 cold starts:** `818` events corpus-wide, `15.27M` tokens (`$39.19` `1x`). Across all **`161` `v2.0.1` `SPAWN_NEW` dispatches**, Step-1 cold prefill averages **`24,492` uncached tokens (`p50 24,108`)** at **`$0.0404/spawn` (`$6.51` total, `~1.0%` of `v2.0.1` spend)**.
5. **Compaction resets:** `345` events, `8.96M` tokens (`$23.31` `1x`).
6. **`v2.0.1` `Trunk >200K` cold reloads:** **`47` events**, `15.04M` uncached tokens, costing **`$46.59` `1x` (`19.6%` of `v2.0.1` Trunk spend)** and **`$93.19` `N-2x` (`22.5%`)**. Forensic gap decomposition across the `7` clean `v2.0.1` Trunks (`46` events, `14.76M` uncached tokens, `$44.27` `1x` / `$88.54` `2x`; see Section 6.4) shows that **`47.8%` (`$21.58` `1x`) occur in `<5m` server LRU jitter**, `28.3%` (`$11.82` `1x`) in `5-30m` gaps, and only `23.9%` (`$10.87` `1x`) in `>30m` human breaks or long waits.

### Confounder Disclosure: `2026-11-21` Server-Side `5–30 min` TTL Step-Change

Splitting same-model continuous steps around `2026-11-22` reveals a major server-side KV-cache retention change starting on **`2026-11-21`**:

| Idle-Gap Bucket | `11-13..11-22` `N` | Pre Zero-Cache% | Pre Hit% | `11-23..11-28` `N` | Post Zero-Cache% | Post Hit% |
|---|---:|---:|---:|---:|---:|---:|
| `0–60s` | 16,627 | 0.7% | 95.0% | 9,143 | 0.5% | 93.6% |
| `60–180s` | 994 | 4.3% | 90.6% | 1,183 | 3.0% | 92.2% |
| `180–290s` | 201 | 18.9% | 75.2% | 240 | 10.8% | 84.0% |
| `290–315s` | 32 | 15.6% | 70.9% | 38 | 7.9% | 87.1% |
| **`315–600s` (`5–10m`)** | **224** | **38.8%** | **56.5%** | **186** | **7.5% (`-31.3 pp`)** | **88.3% (`+31.8 pp`)** |
| **`600–1800s` (`10–30m`)** | **218** | **50.9%** | **44.9%** | **160** | **16.2% (`-34.7 pp`)** | **83.9% (`+39.0 pp`)** |
| **`> 1800s` (`>30m`)** | **134** | **91.8%** | **4.6%** | **71** | **66.2% (`-25.6 pp`)** | **40.0% (`+35.4 pp`)** |

Daily slicing of `315–1800s` gaps across major roots pinpoints the step-change at `2026-11-21`: daily zero-cache ran **`41.7%–80.8%`** (`12.0%–50.8%` hit) during `11-13..11-20`, then dropped to **`0.0%–11.1%`** during `11-21..11-28` (aside from a single `11-24` spike to `33.3%`; post-Nov-23 `Gemini 4 Neon (XHigh)` `n=191` achieved `7.9%` zero-cache and `91.1%` hit in `5–30m` gaps).

- **Honest Attribution:** `v2.0.1` `Trunk`'s `94.38%` hit rate benefits from **both** architectural dual-session isolation (proven independently by Official Native's `62.4%–75.8%` zero-cache rate even `<180s`) **and** this post-`11-21` server TTL tailwind. Practically, any `Execution Subagent` wave finishing under `30 min` now wakes `Trunk` mostly warm (`~91%` hit), concentrating remaining Trunk cold-reload losses in `>30m` human/overnight breaks where a manual `/compact` before stepping away eliminates high-context cold reloads.

---

## 5. `v2.0.1` Live Production Health, Rollback Gate Results, and Residual Watch `[Measured Production Telemetry]`

Across all **`161` stateless dispatches** over `9` `v2.0.1` roots (`L0-5`, `cogprism-1`, `cogprism-2`, `R76S`, `ziping`, `Troubleshooting`, `swarm-arch`, `L0-4b`, `orch-2b`):

| [Ticket 13](../../.scratch/orchestrator-v1/issues/13-v113-empirical-watch-and-residual-boundaries.md) Gate / Watch Metric | Threshold / Baseline | `161`-Dispatch Measured Result | Status |
|---|---|---|---|
| **Rollback Trigger 1: Boot read failure** | `> 5.0%` | **`0 / 161` (`0.00%`)** cleanly read `execution-protocol.md` + `pages/` | **PASS** |
| **Rollback Trigger 2: `<report>` / memory-loss rework** | `M1 > 25%` or lost contact | **`161 / 161` (`100%`) returned `<report>`**; `0` missing; `0` premature; `152` clean retired kills | **PASS** |
| **Rollback Trigger 3: Short micro-dispatches (`<=3` st or `<=5` tc)** | `>= 25%` with friction | **`3 / 161` (`1.86%`)** (`$0.11` total cold-start cost); `<5m` follow-ups `37 / 161` (`23.0%`) | **PASS** |
| **Right-Brain stability & runaway (`M4`)** | p95 `> 45` with drift | Steps/dispatch `p50 10` / `p90 24` / `p95 43` / `max 121`; tool calls `p50 21` / `p90 61` / `p95 81` / `max 290` (vs `L0-4` `446`); **`0` compactions** | **PASS** |
| **Engine invariants (`schedule` / `status` / `>10s` cmds)** | `schedule=0`, `status=0` | `0` `schedule` and `0` `manage_task(status)` on `L0-5`, `cogprism-1`, `R76S`, `ziping`, `L0-4b`; `cogprism-2` had `schedule=2`, `manage_task(status)=13` during workflow/swarm orchestration; `>10s` Trunk cmds concentrated in `R76S` (`25`) and `Troubleshooting` (`27`) interactive system diagnostics (`5–8` in pure SWE roots `L0-5`/`cogprism-1`/`cogprism-2`) | **Healthy** |
| **Boundary 1: Spontaneous `research` / `depth=2` offloading** | Reduce Trunk `avgCtx < 200K` | **`trunk_research_spawns = 0`**, **`depth2_child_spawns = 4`** (`v2_swarm_calls = 266`, `trunk_ortho_spawns = 15`); Trunk stays at **`266.8K` avgCtx (`66.5% >200K`)** | `[Residual Watch Item]` |

### Open Residual Conclusions

1. **Right-Brain Statelessness Is Validated:** All three [Ticket 13](../../.scratch/orchestrator-v1/issues/13-v113-empirical-watch-and-residual-boundaries.md) rollback triggers cleared cleanly across `161` live dispatches with `0` boot failures, `0` right-brain compactions, and `~2.7x` faster round-trip switching than Official Native.
2. **Boundary 1 Remains the Single Primary Residual Target:** `trunk_research_spawns = 0` leaves `Trunk Session` at `266.8K` avgCtx (`66.5% >200K`, `$114.49/1k` `1x` / `$199.62/1k` `N-2x`). While `47` corpus-wide `v2.0.1` Trunk `>200K` cold reloads cost `$46.59` `1x` (`$93.19` `N-2x`), Section 6.4 shows that across the `7` clean `v2.0.1` Trunks (`46` events, `14.76M` uncached tokens, `$44.27` `1x` / `$88.54` `2x`), `47.8%` (`$21.58` `1x`) occur in `<5m` server LRU jitter, `28.3%` (`$11.82` `1x`) in `5-30m` gaps, and only `23.9%` (`$10.87` `1x`) in `>30m` breaks/waits. Manual `/compact` before `>30m` breaks therefore recovers only `~24%`; keeping steady-state `Trunk` `<200K` (via `research` offloading and milestone wave scoping; see Section 6 and Tickets 19-20) is required to eliminate the `76%` mid-work LRU and `2x`-tier losses.

---

## 6. Forensic Root-Cause Decomposition of Residual Bottlenecks (2026-11-29) [Measured Production Telemetry]

To move beyond aggregate `avgCtx` symptoms, a secondary forensic audit decomposed all `7` clean `v2.0.1` root `transcript_full.jsonl` logs (`L0-5`, `cogprism-1`, `cogprism-2`, `R76S`, `ziping`, `Troubleshooting`, `swarm-arch`) and all `161` `v2.0.1` Right-Brain dispatches by payload byte source, tool lifecycle, idle-gap bucket, and per-dispatch tail distribution.

### 6.1 Trunk Payload Composition (`23.1 MB` Across `7` Clean Trunks)

| Trunk Payload Source | Logged Volume | Share | Notes / Root-Cause Attribution |
|---|---:|---:|---|
| **`RES_read_file`** (`1,205` paired returns / `1,212` calls) | **`9.63 MB`** | **`41.7%`** | **Dominant #1 driver** (`trunk_research_spawns = 0`) |
| `PLANNER_Thinking` + `PLANNER_Resp` | `1.95 + 1.20 MB` | `13.7%` | `8.5%` thinking + `5.2%` visible response |
| `RES_run_command` (`917` paired calls) | `2.13 MB` | `9.2%` | Driven by ad-hoc scans (`0.72 MB`) and diagnostics (`0.47 MB`) |
| Orthogonal + `/swarm` (`SYS_Route3_Ortho` `0.99` + `RES_read_board` `0.66` + `RES_swarm` `0.46 MB`) | `2.11 MB` | `9.2%` | Concentrated in `/swarm`-heavy sessions |
| `TOOL_ARG_Other` | `1.91 MB` | `8.3%` | Non-plan tool arguments |
| `TOOL_ARG_Plan` | `1.74 MB` | `7.6%` | `<plan>` dispatch payloads |
| **`SYS_Route1_Report` (`<report>`)** | **`0.58 MB`** | **`2.5%`** | **Not a bloat driver** |

### 6.2 `read_file` Decomposition (`1,205` Paired Returns, `9.63 MB`) & `M5` Review Discipline

- **Phase Split (`1,212` tool calls):** Planning `943` (`77.8%`), Route 1 `[plan review]` `221` (`18.2%`), and `/swarm` `48` (`4.0%`). Even after `FastKit` rollout, `cogprism-2` Trunk still executed `263` direct `read_file` calls (`3.01 MB`), reaching `291.8K` avgCtx (`74.7% >200K`, `8` compactions).
- **`M5` Review Check (`144` Route 1 reviews):** Overall average was `1.53` `read_file`/review (`96/144 = 66.7%` had `0` `read_file`; `18/144 = 12.5%` had `>2`). Clean terminal reviews (`stop_to_user`, `n=122`) averaged **`0.62` `read_file`/review** -- cleanly passing the [Ticket 15](../../.scratch/orchestrator-v1/issues/15-tier1-verification-blind-spot-and-trunk-overread.md) / [Ticket 13](../../.scratch/orchestrator-v1/issues/13-v113-empirical-watch-and-residual-boundaries.md) `M5 <= 2.0` discipline bar -- whereas chained next-wave reviews (`dispatch_next`, `n=22`) averaged **`6.59` `read_file`/review** because Trunk investigated Wave N+1 directly (`trunk_research_spawns = 0`).
- **Content Category Split (`1,205` paired returns):** `repo_docs_specs_issues` `442` (`36.7%`, `3.52 MB` / `36.6%`, avg `8.2 KB`), `brain_artifacts_or_logs` `215` (`17.8%`, `2.61 MB` / `27.1%`, avg `12.4 KB`), `skills_rules_config` `186` (`15.4%`, `1.67 MB` / `17.4%`, avg `9.2 KB`), `repo_source_code` `319` (`26.5%`, `1.67 MB` / `17.3%`, avg `5.4 KB`), and `repo_config_data` `35` (`2.9%`, `0.16 MB` / `1.7%`, avg `4.8 KB`).
- **Lifecycle / Duplication Split (`1,205` paired returns; `677/1,205 = 56.2%` / `5.49 MB` re-read a previously read path in the same root):**
  - *First read in session:* `528` (`43.8%`), `4.14 MB` (`43.0%`). Single-step bursts reading `>=3` files occurred `161` times (`>=5` files `70` times, max `15`).
  - *Cross-`CHECKPOINT` compaction re-read snowball:* `332` (`27.6%`), `2.82 MB` (`29.3%`), led by `SKILL.md` (`61` calls, `629.6 KB`), `spec.md` (`15` calls, `296.9 KB`), and `harnesses.md` (`21` calls, `234.9 KB`).
  - *Same-epoch multi-chunk browsing (different line ranges of the same file):* `303` (`25.1%`), `2.30 MB` (`23.8%`), e.g., `13-fixed-point-prism-loop-architecture.md` (`31` calls, `473.1 KB`), `fastkit.py` (`28` calls, `217.2 KB`), `_compiler.py` (`36` calls, `211.6 KB`), and `_runner.py` (`28` calls, `151.3 KB`).
  - *Same-epoch exact duplicate (same path + range):* `42` (`3.5%`), `0.38 MB` (`3.9%`).

### 6.3 `run_command` Decomposition (`917` Paired Calls, `2.13 MB`)

| `run_command` Category | Calls | Share (Calls) | Volume | Share (Bytes) | Avg / Call | Notes |
|---|---:|---:|---:|---:|---:|---|
| `adhoc_script_or_shell_scan` | 221 | 24.1% | `0.72 MB` | 34.1% | `3.4 KB` | Largest shell payload driver |
| `sys_diag_ops` | 114 | 12.4% | `0.47 MB` | 22.3% | `4.3 KB` | Concentrated in `R76S` and `Troubleshooting` |
| `git_inspect` | 140 | 15.3% | `0.31 MB` | 14.5% | `2.3 KB` | Tier-1 status/diff checks |
| `test_or_check` | 71 | 7.7% | `0.28 MB` | 13.3% | `4.1 KB` | Direct Trunk verification runs |
| `sync_memory_cli` | 329 | 35.9% | `0.18 MB` | 8.7% | `0.6 KB` | Negligible context weight; `~4.7s` `sync+bind` Windows PowerShell startup floor accounts for `~41%` of `~11.3s` round-trip latency (accepted under [ADR-0006](../../docs/adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md) pure-Skill boundary) |
| `other_cmd` | 32 | 3.5% | `0.11 MB` | 5.2% | `3.5 KB` | Miscellaneous shell calls |
| `fastkit_cli` | 10 | 1.1% | `0.04 MB` | 1.9% | `4.1 KB` | Direct CLI search calls |

### 6.4 Non-Linear `<5m` Server LRU Amplifier on `>200K` Trunk (`46` Events, `7` Clean Trunks)

Across the `7` clean `v2.0.1` Trunks, `46` `>200K` cold-reload events burned `14.76M` uncached tokens (`$44.27` `1x` / `$88.54` `2x`):

- **`<5m` gaps (`22/46` = `47.8%`, `7.19M` tokens, `$21.58` `1x` / `$43.16` `2x`):** `USER_INPUT <5m` `11`, `SWARM_WAIT <5m` `4`, `ROUTE3_OTHER_SYS <5m` `4`, and `ROUTE1_RB_WAIT <5m` `3` (e.g., `cogprism-2` step `918` burned `$1.53` `1x` / `$3.05` `2x` on a `509K` cold prefill after `236s`; `L0-5` step `204` cold-reloaded `344K` after `20s`).
- **`5-30m` gaps (`13/46` = `28.3%`, `3.94M` tokens, `$11.82` `1x`):** `USER_INPUT` `5`, `SWARM_WAIT` `4`, `ROUTE3_OTHER_SYS` `3`, and `ROUTE1_RB_WAIT` `1`.
- **`>30m` gaps (`11/46` = `23.9%`, `3.62M` tokens, `$10.87` `1x`):** `USER_INPUT` `5`, `ROUTE1_RB_WAIT` `4` (`$3.93` `1x`), and `ROUTE3_OTHER_SYS` `2`.
- **Operational implication:** Manual `/compact` before `>30m` breaks recovers only `~24%` (`$10.87` `1x`). Keeping steady-state `Trunk` `<200K` is required to eliminate the `76%` mid-work LRU and `2x`-tier losses.

### 6.5 Right-Brain Mega-Dispatch Tail (`161` Dispatches) & `M6` Reset Stability

- **Mega-dispatch concentration (`3/161` = `1.9%`):** Three oversized dispatches -- all in `L0-5` on `2026-11-23` (`3a8d7acf` `121` st / `290` tc / `2.2h` / `291.8K` avgCtx / `83` `>200K` st / `$7.93`; `6a2c95cb` `117` st / `269` tc / `1.25h` / `257.1K` avgCtx / `79` `>200K` st / `$5.08`; `f69a32db` `91` st / `267` tc / `1.0h` / `256.8K` avgCtx / `65` `>200K` st / `$3.86`) -- produced **`57.6%` (`227/394`) of all Right-Brain `>200K` steps** with **`depth2_spawns = 0`**, while simultaneously holding `Trunk` past the `30m` KV-cache TTL (`4` `ROUTE1_RB_WAIT >30m` cold reloads = `$3.93` `1x`).
- **`>=30`-step tail (`12/161` = `7.5%`):** Generated **`83.8%` (`330/394`) of all Right-Brain `>200K` steps** and `33.6%` (`$31.95 / $95.06`) of Right-Brain `1x` spend (`>200K` steps represent `37.4%` of Right-Brain `N-2x` spend).
- **`depth=2` activation inversion:** All `4` `depth2_spawns` occurred on tiny `7-12`-step dispatches (`1` in `cogprism-2`, `3` in `ziping`), with `0` on mega-waves.
- **`M6` stability:** `0` `sync_memory.py reset` calls across all `7` clean `v2.0.1` roots (`145` dispatches); all `9/161` unkilled dispatches were the terminal idle dispatch of each root (`152/152 = 100%` non-terminal retirements cleaned up).
- **Follow-up intake tickets:** [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md) (Trunk context bloat and compaction re-reads) and [Ticket 20](../../.scratch/orchestrator-v1/issues/20-right-brain-mega-dispatch-tail-and-trunk-30m-ttl-breach.md) (Right-Brain mega-dispatch tail and `30m` Trunk TTL breach).

---

## 7. Live Pure-Navigator Benchmark (`S1`-`S3`), `C1+` Selection, and Ticket 20 Sweet-Spot Telemetry (2026-11-29) `[Measured Production Telemetry]`

To resolve [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md) and calibrate [Ticket 20](../../.scratch/orchestrator-v1/issues/20-right-brain-mega-dispatch-tail-and-trunk-30m-ttl-breach.md) with direct local measurements rather than assumptions, we audited all `33` historical local `research` subagent instances, derived the empirical `Trunk Session` workspace-read sweet spot (`804` calls / `188` turns), ran a 3-scenario live Pure-Navigator benchmark (`S1`-`S3`), tested and falsified `C2`, and decomposed all `161` `v2.0.1` Right-Brain dispatches by step bucket and `>30m` runtime cause.

### 7.1 Historical `research` Subagent Capability Audit (`33` Local Instances in `conversation_summaries.db`)

- **Actual tools invoked:** `read_file` (`2,141`), `run_command` (`344`, read-only sandbox), `send_message` (`34`), `mcp_fastkit_core_batch_search` (`28`, confirming native FastKit MCP access), and `manage_task` (`3`); zero write tools and no external network access.
- **Verified path reachability:** Workspace code and docs, `.scratch/` (`93` reads), and `.gemini/` artifacts/logs (`528` reads).
- **Historical open-ended pitfall:** Prior open-ended audit prompts ran `p50 = 21` steps (`mean 23.5`, `max 68`), `p50 = 525s` (`8.7 min`, `p90 934s`), and `p50 = $0.95` Flash (`mean $1.21`, `max $3.84`) -- demonstrating the necessity of strict Pure-Navigator output scoping.

### 7.2 Empirical Workspace Read Sweet Spot (`804` Workspace `read_file` Calls / `188` Reading Turns = `5.35 MB` Across `7` Clean `v2.0.1` Trunks)

- **Single-call size distribution (`804` calls):**
  - `<2 KB`: `139` (`17.3%`, `0.15 MB` / `2.8%`)
  - `2-5 KB`: `289` (`35.9%`, `0.90 MB` / `16.9%`)
  - `5-10 KB`: `215` (`26.7%`, `1.46 MB` / `27.3%`)
  - **Sweet-spot boundary (`<10 KB` / `<~300` lines):** **`79.9%` of calls (`643/804`)** producing **`47.0%` of bytes (`2.51 MB`)** vs. **`>=10 KB` (`>=~300` lines):** **`20.0%` of calls (`161/804`)** generating **`53.1%` of bytes (`2.83 MB`)** -- aligning directly with FastKit's `<300` lines / `<10 KB` direct-read threshold.
- **Per-turn cumulative workspace read distribution (`188` turns):**

| Turn Cumulative Read Bucket | Turns | Share (Turns) | Avg Files / Turn | Volume Share | Routing Regime |
|---|---:|---:|---:|---:|---|
| `<5 KB` | 43 | 22.9% | 1.4 | 2.0% | Direct Trunk read |
| `5-10 KB` | 33 | 17.6% | 2.2 | 4.3% | Direct Trunk read |
| `10-20 KB` | 36 | 19.1% | 2.4 | 10.3% | Direct Trunk read |
| **Sweet Spot Total (`<20 KB`)** | **112** | **59.6%** | **<=2 small files** | **16.6% (`0.89 MB`)** | **Fast direct read** |
| `20-50 KB` | 42 | 22.3% | 4.8 | 25.2% | Pure-Navigator offload |
| `50-100 KB` | 22 | 11.7% | 7.5 | 27.1% | Pure-Navigator offload |
| `>100 KB` | 12 | 6.4% | 18.3 | 31.1% | Pure-Navigator offload |
| **Bloat Zone Total (`>=20 KB`)** | **76** | **40.4%** | **4.8-18.3** | **83.4% (`4.46 MB`)** | **Target 83.4% bloat source** |

### 7.3 Live Head-to-Head Pure-Navigator Benchmark (`S1`-`S3`, `Model="flash"` `gemini-4-hydrogen-tiered-high`) & `C1+` vs. `C2` Verdict

| Scenario | Pure-Navigator `research` (`flash`) | Absorbed -> Returned (Compression) | Coordinate Accuracy | FastKit-Direct / Unoffloaded Baseline |
|---|---|---|---|---|
| **`S1` Simple single-point** (`fastkit` `git:log` lookup, `80ee03f2`) | `7` steps, `28.0s`, maxCtx `22.5K` (`0 >200K`), `$0.0655` (`4` FastKit + `6` `read_file`) | `26.9 KB` (`21.5 KB` reads + `5.3 KB` FastKit) -> **`0.61 KB`** (**`44.0x`**) | **`3/3` (`100%`)** | FastKit-direct `batch_search` in Trunk: **`2.0s`**, `3.5 KB`, **`~$0.015`** (**`14x` faster, `4.4x` cheaper**) |
| **`S2` Medium cross-file** (`cogprism` code + `SKILL.md` + 3 ADRs + 2 tests, `d374649a`) | `8` steps, `46.0s`, maxCtx `86.4K` (`0 >200K`), `$0.2114` (`3` FastKit + `11` `read_file`) | `166.4 KB` (`150.3 KB` reads + `16.1 KB` FastKit) -> **`5.29 KB`** (**`31.4x`**) | **`4/4` (`100%`)** | Unoffloaded Trunk ingest `166 KB` into permanent `Neon` context (`~$0.65-$1.50+` retention cost) |
| **`S3` Heavy multi-long-doc** (`cogprism` `234 KB` Issue 13 + `spec.md` + 4 ADRs + 3 research docs, `aa9e6f1b`) | `10` steps, `74.0s`, maxCtx `220.4K` (`3 >200K`), `$0.4938` (`4` FastKit + `19` `read_file`) | `365.4 KB` (`336.8 KB` reads + `28.5 KB` FastKit) -> **`5.15 KB`** (**`70.9x`**) | **`4/4` (`100%`)** | Unoffloaded Trunk ingest `365 KB` into permanent `Neon` context (`~$2.50-$4.00` + compaction cascade) |

- **Combined live accuracy & speed:** **`11/11` (`100%`)** verified coordinate hits; zero prose summaries; `7-18x` faster and `50%-93%` cheaper than historical open-ended `research` runs (`p50 = 21` steps / `525s` / `$0.95`).
- **`C2` falsification (routing ALL Trunk FastKit calls through `research`):** Across `cogprism-2`'s `41` Trunk FastKit calls, total Trunk payload was only `74.4 KB` (`1.2%` corpus-wide), and `22/41` (`53.7%`) were tiny `0.5-1.2 KB` `git:`/`glob:` checks. Forcing those through `research` would add `~19 min` latency and `~$2.70` Flash spend just to avoid `74 KB`.
- **Adopted Decision (`C1+` in [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md)):** Keep instant FastKit (`batch_search`/`outline`) and direct reads of `<=2` small files (`<300` lines and `<10 KB`, or known exact line ranges) in `Trunk Session`; route multi-file (`>=3` unknown files) or large-file (`>=300` lines / `>=10 KB`) content location to `research` in **Pure Navigator** mode (destination -> `path:Lstart-Lend` + `<=10`-word label only, no prose summary), followed by targeted `read_file(StartLine, EndLine)` in `Trunk Session` with direct fallback if a coordinate misses.

### 7.4 Ticket 20 Right-Brain Step & Duration Sweet-Spot Calibration (`161` `v2.0.1` Dispatches)

| Step Bucket | `n` | Steps | Avg Dur (p90) | AvgCtx | MaxCtx | `>200K`% | `1x / 1k` | `2x / 1k` | `$/1k out` | Cold-Start% |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `1-5 st` | 9 | 45 | `0.9m` (`1.6m`) | `52.7K` | `127.2K` | `0.0%` | `$32.32` | `$32.32` | `$0.0275` | `25.0%` |
| **`6-10 st`** | **80** | **638** | **`1.7m` (`2.8m`)** | **`76.4K`** | **`186.9K`** | **`0.0%`** | **`$38.07`** | **`$38.07`** | **`$0.0205`** | **`13.3%`** |
| **`11-20 st`** | **51** | **730** | **`25.4m` (`19.1m`)** | **`109.4K`** | **`233.4K`** | **`6.3%`** | **`$40.90`** | **`$43.57`** | **`$0.0206`** | **`6.9%`** |
| **`21-30 st`** | **11** | **277** | **`27.2m` (`67.0m`)** | **`122.4K`** | **`240.9K`** | **`6.5%`** | **`$33.41`** | **`$35.45`** | **`$0.0220`** | **`4.8%`** |
| `31-45 st` | 3 | 127 | `148.6m` (`24.3m`) | `160.4K` | `307.9K` | `28.3%` | `$45.61` | `$58.78` | `$0.0371` | `2.1%` |
| `>45 st` | 7 | 540 | `82.5m` (`132.5m`) | `227.4K` | `502.1K` | `54.4%` | `$45.21` | `$77.93` | `$0.0359` | `1.2%` |

- **`>200K` crossing inflection (`17/161 = 10.6%` dispatches ever crossed `>200K`):** First crossing step `min=6`, `p25=11`, `p50=17`, `p75=30`, `max=44`; cumulative tool calls at crossing `min=20`, `p25=37`, `p50=55`, `p75=77`, `max=93`.
- **Critical `>30m` decomposition (`13` dispatches):** **`9/13`** (`67.0m-525.5m`, `11-49` steps, `avgCtx 56.1K-139.6K`) had **`0` `>200K` steps** -- they were legitimate long-running external ML/benchmark jobs waiting on compute; only **`4/13`** (`3a8d7acf`, `6a2c95cb`, `f69a32db`, `18b1a904`: `39.0m-132.5m`, `59-121` steps, `102-290` tools, `avgCtx 167.1K-291.8K`, `$34.32` combined `N-2x`) were active coding mega-waves.
- **Combined Dual-Brain P&L (`9` `v2.0.1` roots, Core Dual-Brain `$363.78` `1x` / `$584.75` `N-2x`):**
  - `Trunk Session` (Left Brain, [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md)): **`$267.83` (`73.6%` `1x`) / `$466.56` (`79.8%` `N-2x`)**, including `$198.73` in `>200K` `2x` premium across `8/9` roots (`201K-292K`).
  - `Execution Subagent` (Right Brain, [Ticket 20](../../.scratch/orchestrator-v1/issues/20-right-brain-mega-dispatch-tail-and-trunk-30m-ttl-breach.md)): `$95.95` (`26.4%` `1x`) / `$118.19` (`20.2%` `N-2x`), with only `$22.24` in `>200K` `2x` premium (`1/9` of Left Brain), concentrated in `L0-5`.
- **Real `Route 1` wakeup zero-cache curve (`n=136` wakeups across `7` `v2.0.1` sessions) & wave-boundary tax:** `<5m` `6.3%` (`7/111`), `5-10m` `11.1%` (`1/9`), `10-30m` `0.0%` (`0/5`: `10-20m` `0/4`, `20-30m` `0/1`), `>30m` `45.5%` (`5/11`). Each extra wave boundary still costs `~4` warm `Neon` steps plus `~8%` expected LRU jitter = `$0.31` `1x` / `$0.63` `N-2x` at `270K` Trunk (`$0.21` at `150K` Post-T19 Trunk). At the empirical median growth `g = 6,933` tok/step, splitting waves `<= 30-35` steps loses money (`-$0.25` to `-$0.65`); break-even only begins around `40-50` steps.
- **`K=2/3/4` counterfactual replay (`4` `L0-5` coding mega-waves: `59`/`91`/`117`/`121` steps, `$19.09` `1x` / `$34.32` `N-2x` actual):** `K=2` nets `+$4.08` `1x` / `+$12.69` `N-2x` (`+$4.87` / `+$15.63` Post-T19); optimal `K=3` nets `+$6.46` `1x` / `+$19.08` `N-2x` (`+$7.06` / `+$21.74` Post-T19; `+$3.75` / `+$13.66` under Pre-11-21 `50%` TTL stress); over-splitting to `K=4` degrades net savings (`+$5.18` / `+$16.67`; `+$6.37` / `+$21.62` Post-T19). Across the full `9`-root Core Dual-Brain corpus, the maximum theoretical ceiling from wave-slicing is only **`1.78%` (`1x`) / `3.26%` (`N-2x`)**.
- **Pre-FastKit vs. Post-FastKit natural resolution (`2026-11-25 13:58` cutoff):**
  - *Pre-FastKit (`70` dispatches, `1,357` steps):* `148.6K` avgCtx, `23.8%` `>200K` (`323` steps), `7` dispatches `>=45` steps, `max 121` steps (`4/4` coding mega-waves occurred here in `L0-5`).
  - *Post-FastKit (`91` dispatches, `1,000` steps):* **`106.4K` avgCtx**, **`7.1%` `>200K`** (`71` steps), only `1` dispatch `>=45` steps (`48` steps, `16.4m`), **`max 48` steps**, **`0` coding waves `>30m`**.
- **Closure (`wontfix` in [Ticket 20](../../.scratch/orchestrator-v1/issues/20-right-brain-mega-dispatch-tail-and-trunk-30m-ttl-breach.md)):** Closed `wontfix` with zero wave-slicing rules added to `SKILL.md` because wave wall-clock duration is volatile/unestimatable upfront, splitting cohesive tasks adds cross-wave precision-loss and rework risk that easily erases `1.78%` savings, and Post-FastKit mega-waves have naturally disappeared. Reopen bar: `>= 2` Post-FastKit active coding mega-waves `>60` steps with measurable `>200K` bloat.

### 7.5 Left-Brain (`Trunk`) Watermark Bucket Economics and Compaction Payback (`2,082` Steps, `21` Compactions)

Per-bucket telemetry across `7` clean `v2.0.1` `Trunk` sessions (`2,082` total steps):

| Trunk Watermark Bucket | Steps | Share | `1x / 1k` | `N-2x / 1k` | `$/1k out` (`1x` / `N-2x`) | `<5m` LRU% | Bucket Spend (`1x` / `2x`) |
|---|---:|---:|---:|---:|---|---:|---|
| `<100K` | 231 | 11.1% | `$69.78` | `$69.78` | `$0.0387` / `$0.0387` | `2.30%` | -- |
| `100-150K` | 205 | 9.8% | `$86.41` | `$86.41` | `$0.0334` / `$0.0334` | `1.69%` | -- |
| `150-180K` | 153 | 7.3% | `$97.07` | `$97.07` | `$0.0412` / `$0.0412` | `0.79%` | -- |
| `180-200K` | 117 | 5.6% | `$113.59` | `$113.59` | `$0.0452` / `$0.0452` | `3.81%` | -- |
| `200-250K` | 249 | 12.0% | `$104.26` | `$208.51` | `$0.0512` / `$0.1023` | `1.79%` | -- |
| `250-300K` | 241 | 11.6% | `$116.86` | `$233.72` | `$0.0525` / `$0.1050` | `1.48%` | -- |
| `300-400K` | 521 | 25.0% | `$139.31` | `$278.62` | `$0.0645` / `$0.1290` | `2.67%` | `$72.58` / `$145.16` |
| `>400K` | 365 | 17.5% | `$134.88` | `$269.75` | `$0.0699` / `$0.1398` | `0.93%` | `$49.23` / `$98.46` |

- **Measured `21` Trunk compactions:** Pre-checkpoint `mean 460.2K` (`348.4K-512.1K`), post-checkpoint `mean 31.3K` (`p50 30.6K`, `25.6K-36.1K`), direct LLM compaction cost `mean $0.306` `1x` / `$0.611` `N-2x`.
- **Events active on `200K` crossings:** `ROUTE3_SYS` `12`, `USER_INPUT` `11`, `ROUTE1_RB` `2`, `SWARM` `1`.
- **Analytical manual `/compact` payback (including `~$0.15` post-compact cold start + `SKILL.md` re-read):**
  - At `150K`: `26.3` steps (`1x`) / `59.1` steps (`2x`) -- too early.
  - At `180K`: `19.7` steps (`1x`) -- `1x`-priced compact right before the `200K` cliff.
  - At `200K`: `16.9` steps (`1x`) / **`5.3` steps (`N-2x`)**.
  - At `250K`: `12.4` steps (`1x`) / `7.2` steps (`N-2x`).
  - At `300K`: `9.9` steps (`1x`) / `6.1` steps (`N-2x`).
- **`2026-11-29` `flat1m` (`1x`) billing verification:** `antigravity-pulse` `compat/pricing.cjs` (`L147-149`, `usage-ui.cjs` `L166`) marks `Gemini 4 Neon`, `Gemini 4 Hydrogen`, and `Gemini 4 Carbon/Argon` as `flat1m` (uniform 1M pricing with no `>200K = 2x` step-up; `longAt: 200000` applied only to legacy `Gemini 2.5 Pro` and `Gemini 3.x Pro`), corroborated by local `quota-calibration-v1.json` + `.usage-index-v1.sqlite` (`gemini:weekly` with `47.8%` `>200K` spend and `60.6%` `>200K` tokens implied `$499-$538/pool` at flat `1x` vs `$420.53` prior, and `gemini:5h` with `22.1%` `>200K` implied `$107.5/pool` vs `$120.75` prior). Consequently, `N-2x` in Sections `1-7` serves strictly as a legacy/stress-test sensitivity lens, while real `flat1m` (`1x`) payback puts the manual `/compact` reminder sweet spot at `250K-300K` (`12.4-9.9` payback steps, targeting the `300K-512K` zone that accounts for `42.5%` of steps and `52%` / `$121.81` of real `flat1m` Trunk spend) rather than `180K`. The maintainer selected **`300K` (`300,000` tokens, `9.9` `flat1m` payback steps)** as the locked Exit 3 soft-reminder threshold in [Ticket 19](../../.scratch/orchestrator-v1/issues/19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md).
