# `v2.0.2` Live Production Telemetry and CogPrism Module 2 Trunk Read Redesign

> **Historical snapshot (2026-11-30, v2.0.2):** Chronological empirical record only; active contracts live in `skills/orchestrator/` and `docs/adr/`.

Empirical full-corpus production audit covering **`2026-11-13 10:13` to `2026-11-30 17:56` (UTC+8)** across **`1,180` valid local Antigravity conversation SQLite databases** (`37,725` deduplicated inference steps, `0` DB errors, `0` unpriced steps, `+0.000%` single-token alignment against `antigravity-pulse` `history-v1`), paired with the `v2.0.2` (`Ticket 19`) `Pure-Navigator` post-mortem, the maintainer lossless-precision analysis, the complete **CogPrism Module 2** bipolar funnel ledger (`run_id: orch-v202-trunk-read-offload-m2-20261130`, `verdict: RECOMMEND_B`), and ambient `FastKit v0.2.4` context.

> **Epistemic Tagging Legend:**
> - **`[Measured Production Telemetry]`**: Direct measurements from the `1,180`-DB corpus (`2026-11-13 10:13` to `2026-11-30 17:56` UTC+8) and `antigravity-pulse` calibration (`flat1m` 512K billing, `quota-calibration-v1.json`).
> - **`[CogPrism Module 2 Q2 Verified]`**: Direct read-only transcript/codebase probe findings verified in `<ArtifactDir>/scratch/cogprism_orch_v202_m2_20261130.json` (`319` `read_file` calls = `3,297.4 KB` raw GENERIC across all `5` `v2.0.2` Trunk transcripts; baseline contract/unit test suite passing).
> - **`[PROJECTED]`**: Analytical cost, latency, or payload projection derived from measured bucket weights prior to runtime deployment.
> - **`[UNPROBED]`**: Runtime behavioral or failure-rate property explicitly left unverified statically prior to live production release.

---

## 1. Full-Corpus Stratified Live Telemetry (`512K flat1m`) `[Measured Production Telemetry]`

### 1.1 Five Corpus Hygiene & Version-Stratification Rules

To guarantee that telemetry reflects the actual runtime version executed per step (rather than noisy disk timestamps or forked history prefixes), five stratification rules were applied before aggregation:

1. **Deduplicate `739` Shared Fork Prefix Steps (`responseId` exact matching):** Four forked conversations shared prefix steps with their parent roots: `5c03c8fc` (`L0-3` side branch) duplicated all `352` steps of `L0-3` (`d1e362b3`), leaving `30` independent steps; `8a0a496b` (`Orchestrator-3`) and `ad6f98f5` (`Fastkit-2`) each duplicated all `30` steps of `1fb103ea`; and `fb046a9c` (`331` steps, unregistered in `conversation_summaries.db`) duplicated `327` steps of `cogprism-2` (`9621ad41`), leaving `4` independent steps. Excluding the analysis session (`85b3a806`), the full corpus totals **`37,725` unique inference steps** (`100%` additive, `0` unclassified).
2. **Split `orchestrator v2.0.2` by Exact `SKILL.md` Reload Step (Not File-Sync Time `13:43:57`):** Long-lived sessions continued executing `v2.0.1` instructions until they actually loaded the `v2.0.2` [SKILL.md](../../../skills/orchestrator/SKILL.md) into context:
   - `L0-5` (`4980f614`): `step >= 1602` (`2026-11-29 16:24:58`)
   - `Cogprism-3` (`b288e302`): `step >= 463` (`2026-11-29 15:46:05`)
   - `Engineering Kit-1` (`2f4c73af`): Turn-0 pure `v2.0.2` + `FastKit v0.2.4` (`2026-11-29 17:57:51`)
   - `Fastkit-2` (`ad6f98f5`): `step >= 365` (`17:55:58`)
   - `Orchestrator-3` (`8a0a496b`): `step >= 349` (`13:18:05`)
   - `Troubleshooting` (`07772826`): never reloaded `SKILL.md` after `2026-11-26`; its `11-29..30` steps remain strictly `Custom_v201_Clean`.
3. **Split `FastKit v0.2.4` by Stdio MCP Restart Time (`2026-11-29 17:54:37`, Not Sync Time `14:13:28`):** Although `fastkit.py` `v0.2.4` synced at `14:13:28`, running Stdio MCP processes stayed on in-memory `v0.2.3` for `3h 41m` (`14:13-17:54`), generating `14+` legacy flag errors (`git:log invalid argument: --oneline`, `git:status takes no arguments`). After the `17:54:37` host restart, `100%` of `--oneline` and `-s/--short/-sb/-bs` calls succeeded silently over the following `24h`.
4. **Strict `512K flat1m` Billing (Zero `>200K 2x` Step-Up) & `L0-1` Model Mapping Fix:** Per `antigravity-pulse` `compat/pricing.cjs:L147-L149`, `Gemini 4 Neon` (`$3/$0.15/$15`), `Hydrogen` (`$1.50/$0.075/$7.50`), `Carbon` (`$2/$0.10/$10` intro prior to `2026-12-01`, `$4/$0.20/$20` afterward), and `Opus 5.5` (`$4/$0.20/$5/$20`) are uniform `flat1m` across the `512K` window. Local `2026-11-30` `quota-calibration-v1.json` confirms `gemini:weekly` `priorFullUsd = $505.70` vs `priorBaseFullUsd = $486.17` (`<4%` variance), verifying zero `>200K 2x` cliff. Early `L0-1` steps labeled `Gemini Flash` (`m19 = gemini-flash-worker-agy`, `2,381` steps) are mapped to `Hydrogen`, and `L0-2` final tail `156` steps (`step >= 4152`) are split into `Custom_v1x`.
5. **Orthogonal Role Isolation:** Automated `cogprism-worker` sessions (`470` workers, `9,224` steps) are isolated from human engineering trees, and orthogonal `/swarm` / `egm-*` reviewers are separated from **`Core` Dual-Brain (`Trunk Session + Execution Subagent + Research`)** for symmetric architecture comparison against Official Native.

### 1.2 Full-Corpus Cohort Summary (`37,725` Deduplicated Steps, Strict `512K flat1m`)

> **Three Cost Lenses (all `512K flat1m`):**
> - **`Act/1k`**: Actual list pricing (includes Official `Carbon` pre-`12/01` `$2` intro price).
> - **`N1x/1k`**: Architecture-normalized price (repricing Official `Carbon` at `Neon` `$3/$0.15/$15` rates to isolate architecture efficiency from promo pricing).
> - **`Sub3/1k`**: Subscription quota weight (`Carbon 3x` pool burn, matching Antigravity `5h`/weekly quota consumption).

| Cohort | Steps | Compactions | Freeze/1k | Cache Hit | AvgCtx | >300K% | `Act/1k` | `N1x/1k` | `Sub3/1k` | `N1x/1k Out` | Out/Step |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`Official_Native` (Full Tree)** | 12,609 | 251 | `26.1m` | 89.41% | 193.1K | 19.9% | `$62.17` | `$71.81` | `$100.73` | `$0.0421` | 1,704 |
| **`Custom_v1x` (`v1.0-1.2`)** | 6,081 | 31 | `5.2m` | 92.78% | 214.6K | 27.6% | `$73.77` | `$75.45` | `$80.47` | `$0.0476` | 1,584 |
| **`Custom_v201_Clean` (incl. `/swarm`)** | 7,058 | 47 | `11.8m` | 91.74% | 179.2K | 20.7% | `$87.01` | `$89.02` | `$95.05` | `$0.0416` | 2,141 |
| `Custom_v201_UpgradeTail` | 932 | 10 | `19.4m` | 91.60% | 173.0K | 17.4% | `$76.95` | `$78.59` | `$83.51` | `$0.0459` | 1,711 |
| **`Custom_v202_Active` (Latest)** | **1,378** | **8** | **`10.9m`** | **94.61%** | **176.6K** | **16.0%** | **`$61.29`** | **`$61.29`** | **`$61.29`** | **`$0.0327`** | **1,877** |
| `Meta_Analysis` | 94 | 1 | `0.0m` | 94.28% | 166.5K | 6.4% | `$66.05` | `$66.05` | `$66.05` | `$0.0254` | 2,604 |
| `Standalone_Human` (single / Swarm) | 349 | 2 | `8.3m` | 90.12% | 154.8K | 17.5% | `$98.86` | `$100.60` | `$105.81` | `$0.0439` | 2,289 |
| `Cogprism_Workers` (`470` Workers) | 9,224 | 31 | `2.4m` | 93.03% | 179.3K | 17.3% | `$59.81` | `$59.81` | `$59.81` | `$0.0276` | 2,170 |

### 1.3 Core Dual-Brain vs. Official Native Symmetric Comparison (`Core` Slice)

Excluding orthogonal `/swarm` and `egm-*` sessions, `Core` compares `Trunk + Execution Subagent + Research` directly against Official Native `Core`:

| Core Slice | Steps | Compactions | Freeze/1k | Cache Hit | AvgCtx | >300K% | `Act/1k` | `N1x/1k` | `Sub3/1k` | `N1x/1k Out` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`Official_Native` Core** (`70%` `L0-1` `256K`) | 10,475 | 159 | `17.9m` | 90.19% | 194.2K | 19.4% | `$60.28` | `$71.23` | `$104.07` | `$0.0443` |
| `- Official Main Thread` (`Carbon`+`Hydrogen`) | 5,221 | 78 | `19.1m` | **86.89%** | 213.6K | 24.1% | `$80.65` | `$101.02` | `$162.13` | `$0.0608` |
| **`Custom_v1x` Core** (stateful `Execution Subagent`) | 4,475 | 24 | `4.9m` | 93.21% | 242.6K | 33.9% | `$75.97` | `$75.97` | `$75.97` | `$0.0510` |
| `- v1.x Trunk Session / Execution Subagent` | 1,537 / 2,804 | 11 / **13** | -- | 91.6% / 94.3% | 271.7K / 230.7K | 43.5% / 29.9% | `$133.51` / `$46.08` | -- | -- | `$0.0767` / `$0.0340` |
| **`Custom_v201_Clean` Core** | 4,752 | 29 | `11.0m` | 92.99% | 199.9K | 25.5% | `$80.02` | `$80.02` | `$80.02` | `$0.0406` |
| `- v2.0.1 Trunk Session / Execution Subagent` | 2,389 / 2,257 | 27 / **0** | `20.7m` / `0m` | 94.4% / 90.1% | 268.2K / **127.4K** | 43.4% / 6.6% | `$115.15` / `$40.59` | -- | -- | `$0.0537` / `$0.0232` |
| **`Custom_v202_Active` Core (Latest)** | **1,378** | **8** | **`10.9m`** | **94.61%** | **176.6K** | **16.0%** | **`$61.29`** | **`$61.29`** | **`$61.29`** | **`$0.0327`** |
| `- v2.0.2 Trunk Session` | 610 | 8 | `24.7m` | **96.70%** | **251.7K** | **36.1%** | **`$92.26`** | `$92.26` | `$92.26` | **`$0.0448`** |
| `- v2.0.2 Execution Subagent` (`50` dispatches) | 732 | **0** | **`0.0m`** | **91.28%** | **118.8K** | **0.0%** | **`$36.80`** | `$36.80` | `$36.80` | **`$0.0210`** |
| `- v2.0.2 research` (`L0-5` `code-review`) | 36 | 0 | `0.0m` | 83.71% | 78.1K | 0.0% | `$34.31` | `$34.31` | `$34.31` | `$0.0249` |

### 1.4 Same-Codebase `GUIHENG-L0` Longitudinal Comparison (`512K` Ceiling)

Removing cross-project complexity differences and `L0-1`'s `256K` subagent cap, `L0-2` (`Official 512K`) vs `L0-5` (`v2.0.2 + FastKit v0.2.4`) run on the exact same `GUIHENG-L0` repository and `512K` context ceiling:

| `GUIHENG-L0` Stage | Steps | Compactions | Cache Hit | AvgCtx | >300K% | `Act/1k` | `N1x/1k` | `Sub3/1k` | `N1x/1k Out` | Retries/1k |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `L0-1` (Official `256K` Core, ref) | 7,054 | 130 | 91.41% | 163.2K | 8.6% | `$47.69` | `$55.34` | `$78.28` | `$0.0370` | 0.00 |
| **`L0-2` (Official `512K` Full Tree)** | **3,531** | **61** | **89.24%** | **263.6K** | **43.3%** | **`$80.98`** | **`$92.29`** | **`$126.24`** | **`$0.0527`** | **3.96** |
| **`L0-2` (Official `512K` Core Baseline)** | **2,628** | **24** | **90.00%** | **271.7K** | **45.1%** | **`$82.84`** | **`$98.05`** | **`$143.66`** | **`$0.0545`** | **4.57** |
| `L0-3` (`v1.0.0` Core) | 1,041 | 5 | 90.45% | 241.1K | 33.5% | `$89.74` | `$89.74` | `$89.74` | `$0.0638` | 0.00 |
| `L0-4a` (`v1.1.1` Core, high RB share) | 1,919 | 14 | 94.73% | 261.4K | 39.9% | `$61.84` | `$61.84` | `$61.84` | `$0.0424` | 0.00 |
| `L0-5` `v2.0.1` Core | 1,252 | 6 (`RB=0`) | 92.65% | 208.1K | 25.6% | `$70.45` | `$70.45` | `$70.45` | `$0.0422` | 1.60 |
| **`L0-5` `v2.0.2 + FK v0.2.4` Core** | **428** | **2 (`RB=0`)** | **93.80%** | **161.9K** | **12.9%** | **`$56.52`** (`-31.8%`) | **`$56.52`** (`-42.4%`) | **`$56.52`** (`-60.7%`) | **`$0.0329`** (`-39.6%`) | **0.00** |

### 1.5 Three-Part Cost Anatomy per `1,000` Steps & Switch Physics (`512K flat1m`)

| Cost Component per `1,000` Steps (`512K flat1m`) | Official `512K` Core (`L0-2`) | `v2.0.2` Same-Repo (`L0-5`) | `v2.0.2` Full Core | Delta vs Official `L0-2` |
|---|---:|---:|---:|---|
| **Total (`N1x/1k` architecture-normalized)** | **`$98.05`** | **`$56.52`** | **`$61.29`** | **`-37% to -42%`** (`-26% to -32%` even vs `$2` Carbon promo) |
| **Subscription Quota (`Sub3/1k`)** | **`$143.66`** | **`$56.52`** | **`$61.29`** | **`-57% to -61%`** (`2.3x-2.5x` more steps per pool) |
| `- Uncached Cold Input` | **`$58.34`** (`59.5%`) | **`$20.58`** | **`$19.77`** | **`-65% to -66%`** (primary source of savings) |
| `- Cached Context Read` | `$22.96` (`23.4%`) | `$17.63` | `$20.61` | `-10% to -23%` |
| `- Output Generation` | `$16.75` (`17.1%`) | `$18.31` | `$20.91` | Higher useful output; unit output cost `-40%` (`$0.0545 -> $0.0327/1k out`) |
| **Zero-Cache Full Recomputation Loss** | **`$39.40`** (Main thread **`$64.64`**) | **`$7.10`** | **`$5.34`** | **`-82% to -86%`** (`-87.5%` on main thread) |
| **Main Thread KV-Cache Hit Rate** | **`86.56%`** (`Carbon` `84.2%`) | **`95.80%`** | **`96.70%`** | **`+9.2 to +10.1 pp`** (miss rate cut `13.4% -> 3.3%`) |

- **Official Structural Switch Physics (`n = 308` Intra-Thread Model Switches):**
  - `EXEC -> PLAN` (`Hydrogen -> Carbon`, `n = 154`): **`72.1%` zero-cache miss** (`76.1%` even when gap `<180s`), mean cold prefill `195.5K`, mean TTFT **`21.88s`** (`p50 15.92s`, `p90 36.90s`), dragging `L0-2` main-thread `Carbon` cache hit down to `84.2%`.
  - `PLAN -> EXEC` (`Carbon -> Hydrogen`, `n = 154`): **`64.9%` zero-cache miss** (`59.7%` at `<180s`), mean cold prefill `151.7K`, mean TTFT **`8.34s`**.
  - Total Official single plan-execute round-trip TTFT overhead: **`30.22s` mean (`22.87s` p50)**, plus `21` stream anomalies corpus-wide including **`6` five-minute timeouts**.
- **`v2.0.2` Isolation & Dispatch Overhead (`0` Five-Minute Timeouts Across `8,436` `v2.0.1 + v2.0.2` Steps):**
  - `Trunk` stays on a single `Neon` bucket (`96.70%` cache hit; TTFT `p50 6.66s`, E2E TPS `77.7` vs Official `Carbon` TTFT `p50 11.08s` / `p90 30.00s` / E2E TPS `43.9`).
  - Each `SPAWN_NEW` `Execution Subagent` starts with only `24.8K` cold prefill (`~$0.037/spawn`), and total handoff latency is **`~8.5s` p50 / `~11.1s` mean** (`sync` `1.89s` + `bind` `1.91s` + `spawn` `1.55s` + Step-1 TTFT `3.13s`), **`~2.7x` faster** than Official switching, with `~3.8s` Windows PowerShell `sync+bind` baseline overhead.
- **Important Server TTL Confounder (`11-29..30` Cache Retention Stabilization):**
  - Corpus-wide idle-gap zero-cache rates on consecutive same-model steps improved substantially on `11-29..30`:
    - `11-13..11-20`: `5-10m` zero-cache **`49.7%`**, `10-30m` **`62.4%`**.
    - `11-21..11-28`: `5-10m` zero-cache **`8.1%`**, `10-30m` **`21.0%`**.
    - **`11-29..11-30`**: `1-5m` zero-cache **`1.9%`** (`95.1%` hit), `5-10m` **`6.5%`** (`93.0%` hit), `10-30m` **`4.1%`** (`94.2%` hit).
  - Therefore, the `Trunk` cost drop from `$115.15 -> $92.26/1k` (`-19.9%`) reflects **both** engineering improvements (sliced reads, lower `>300K%`, `0` retries) **and** the `11-29..30` server TTL tailwind (`94.4% -> 96.7%` cache hit); it must not be attributed `100%` to `v2.0.2` prompt changes. Even subtracting this tailwind, cross-model cache-busting immunity on `<3m` switches accounts for the structural bulk of `v2.0.2` savings over Official Native.

### 1.6 `Execution Subagent` Health Across `234` Stateless Dispatches (`50` in `v2.0.2`)

Across **`234` cumulative stateless `Always-New` dispatches (`3,331` steps)**, `Execution Subagent` experienced **`0` compactions**. In the **`50` `v2.0.2` dispatches (`732` steps)**:
- `boot_read_ok = 50/50 (100%)` ([execution-protocol.md](../../../skills/orchestrator/references/execution-protocol.md) read at startup)
- `report_ok = 50/50 (100%)` (5-part `<report>` return)
- `compactions = 0` (`0.0m` freeze/1k), micro-dispatches (`<=3` steps) `= 0/50 (0%)`
- Steps per dispatch: `p50 = 12`, `p90 = 27`, **`max = 32`**
- Context & unit cost: `118.8K` avgCtx, **`0.0% >300K`**, `$36.80/1k` steps, **`$0.0210/1k out`**.
- Pure Turn-0 `v2.0.2` reference session **`Engineering Kit-1` (`2f4c73af`)**: `119.6K` Core avgCtx (`Trunk Session` `169.6K` with `0.0% >300K`; `Execution Subagent` `60.7K`), `$57.35/1k` steps, `$0.0332/1k out`.
- `Post-FastKit` telemetry records zero `>60`-step coding mega-waves, confirming Historical Ticket `20` `Status: wontfix` remains valid.

---

## 2. `v2.0.2` Trunk Residual Bloat & `Pure-Navigator` Post-Mortem `[Measured Production Telemetry]`

With `Execution Subagent` already operating near its physical ceiling, **`100%` of remaining inefficiency resides in `Trunk Session`** (`610` `v2.0.2` steps, `251.7K` avgCtx, `36.1% >300K`, `8` compactions = `24.7m` freeze/1k or `~15.1 min` total / `~1.9 min` each).

### 2.1 `D-07` Success vs. `Pure-Navigator` `0/610` Trigger Failure

1. **`D-07` (`investigate-before-sync`) Succeeded Decisively:** Comparing `101` `sync` calls across `5` `v2.0.1` sessions (`cogprism-2`, `L0-5`, `Cogprism-3`, `Fastkit-2`, `Orch-3`) against `46` `sync` calls in `v2.0.2` (`L0-5`, `Cogprism-3`, `EngKit-1`):
   - Duplicate `sync` rate dropped **`-72%`** (`8/101 = 7.9%` -> `1/46 = 2.2%`).
   - Post-`sync` stray `read_file` calls dropped **`-94.5%`** (`80/101 = 0.79/sync` -> `2/46 = 0.04/sync`).
   - In `Cogprism-3` (`v2.0.1 -> v2.0.2`), `Trunk` `read_file` frequency dropped `-44.9%` (`778 -> 429/1k`), sliced-read ratio rose **`50.5% -> 78.5%`**, `>=10KB` full-file reads fell `-79%` (`252 -> 52/1k`), `read_file` volume halved **`-55.2%`** (`10.82 -> 4.85 MB/1k`), and `Trunk` avgCtx fell `308.2K -> 266.1K`.
2. **Spontaneous `Ticket 19` `Pure-Navigator` Triggers = `0 / 610`:** Manual inspection of `transcript_full.jsonl` confirmed that the `4` `research` spawns in `L0-5` `v2.0.2` (`39216f1d`, `622886b3`, `32444966`, `90a196eb`; `65x-97x` compression, `68-98s`, `78.1K` avgCtx) were **all** triggered by the `code-review` skill (`Standards / Spec Review`), never by [SKILL.md](../../../skills/orchestrator/SKILL.md#L52) `Pure-Navigator` guidance; `Cogprism-3` (`358` Trunk steps) and `EngKit-1` (`53` Trunk steps) spawned `0` `research` subagents.
3. **Minor Zero-Cache Event Breakdown in `v2.0.2` Trunk (`16` events across `610` steps = `$4.92`, `5.8%` of `$84.46` `v2.0.2` spend):**
   - `9` normal post-compaction `~30K` / session-cold starts: `$0.79`.
   - `2` overnight/away idle breaks (`97m` and `10h` at `272K-294K`): `$1.70` (mitigable via manual `/compact` before stepping away).
   - `5` short-gap (`1-11m`) server LRU evictions: `$2.43` (`2.9%` of spend).

### 2.2 Forensic Breakdown of the `3.09 MB` (`321` Calls) `Trunk` `read_file` Load & `11` Monster Turns

- **Concentration in `11` Monster Turns (`90-217 KB` per turn):** Across `v2.0.2` `Trunk`, `11` heavy turns (`8-22` `read_file` calls spanning `5-15` files each) consumed **`1.48 MB` (`48%` of all `Trunk` `read_file` bytes)**.
- **FastKit Escape Hatch:** Most monster turns already ran `FastKit` `batch_search` first (e.g., `EngKit-1`: `10` `batch_search` -> `22` `read_file` / `14` files = `146 KB`; `Cogprism-3`: `3` `batch_search` -> `5` chunks of `prism_chamber.py` + `4` doc chunks = `190 KB`; `L0-5`: `5` `batch_search` -> `17` `read_file` / `15` files = `96 KB`). Because `SKILL.md:L52` exempted `already-localized line slices` and `CUT-02` removed numeric thresholds, `Neon` treated `1.28s` `FastKit` search hits as "already localized" and read `10-20` slices directly into `Trunk` rather than waiting `45-75s` for `research`.
- **Compaction-Snowball + Multi-Chunk Amplification:** Across the `3.09 MB` load, **`PostCompaction_ReRead` (`29.7%` = `941 KB`)** and **`SameEpoch_MultiChunk_Walk` (`24.5%` = `776 KB`)** totaled **`54.2%`**, driving `2-3` `~150 KB` turns straight into `~460K` compaction freezes (`~2m` each) followed by immediate post-`CHECKPOINT` re-reads.

### 2.3 Maintainer Lossless-Precision Analysis & Tradeoffs

During post-telemetry review, the maintainer raised the core lossless-precision constraint (`Orchestrator-3` baseline): preventing `~460K` compaction snowballs matters more for SNR and UX than `flat1m` cache pennies, yet letting `research` (`flash`) return *any* summary risks losing accuracy unless `Trunk` uses it only to exclude irrelevant noise while reading original text for real decisions and falling back to full reads when uncertain. Evaluating this against `v2.0.2` data exposed three critical tradeoffs:

1. **Silent-Omission Trap ("Unknown Unknowns"):** A full-read fallback only protects *known unknowns* (when `Trunk` realizes a clue is missing). If `research` (`flash`) writes a seemingly neutral 1-line cue (`"helper config parsing and defaults"`), `Trunk` may exclude a hidden side-effect or contract constraint unread and never trigger fallback. Conversely, refusing to exclude anything forces `Trunk` to re-read every coordinate (`~150 KB`) after waiting `~60s` for `research`.
2. **Single-Large-File Determinism (`outline` vs. `research`):** In [08-ticket19-pre-implementation-cogprism-audit.md](08-ticket19-pre-implementation-cogprism-audit.md#L87), `128/128` (`100%`) of `>=10KB` workspace full reads were `.py/.md/.json/.toml`--all natively supported by deterministic `outline` (`~1.2s`, `$0` LLM cost, `0%` symbol/heading omission) rather than a `45-75s` LLM navigator. Yet in `v2.0.2` interactive steps, `outline` was called only `4` times (`0` times in `L0-5`), while `Trunk` sequentially chunk-read `prism_chamber.py`, `layout.py`, and `spec.md`.
3. **Time-for-Time Threshold Mismatch:** Across `610` `v2.0.2` `Trunk` steps, `8` compactions froze execution for **`15.1 min`** total (`~1.9m` each), while each `flash` `research` spawn costs **`45-75s`**. Routing all `>=20 KB` read turns (`37` turns) to `research` would add **`~34 min`** of wait to save `~8-10 min` of compaction freeze (`+24 min` net slowdown).

To resolve whether an in-frame `Pure-Navigator` upgrade (`OP-5`), an out-of-frame zero-subagent-tax redesign (`OP-4`), or `H0` status quo / dead-rule pruning (`OP-3`) wins under strict lossless and latency constraints, the maintainer authorized a **CogPrism Module 2** run (`full flash + q2=true`, zero workspace edits).

---

## 3. Complete CogPrism Module 2 Bipolar Funnel Ledger (`RECOMMEND_B`) `[CogPrism Module 2 Q2 Verified]`

Verbatim-grounded from `<ArtifactDir>/scratch/cogprism_orch_v202_m2_20261130.json`.

- **Run Metadata:** `run_id = orch-v202-trunk-read-offload-m2-20261130` | `mode = MODULE_2_SINGLE_PASS_BIPOLAR_FUNNEL` | `status = SCREENED` | **`verdict = RECOMMEND_B`** | `q2 = true` | `models = {"op2": "flash", "op3": "flash", "op4": "flash", "op5": "flash", "screen": "flash"}` | `coord_index = 64 files, 0 skipped` | `attempts = 1` across all `5` workers | `timing_sec = {"beat1": 398.77, "beat2": 244.77, "beat3": 237.07, "total": 880.75}` (`0` target repository writes).

### 3.1 Immutable Frame `(G_0, X_0)`

- **Normative Rulers (`G_0`):**
  - **`G_0(a)` Lossless Precision Boundary:** No subjective abstractive summaries may replace decision-critical primary text; guard strictly against silent omission ("unknown unknowns").
  - **`G_0(b)` `512K flat1m` SNR & Net UX Latency:** Primary objective is improving `Trunk` signal-to-noise ratio and breaking the `~460K` compaction/re-read snowball without regressing net interactive wall-clock latency.
  - **`G_0(c)` Inherited ADR & Contract Invariants:** Preserve [ADR-0001](../../../docs/adr/0001-unified-subagent-report-return-into-plan-review.md), [ADR-0002](../../../docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md), [ADR-0004](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md), [ADR-0006](../../../docs/adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md) (no lifecycle hooks, no workflow carriers, no rigid heuristic caps), [ADR-0007](../../../docs/adr/0007-session-bound-command-ownership.md) (single-call synchronous `<10s` `Trunk` command ownership), standalone zero-FastKit packaging ([plugin.json](../../../plugin.json), `CUT-02`), and `sync_memory.py` `CUT-01` purity ([tests/test_package_contracts.py](../../../tests/test_package_contracts.py#L540-L594)).
- **Audited Artifact & Telemetry Boundary (`X_0`):** Live [SKILL.md](../../../skills/orchestrator/SKILL.md) (`15,410 B`, `71` lines), [harnesses.md](../../../skills/orchestrator/references/harnesses.md) (`10,770 B`, `104` lines), [execution-protocol.md](../../../skills/orchestrator/references/execution-protocol.md), [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py), [tests/test_package_contracts.py](../../../tests/test_package_contracts.py), and all `5` `v2.0.2` `Trunk` transcripts (`4980f614 >= 1602`, `b288e302 >= 463`, `2f4c73af >= 0`, `8a0a496b >= 349`, `ad6f98f5 >= 365`; `Q2` probe counted `612` `PLANNER_RESPONSE` / `610` `X_0` steps, `319` `read_file` calls = `3,297.4 KB` raw GENERIC, `54` `invoke_subagent` calls, baseline tests passing in `10.548s`).

### 3.2 `Proposal A` (`A_inframe`) vs. `Proposal B` (`B_reframe`) vs. `H0` Comparison

| Axis | `Proposal A` (`A_inframe`, `OP-5`) | `Proposal B` (`B_reframe`, `OP-4` — Pre-Trim) | `H0` / `H0-pruned` (`OP-3`) |
|---|---|---|---|
| **Core Thesis** | Split `Pure-Navigator` into Lane 1 (`~1-2s` structural index / single-call extraction for `1-2` known files/logs) vs Lane 2 (`research` for `>=3`-file fanouts, multi-hop discovery, post-compaction multi-file re-orientation); close post-search `"already-localized"` bypass; return unfiltered 3-field manifest (`path:Lstart-Lend`, 1-line objective extractive hint, `[DIRECT]\|[CALLER/DEP]\|[INDIRECT]`). | Delete dead `0/610` `Pure-Navigator` mandate while keeping `D-07`; attack structural read drivers at `0s` subagent tax via (1) interface-level `<plan>` boundary (`L54`), (2) `ADR-0007` synchronous `py -3 -B -c` JSON/log projection (`<0.5s`), (3) `SKILL.md` slimming (`15.4 KB -> 8-9 KB`) + `harnesses.md` Q&A restriction + post-compaction delta discipline, and (4) `CUT-02`-compliant index/slice-first walk restraint. | `Pure H0`: keep `v2.0.2` untouched (`~1.2-1.4 KB` dead `Pure-Navigator` prose remains). `H0-pruned`: delete dead `Pure-Navigator` prose only while preserving `D-07` and `ADR-0004` optional read-only subagents. |
| **Net Latency (`G_0(b)`)** | **Breached (`FATAL_PREMISE A1`):** Routing `26-31` `>=3`-file turns through `46-74s` `research` spawns adds `~15-38 min` blocking wait, exceeding all `8` `v2.0.2` compaction freezes (`~15.1 min`). | **`0s` Subagent Tax:** Synchronous JSON/log projection (`<0.5s`) and `outline`/slice-first add zero subagent wait (`~15x-50x` faster than `46KB` `read_file` pagination). | `0s` new subagent tax, but leaves `62-69%` of addressable non-subagent bloat (`Logs_Artifacts_AuditJSON`, `SameEpoch_MultiChunk_Walk`, `PostCompaction_ReRead`) untouched. |
| **Lossless Precision (`G_0(a)`)** | **Breached (`FATAL_PREMISE A2`):** Granting `Trunk` exclusion authority via `flash`-assigned `[INDIRECT]` tags re-introduces silent omission ("unknown unknowns") or bloats return payloads above `S2/S3`'s `5.15-5.29 KB` baseline. | **Verbatim on Surviving Core (`100%`), Hazard in `Pillar 1` (`B2`):** Dropping `Pillar 1` (`L54` `"that must not guess"`) removes Trigger `#2/#3/#4` hand-back risk; hardening `Pillar 2` key-first inspection + slice fallback preserves `G_0(a)`. | `100%` verbatim (`G_0(a)` intact), at cost of higher compaction churn (`8` freezes / `15.1 min`). |
| **`Screen` Ranking** | **Rejected (`3rd`):** Ranked **below** both `Trimmed Proposal B` and `H0-pruned`. | **Winner once trimmed (`1st` -> `Trimmed Proposal B`)** after dropping `Pillar 1`, `Pillar 3` `8-9 KB` halving, and `B-CUT-3`, and hardening `Pillar 2`. | **Runner-up (`2nd`):** `H0-pruned` beats `Proposal A` and un-trimmed `Proposal B`, loses to `Trimmed Proposal B`. |

### 3.3 Verified `Q2` Findings on `Proposal A` and `Proposal B`

- **`verified_findings_on_A` (`Screen`):**
  1. Confirmed `0/612` `PLANNER_RESPONSE` (`0/610` `X_0`) spontaneous `Pure-Navigator` `research` spawns across all `5` `v2.0.2` sessions (`L0-5`'s `4` `research` spawns were `code-review`; `0` in `Cogprism-3`, `EngKit-1`, `Orch-3`, `Fastkit-2`), while `batch_search` ran `73` times and `outline` ran `3` times (`Cogprism-3 = 3`, others `= 0`).
  2. Confirmed `7-8` of `11` monster turns (`>=90 KB`) already ran `1-10` `batch_search` calls in-turn before parallel `read_file` calls (e.g., `EngKit-1@0..41`: `10` `batch_search` -> `22` `read_file` / `22` unique files = `145.9 KB`; `L0-5@1774..1814`: `5` `batch_search` -> `17` `read_file` / `15` unique files = `96.4 KB`).
  3. **`FATAL_PREMISE` (`OP-2 A1` / `G_0(b)` breach):** `Q2` counted `29` turns `>=3` unique files (`2,326.6 KB` raw GENERIC; `26` turns `>=3` files & `>=20 KB` = `2,280.4 KB`). Routing these via `S2/S3`-measured `46.0-74.0s` `research` spawns ([07-v2-live-production-telemetry-and-l0-5-validation.md](07-v2-live-production-telemetry-and-l0-5-validation.md#L257-L258)) adds `~15-35 min` blocking wait--exceeding the `~15.1 min` freeze of all `8` `v2.0.2` compactions--and adds pure latency/Flash spend on `NO_SPAWN` verbatim synthesis turns (`Cogprism-3@1224` `190.1 KB`, `EngKit-1@0` `145.9 KB`).
  4. **`FATAL_PREMISE` (`OP-2 A2` / `G_0(a)` risk):** Unfiltered 3-field candidate manifest with `flash`-assigned `[DIRECT]|[CALLER/DEP]|[INDIRECT]` tags creates silent-omission ("unknown unknowns") risk on subtle couplings or payload bloat above `S2/S3`'s `5.15-5.29 KB` baseline.
  5. Verified baseline suite passes in `10.548s` (`PYTHONDONTWRITEBYTECODE=1 py -3 -B -m unittest discover -s tests -t . -v`), with `SKILL.md` (`15,410 B`, `71L`) locked by [tests/test_package_contracts.py](../../../tests/test_package_contracts.py#L540-L594) against `fastkit`, `batch_search`, `outline`, `300 lines`, and `10 kb`.
- **`verified_findings_on_B` (`Screen`):**
  1. **`52.6%` `NO_SPAWN` Read Floor & `19.1%` (`643.8 KB`) Machine-Dump Target:** `Q2` measured `52.6%` (`1,777.4 KB` raw GENERIC / `152` calls across `129` `no_exec_spawn` turns; `7/11` monster turns) of `v2.0.2` `read_file` bytes occur on `NO_SPAWN` turns, and `.json`/`.jsonl`/`output.txt` reads total **`36` calls / `643.8 KB` raw (`19.1%`)** (`28` `.json` = `421.7 KB`, `3` `.jsonl` = `85.8 KB`, `5` `output.txt` = `136.2 KB`), directly addressable by `ADR-0007` synchronous (`<10s`, `WaitMsBeforeAsync <= 10000 ms` per [harnesses.md](../../../skills/orchestrator/references/harnesses.md#L20-L21)) `py -3 -B -c` projections.
  2. **`FATAL_PREMISE` in `Pillar 3` (`OP-2 B1` / `OP-3 B-CUT-1`):** `Q2` falsified `B`'s `316.4 KB / 28 calls` `Protocol_Rules` attribution and `15.4 KB -> 8-9 KB` slimming plan: **`20/28` `SKILL.md` reads (`196.7 KB`) were third-party/other plugins' `SKILL.md` files**, while only **`8/28` (`127.3 KB` raw; `6` protocol loads + `2` workspace source reads at `EngKit-1@23` and `Orch-3@410`)** were `orchestrator/SKILL.md`; **`8/8` `harnesses.md` reads already occurred strictly on dispatch turns**; `Pure-Navigator` prose (`L34`, `L52` `901 B`, `L68-L69`) totals only `~1.2-1.4 KB`; and all parentheticals `>=20` chars total `4,273 B` containing contract-locked tokens ([tests/test_package_contracts.py](../../../tests/test_package_contracts.py#L130-L539)).
  3. **`FIXABLE_SEAM` in `Pillar 1` (`OP-2 B2` / `OP-3 B-CUT-2`):** Weakening [SKILL.md](../../../skills/orchestrator/SKILL.md#L54) (`"that must not guess"`) without modifying [execution-protocol.md](../../../skills/orchestrator/references/execution-protocol.md#L12) (`L12, L33-L37`) creates an `Execution Subagent` Early Hand-Back Trigger `#2/#3/#4` hazard, empirically proven at **`L0-5@1895`** (unmodified `tushare_http_transport.py:L290-L454` defined mandatory field/redaction rules) and **`Cogprism-3@1041`** (edited targets `prism_chamber.py`/`prism_funnel.py` required exact line mechanics).
  4. **`FIXABLE_SEAM` in `Pillar 2` (`OP-2 B3`):** Narrow `py -3 -B -c` projections risk `G_0(a)` schema/finding omission without key-first inspection; Windows PS 5.1 quoting breaks on inline double-quoted strings inside `'...'` (**observed `Cogprism-3@1334->1335`**); large prints spill to `output.txt` (**observed `Cogprism-3@699->700`**); and slow scans auto-background under `ADR-0007` (**observed `4` auto-backgrounded `Trunk` commands**: `L0-5@1703`, `Cogprism-3@841`, `1386`, `1403`), where `SKILL.md:L14`'s `<plan>` delegation rule is invalid on read-only `NO_SPAWN` Q&A turns.

### 3.4 Complete `Screen` Governance Register (Seams, Cherry-Picks, Dismissals, Cuts, `[UNPROBED]`, and `F3`)

- **All `4` `must_fix_seams_if_adopted`:**
  1. **Drop `B Pillar 1` (`SKILL.md:L54` weakening & internal-body blanket delegation):** Preserve `"that must not guess"` and contract-bearing helper slice reads (`L0-5@1895`, `Cogprism-3@1041`); address dispatch bloat via `Pillar 4` index/outline-first + targeted slices rather than blindfolding `Trunk`.
  2. **Drop `B Pillar 3` `15.4 KB -> 8-9 KB` halving:** Prune **only** the dead `~1.2-1.4 KB` `Pure-Navigator` mandatory routing clauses (`SKILL.md:L34, L52, L68-L69`) while keeping `D-07` (`investigate-before-sync`) and `ADR-0004` optional read-only subagent permission.
  3. **Harden `B Pillar 2` (`ADR-0007` synchronous `py -3 -B -c` JSON/log projection) with `4` safety guards:**
     - (i) Inspect top-level keys/counts or dump complete relevant entries/slices verbatim with `read_file(StartLine, EndLine)` fallback whenever schema is unfamiliar;
     - (ii) Cap stdout concisely so projections do not spill into `46 KB` `output.txt` files (`Cogprism-3@699->700`);
     - (iii) Avoid fragile single-quoted Windows PS inline double-quoting (`Cogprism-3@1334->1335`);
     - (iv) Restrict projections to fast (`<1s`) bounded files, terminating (`manage_task(Action="kill")`) and falling back to `read_file` slices (not `<plan>`) if an observational read-only Q&A command unexpectedly auto-backgrounds.
  4. **Migrate contract tests cleanly in the same patch:** Update [tests/test_package_contracts.py](../../../tests/test_package_contracts.py#L540-L594) (`test_ticket19_pure_navigator_and_investigate_before_sync_contracts`) to supersede `Pure-Navigator` text assertions while keeping `CUT-01` (`trunk_ctx_tokens` absent in `sync_memory.py`), `CUT-02` (zero `fastkit`/`batch_search`/`outline`/`300 lines`/`10 kb` coupling in `SKILL.md`), and `D-07` (`Depth Matching & Read-Only Investigation` precedes `Then run \`sync\``) locked.
- **All `3` `cherry_pick_highlights` (Absorbed from `Proposal A` into `Trimmed Proposal B`):**
  1. **`D-03` Post-Compaction Scope Boundary (`A` §1 Lane 1 & §3):** Explicitly restrict post-`<CONTEXT_SUMMARY>` / `# Resuming from a compaction` full verbatim re-reads to protocol/reference files (`SKILL.md` / `harnesses.md`) when dispatching or recovering--never workspace code, specs, or logs referenced only in the compaction summary.
  2. **Index-First + Synchronous Extraction Coupling (`A` §1 Lane 1):** Explicitly couple known-file structural-index/outline-first mapping with synchronous extraction before targeted `read_file(StartLine, EndLine)` slices, while retaining `ADR-0004` permission for optional read-only `research` subagents on genuine multi-minute open-ended discovery (without `A`'s blocking gate).
  3. **Extractive-Coordinate Standard for Optional Ad-Hoc Navigators (`A` §2):** When `Trunk` optionally spawns a read-only navigator subagent under `ADR-0004`, instruct it to return exact `path:Lstart-Lend` coordinates plus objective symbol/heading anchors without subjective prose summaries or silent pre-filtering.
- **All `4` `dismissed_claims`:**
  1. `B Pillar 3` `Protocol_Rules` `316.4 KB / 28 calls` attribution & `8-9 KB` slimming math: **FALSIFIED** (`20/28` = `196.7 KB` were third-party skills: `cogprism` `9x`, `verification-before-completion` `3x`, `code-review` `2x`, `karpathy-guidelines` `2x`, `run-workflow` `2x`, `brainstorming` `1x`, `conversations` `1x`; `orchestrator/SKILL.md` was `8/28` = `127.3 KB`).
  2. `B Pillar 3` `harnesses.md` Q&A restriction: **UNNECESSARY / `0`-INCIDENCE** (`8/8` = `100%` of `91.7 KB` raw `harnesses.md` reads occurred on `exec_spawn` dispatch turns, including `Cogprism-3@467` dispatching at `step 481`).
  3. `OP-2 B3` coordinate `EngKit-1@86 (PS quoting retry)`: **MISATTRIBUTED STEP** (`EngKit-1@86` is a `SYSTEM_MESSAGE` `<report>` wakeup; actual `v2.0.2` PS quoting `SyntaxError` occurred at **`Cogprism-3@1334->1335`** and stdout spill to `output.txt` at **`Cogprism-3@699->700`**).
  4. `Proposal A` claim that banning post-compaction bulk full-file reads stops post-`CHECKPOINT` monster turns: **INSUFFICIENT** (`Cogprism-3@1224..1246`, post-`ckpt@1223`, already used `outline=1`, `batch_search=2`, and `12/12` sliced `read_file` calls with `0` full reads, yet reached `190.1 KB` across `5` files for user-requested synthesis).
- **All `2` `optional_cuts_if_adopted`:**
  1. `B-CUT-3` (`harnesses.md` Q&A load restriction): omit as redundant (`0/8` Q&A incidence).
  2. Dual-target `Pillar 1` interface-only `<plan>` prose beyond index/slice-first guidance: cut completely per `must_fix_seams_if_adopted` #1.
- **All `3` `[UNPROBED]` Boundaries:**
  1. Post-edit live LLM compliance rate in `Trunk Session` for `Trimmed Proposal B`'s surviving read-discipline rules under `ADR-0006` advisory prompts (`v2.0.2` `Pure-Navigator` baseline = `0/610`).
  2. Empirical `Execution Subagent` Trigger `#2/#3/#4` hand-back rate if any unmodified helper internals are omitted from `Trunk` reads.
  3. Empirical Windows PS 5.1 quoting retry rate and schema-projection completeness across diverse `.json`/`.jsonl`/`output.txt` artifacts under `Pillar 2`.
- **All `3` `f3_human_decisions`:**
  1. **`F3-1` (`Advisory-Prompt Ceiling vs. H0-Pruned`):** Confirm adopting `Trimmed Proposal B` (`JSON/log projection + index/slice-first + post-compaction delta discipline`, despite unprobed live compliance and the `52.6%` `NO_SPAWN` verbatim synthesis floor) vs. minimal `H0-pruned` (only deleting dead `Pure-Navigator` prose) vs. `Pure H0`.
  2. **`F3-2` (`<plan> Implementation-Body Boundary`):** Confirm preserving `SKILL.md:L54` (`"that must not guess"`) and targeted slice reads of modified targets and contract-bearing unmodified helpers (`L0-5@1895`) rather than `B Pillar 1` blanket delegation.
  3. **`F3-3` (`Contract Test Migration`):** Approve updating [tests/test_package_contracts.py](../../../tests/test_package_contracts.py#L540-L594) to retire `Pure-Navigator` markers while locking `CUT-01`, `CUT-02`, and `D-07`.

---

## 4. Cross-Repo Ambient `FastKit v0.2.4` Context Note `[Measured Production Telemetry]`

Because `orchestrator` runs in an environment where `FastKit` is commonly installed as a sibling standalone plugin (kept strictly decoupled per `CUT-02`), ambient `FastKit` telemetry over `5.17` days is recorded here for completeness:

- **Full `5.17d` Volume & Reliability:** **`2,677` calls / `10,971` sub-queries** across interactive sessions and background workers, with **`0` timeouts, `0` crashes, and `0` `64KB` caps** in `v0.2.3/v0.2.4`. Full-corpus `batch_search` pure execution latency (`f8 - f32`) is **`p50 = 1,284ms`** (`3.27` queries/call = `~393ms/query`), faster than `ro_recon` Shell (`1,934-2,798ms`).
- **MCP Restart Boundary (`2026-11-29 17:54:37`) & `v0.2.4` (`Ticket 17`) Effect:** In the `24h` window after the `17:54:37` host MCP restart (`>= 17:54:37`):
  - `v0.2.4` silently passed **`43` previously failing flag invocations** (`26` interactive: `17` `git:log --oneline` + `9` `git:status -s/-short/-sb/-bs`; `17` worker: `6` `--oneline` + `11` `status`).
  - Interactive `v0.2.4` (`964` steps, `88` `batch_search` = `273` queries, `4` `outline` calls `p50 = 1,268ms`, `2` `--cli`, `102` `ro_recon` shell `p50 = 1,742ms`): total error rate fell to **`6/94 = 6.38%`** (without `v0.2.4`, `32/94 = 34.0%`), and the `5` remaining MCP errors were intentional safety/Do-Not-Build rejections (`git:remote` `1`, `git:status --ignored` `1`, `git:diff --name-only/--name-status` `2`, `git:log --stat` `1`).
  - Worker `v0.2.4` (`3,458` steps, `928` `batch_search` = `4,297` queries, `59` `outline`): error rate fell `5.24% -> 3.42%` (`2.01%` = `20/993` excluding `14` host-omitted `toolSummary` calls).
- **Same-Repo Substitution (`L0-5` `Pre-FK -> FK v0.2.3 -> FK v0.2.4+v2.0.2`):** `batch_search` stabilized at `~100/1k` steps (`3.68` q/call), `ro_recon` shell fell `152.3 -> 124.1-127.0/1k`, and `read_file` call frequency fell **`1,136.5 -> 916.7/1k` (`-19.3%`)**.
- **Updated `ADR-0001` Track A & `ADR-0002` Track B Checkpoints (`5.17d`; formal `FastKit Ticket 13` gate remains `>= 2026-12-09`):**
  - **Track A (interactive only, excluding `9,566` worker sub-queries):** `405 tok/step` permanent prefix tax = `$0.92` (`$1.25/wk`); direct hardware wait saved `54.7 min` (`1.24 h/wk`, `2.5x` above the `0.5 h/wk` exit floor); net turn-compression savings **`2.75-3.66 h/wk`** and **`$42.39-$68.57/wk`** (`1x flat1m`, `2.8x-4.6x` above `$15/wk` exit floor, **prefix ROI `34x-55x`**).
  - **Track B (`edit_file` residual):** `1,107` calls over `5.17d` (`exec_p50 = 1,262ms`, `27.3 min` cumulative = `~37 min/wk < 60 min/wk` watch bar). Across **`226/226` (`100%`)** multi-edit turns in Antigravity Desktop 2.0, `edit_file` calls executed **strictly sequentially on the host** (`parallel_overlap = 0`, `wall_p50 = 3,642ms`), confirming zero Phase 2 write-tool need.

---

## 5. Maintainer `F3` Resolution & Next Action (2026-11-30)

Maintainer resolved all three `F3` governance decisions on `2026-11-30`:
- **`F3-1 = Option 1 (Trimmed Proposal B)`:** Retire `Pure-Navigator` mandatory routing, retain `D-07`, and add hardened `ADR-0007` JSON/log synchronous projection, `CUT-02` index/slice-first discipline, and post-compaction `D-03` delta discipline.
- **`F3-2 = Preserve SKILL.md:L54 ("that must not guess")`:** Reject `B Pillar 1` blanket delegation and keep targeted slice reads of modified targets and contract-bearing unmodified helpers.
- **`F3-3 = Approve Contract Test Migration`:** Update [tests/test_package_contracts.py](../../../tests/test_package_contracts.py#L540-L594) to retire `Pure-Navigator` markers, enforce `Trimmed Proposal B` invariants, and preserve `CUT-01`, `CUT-02`, and `D-07`.

Historical Ticket `21` is **`Status: resolved` (`v2.0.3` finalized & dual-axis `code-review` verified)**: `Trimmed Proposal B` was implemented in [SKILL.md](../../../skills/orchestrator/SKILL.md) (`L14`, `L34`, `L52`, `L68-L69`) and [tests/test_package_contracts.py](../../../tests/test_package_contracts.py), and all `Standards` + `Spec` review findings were resolved (`ADR-0004` navigator-only scope keeping reviews orthogonal, `ADR-0007` harness-neutral projection + `v2.0.3` amendment, `GLOSSARY.md` canonical terminology, and machine-local path redaction), passing the unit/contract test suite.
