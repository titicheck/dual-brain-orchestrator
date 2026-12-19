# 29: v2.0.6–v2.0.8 Full-Corpus Telemetry Audit & Residual Remediation Umbrella Backlog

**What to build:** Umbrella triage ticket consolidating all empirical findings, breached observation triggers, and newly surfaced residual items from the `2026-12-13` full-corpus audit (`4,894` indexed conversations / `1,235` human-tree DBs / `44,375` deduplicated human inference steps / `613` cumulative stateless `Execution Subagent` dispatches + `3,696` isolated `cogprism-worker` runs), plus the `2026-12-19` Antigravity host model-roster update adding exact `invoke_subagent.Model` pinning workstream `W6`, so maintainer triage and phased remediation can proceed cleanly after manual `/compact`.

**Blocked by:** None

**Category:** telemetry / triage / reliability / efficiency / config / docs

**Status:** resolved

**References:** [Ticket 24](24-v204-high-context-stdout-spills-and-markdown-reread-watch.md) | [Ticket 27](27-deadlock-timeout-airbags-and-windows-stdin-guard.md) | [Ticket 28](28-trunk-watermark-calibration-and-readme-best-practices.md) | [SKILL.md](../../../skills/orchestrator/SKILL.md) | [harnesses.md](../../../skills/orchestrator/references/harnesses.md) | [execution-protocol.md](../../../skills/orchestrator/references/execution-protocol.md) | [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) | [ADR-0002](../../../docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md) | [ADR-0003](../../../docs/adr/0003-matt-pure-skill-packaging-and-shared-rule-adoption.md) | [ADR-0004](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md) | [ADR-0005](../../../docs/adr/0005-universal-native-subagent-carrier-and-swarm-deference.md) | [README.md](../../../README.md) | [README.zh-CN.md](../../../README.zh-CN.md) | [compact-watermark-payback.svg](../../../docs/assets/compact-watermark-payback.svg) | [test_package_contracts.py](../../../tests/test_package_contracts.py) | [test.yml](../../../.github/workflows/test.yml) | [02-exploratory-notes-and-host-probes.md](../../../docs/research/02-exploratory-notes-and-host-probes.md) | [04-post-v1-host-primitives-and-model-matrix-audit.md](../../../docs/research/04-post-v1-host-primitives-and-model-matrix-audit.md) | [11-v1-to-v205-archived-telemetry-and-negative-results.md](../../../docs/research/11-v1-to-v205-archived-telemetry-and-negative-results.md) | [14-v207-ticket27-deadlock-airbags-chamber-audit.md](../../../docs/research/14-v207-ticket27-deadlock-airbags-chamber-audit.md) | [15-trunk-watermark-and-manual-compact-calibration.md](../../../docs/research/15-trunk-watermark-and-manual-compact-calibration.md) | [host-physical-ux-and-runtime-ceilings.md](../../../.out-of-scope/host-physical-ux-and-runtime-ceilings.md) | [GLOSSARY.md](../../../GLOSSARY.md)

---

## 1. Full-Corpus Empirical Snapshot (2026-11-13 to 2026-12-13, Strict 512K flat1m)

### 1.1 Corpus & Calibration Anchor

- **Human engineering trees (100% scan):** `4,894` indexed conversations -> `1,235` human-tree DBs (`46` roots excluding analysis session `b94dbc04`), `44,375` deduplicated inference steps (after removing `2,069` shared fork-prefix steps by `responseId`, including `195089f8` sharing `1,440` steps with `L0-5`), and `613` cumulative stateless `Execution Subagent` dispatches (`v2.0.0`–`v2.0.8`).
- **Isolated automated workflow nodes:** `3,696` `cogprism-worker` sessions (`294,103` raw steps), tracked separately so automated runs do not skew human architecture comparisons.
- **Parser calibration & version slicing:** Reproduces the `L0-2` official baseline within `0.03 pp` KV-cache hit delta (`89.21%` vs `89.24%`) and `0.25%` cost delta (`$80.77/1k` vs `$80.98/1k`) under strict `512K flat1m` pricing. Long-running trees are sliced at the exact step where the updated `SKILL.md` / `harnesses.md` was loaded rather than by file mtime.

### 1.2 Core Dual-Brain Cross-Version Comparison (`Trunk Session` + `Execution Subagent` + `research`, excl. orthogonal `/swarm` & `egm-*`)

| Cohort | Steps | Compactions | Freeze/1k | Hit% | AvgCtx | N1x/1k | Sub3/1k | N1x/1k Out | Retry/1k | Dispatches | Notes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `Official_Native` | 10,473 | 159 | `17.9m` | 90.19% | 194.3K | `$71.24` | `$104.09` | `$0.0443` | 2.39 | 67 | Native baseline |
| `v1.x` (stateful) | 4,389 | 25 | `5.4m` | 93.07% | 244.4K | `$77.53` | `$77.53` | `$0.0523` | 0.46 | 22 | Pre-stateless |
| `v2.0.1` | 5,054 | 31 | `7.2m` | 92.96% | 196.7K | `$79.63` | `$79.63` | `$0.0407` | 1.58 | 169 | `0` child compactions |
| `v2.0.2` | 1,808 | 8 | `4.8m` | 94.76% | 178.7K | `$62.14` | `$62.14` | `$0.0329` | 0.00 | 61 | `0` child compactions |
| `v2.0.3 / v2.0.4` | 1,377 | 8 | `7.5m` | 95.30% | 222.9K | `$75.12` | `$75.12` | `$0.0378` | 0.73 | 38 | `0` child compactions |
| `v2.0.5` | 5,917 | 24 | `3.7m` | 94.43% | 212.8K | `$59.97` | `$59.97` | `$0.0378` | 6.25 | 144 | `3` child compactions |
| `v2.0.6` *(76m window)* | 718 | 3 | `4.3m` | 94.27% | 223.0K | `$76.72` | `$76.72` | `$0.0424` | 0.00 | 26 | `D-01` / `D-02` |
| `v2.0.7` | 3,186 | 12 | `3.5m` | 94.43% | 220.3K | `$63.45` | `$63.45` | `$0.0347` | `29.82`* | 61 | *Dec 7–8 `503`/EOF storm; `0` 5m timeouts |
| `v2.0.8` *(incl. Dec 11 TTL shift)* | 3,605 | 14 | `3.5m` | 93.58% | 211.1K | `$74.03` | `$74.03` | `$0.0389` | 1.94 | 95 | `0` timeouts; see §2 for Dec 11 TTL shift |

### 1.3 Same-Repo `GUIHENG-L0` Longitudinal Anchor (`Core Dual-Brain`)

- `Official L0-2`: `$98.05/1k` N1x (`$143.66/1k` Sub3), `18.7m` compaction freeze/1k (pooled `Official L0-1+2`: `$66.94/1k` N1x / `$96.03/1k` Sub3).
- `v2.0.5` (`L0-5`): `$57.19/1k` (`3.7m` freeze/1k, `94.52%` hit, `220.3K` avgCtx, `92` dispatches).
- `v2.0.7` (`L0-5`): `$59.03/1k` (`2.6m` freeze/1k, `93.96%` hit, `226.9K` avgCtx, `29` dispatches).
- `v2.0.8` (`L0-5+6`): `$63.37/1k` (`3.1m` freeze/1k, `93.92%` hit, `193.2K` avgCtx, `24` dispatches).

### 1.4 `v2.0.6`–`v2.0.8` Feature Compliance Summary

- **`v2.0.6` (`D-01` / `D-02`):** `0` false `SKIP_SUBAGENT_SESSION` classifications and `0` `/swarm` recursion incidents across `v2.0.6`–`v2.0.8`; `18` active-window `manage_subagents(list)` pre-checks before `Trunk Session` lookups (`0` concurrent write races; `4` minor un-listed read-only overlaps).
- **`v2.0.7` (`-X utf8` / `O(N)` paging / Fail-Closed JSONL EOF):** `100%` `-X utf8` compliance (`64/64` in `v2.0.7`, `96/96` in `v2.0.8`), `0/187` `sync_memory.py` timeouts, backgrounding stalls, encoding crashes, or premature EOF resets across `v2.0.6`–`v2.0.8`. Exposed `4` Windows `ProcessPoolExecutor` stdin/inline violations in `v2.0.7` (including `7a036d66` 2-hour silent deadlock), motivating [Ticket 27](27-deadlock-timeout-airbags-and-windows-stdin-guard.md).
- **`v2.0.8` (Deadlock airbags, Windows multiprocessing guard, outer watchdog):**
  - `NotificationTimeoutSeconds` compliance jumped from `33.8%` (`148/438` in `v2.0.7`) to **`99.6%` (`696/699`)**; Windows `multiprocessing` stdin violations dropped to **`0/699`**.
  - **`0` child status polls** and **`0` child `schedule` violations**; **`100%` (`94/94`)** `Trunk Session` outer watchdog arming (`84x 2880s`, `8x 5400s`, `1x 3600s`, `1x 1800s`).
  - **`4/94` (`4.26%` vs `3.8%` calibrated)** real watchdog fires (`CogPrism-6` `s=1967, 2105, 2448, 2673`): all `4` executed textbook `manage_subagents(list)` + tail-read inspection -> progress report -> quiet wait (`0` false kills of healthy waves, `0` polling loops).
  - **`100%` (`95/95`)** boot protocol read, **`100%` (`92/92`)** non-killed `<report>` delivery (`2` clean user `kill` + watchdog cancel + `sync_memory.py reset` closures, `1` live run at audit cutoff), and **`0/96`** post-`sync` stray reads (down from `23` in `v2.0.7`).
  - `Execution Subagent` in `v2.0.8` achieved its highest KV-cache hit rate (**`94.75%`**) at **`$39.82/1k`** (`$0.0231/1k out`).

---

## 2. Critical External Confounder: 2026-12-11 Server-Side KV-Cache TTL Shift (`~50m -> ~15m`)

Controlled `v2.0.8` `Trunk Session` split at virtually identical context watermarks (`266.0K` vs `267.5K`; `>300K`: `41.4%` vs `42.2%`):

- **`2026-12-08..12-10` (`720` steps):** `95.34%` KV-cache hit, `3.1%` zero-cache, **`$105.61/1k`** (`$0.0522/1k out`) — cheaper than `v2.0.7` (`$107.29/1k`) and `v2.0.6` (`$114.55/1k`).
- **`2026-12-11..12-13` (`628` steps):** `89.11%` KV-cache hit, `8.4%` zero-cache, **`$159.64/1k`** (**`+51.2%`**, `$0.0656/1k out`).

Fine-grained same-model `ctx >= 30K` inter-step cold-start (`<20%` hit) shift (`Dec 1–10` vs `Dec 11–13`):

| Gap Bucket | `Dec 1–10` Cold (`n`) | `Dec 11–13` Cold (`n`) | Shift |
|---|---:|---:|---|
| `5–10m` | `6.4%` (`267`) | `15.4%` (`39`) | `2.4x` |
| `10–15m` | `5.0%` (`100`) | `24.2%` (`33`) | `4.8x` |
| `15–20m` | `14.6%` (`41`) | `63.6%` (`11`) | `4.4x` |
| `20–30m` | `5.9%` (`34`) | `63.6%` (`11`) | `10.8x` |
| `30–45m` | `9.3%` (`54`) | `100.0%` (`2`) | cliff |
| `45–60m` | `33.3%` (`15`) | `100.0%` (`2`) | cliff |

**Operational impact:** Despite [Ticket 28](28-trunk-watermark-calibration-and-readme-best-practices.md) guidance, `8/9` explicit `/compact` invocations in `CogPrism-6` during `v2.0.8` still waited until `432K–500K` (only `1` occurred at `261K`), amplifying `15–30m` cold-reload penalties under the shortened `~15m` TTL and inflating inherited `Living Memory Window` payloads.

---

## 3. Complete Issue & Observation Backlog (Actionable Workstreams)

> All remediation options below remain subject to `OP-3` prompt anti-bloat discipline (`SKILL.md` / `harnesses.md` / `execution-protocol.md` must stay lean and non-regressive).
>
> **Historical Intake Register — Resolved in Section 6:** `W1`–`W6` below preserve the original intake problem statements and empirical evidence; the authoritative adopted `v2.1.0` design and final dispositions live strictly in **Section 6 (`P1`–`P6`)**.

### `W1` — `<SkillDir>` Path-Guessing Failure on Post-Compaction `sync_memory.py` Calls *(NEW / Low-Cost Bugfix — Resolved in Section 6 P2)*

- **Evidence:** `5` path-guess failures in `v2.0.8` across `CogPrism-6` (`s=997, 1904, 2769`) and `L0-5` (incl. `s=6629`), plus `1` `--artifact-dir` argument typo at `s=2774`, where the `Trunk Session` omitted `\skills\orchestrator\` and invoked `plugins\orchestrator\scripts\sync_memory.py` (`exit 1`, file not found), wasting a recovery turn. A subsequent `Dec 9–17` `CogPrism-6` re-scan surfaced `7` path-drop failures in `CogPrism-6` alone (`s=999, 1906, 2773, 4206, 5119, 5121, 5139`), including `Dec 17 s=5138` hitting `bind` immediately after `invoke_subagent` — elevating `W1` from minor turn noise to a real `bind`-path risk that could falsely trigger `kill` of a healthy spawned worker under `harnesses.md` §2.
- **Root cause:** Post-compaction `<SkillDir>` resolution did not emphasize preserving the `skills/orchestrator` directory segment verbatim from the host `<skills>` entry.
- **Resolved in Section 6 P2:** Adopted `(a)` anchoring `<SkillDir>` in [harnesses.md](../../../skills/orchestrator/references/harnesses.md) §1 L9 with its concrete structural shape (`.../plugins/orchestrator/skills/orchestrator`, never truncating to the plugin root) and reinforcing in [SKILL.md](../../../skills/orchestrator/SKILL.md) L36 that `scripts/sync_memory.py` resolves relative to `SKILL.md`'s own directory (no extra helper script); rejected `(b)` closing as negligible turn noise after the `s=5138` `bind`-path hit. The `1/187` `s=2774` `--artifact-dir` typo is explicitly closed without an alias (`OP-3`).

### `W2` — Active Ticket 24 Triage: High-Context Stdout Spills & Post-Compaction Workspace Markdown Re-Reads *(DATA SUFFICIENT — Resolved in Section 6 P5)*

- **Gate status:** Cross-link [Ticket 24](24-v204-high-context-stdout-spills-and-markdown-reread-watch.md). Parking threshold (`>= 3` additional multi-hour sessions) is exceeded with **`10+` multi-hour sessions** (`4,829` `Trunk Session` steps across `v2.0.4+`–`v2.0.8`).
- **Evidence — Tail 1 (`run_command` stdout spills to `output.txt`):** Persisted across every release (`v2.0.4`: `8.4%`, `v2.0.5`: `10.0%`, `v2.0.6`: `6.5%`, `v2.0.7`: `9.9%`, `v2.0.8`: `8.9%` with `20` follow-up `output.txt` reads = `255 KB`). **`88.4%` (`145/164`)** originated from ad-hoc Python diagnostic scripts, accompanied by `31` Python syntax/quoting errors in `v2.0.7`–`v2.0.8` (`24` heredoc script bugs + `7` inline `-c` quote bugs).
- **Evidence — Tail 2 (Workspace `>=10 KB` Markdown re-reads):** Excluding mandatory protocol re-reads (`SKILL.md` / `harnesses.md`), workspace `>=10 KB` full `.md` reads held at `20.2–45.3/1k` (led by `spec.md` `16x` and large design docs). Immediate 5-step post-compaction workspace re-reads climbed from `15.2 KB/ck` (`v2.0.5`) to `49.9 KB/ck` (`v2.0.7`) and `78.6 KB/ck` (`v2.0.8`), with full-epoch workspace re-reads reaching `201.9–211.3 KB/ck` (`1.91–2.02 MB/1k`).
- **Resolved in Section 6 P5:** Formally close [Ticket 24](24-v204-high-context-stdout-spills-and-markdown-reread-watch.md) at the Pareto floor with zero prompt additions (`SKILL.md` L53 + `harnesses.md` L20 already encode the bounds; residual spills cost `~$0.09` across `3.6k` steps).

### `W3` — Historical Ticket 20 Re-Evaluation: `Execution Subagent` Mega-Waves (`>60` Steps), First Compactions (`7`), and `>100 KB` `Living Memory Window` Growth *(BOTH REOPEN GATES BREACHED — Resolved in Section 6 P5)*

- **Main reopen gate (`>= 2` Post-FastKit coding mega-waves `>60` steps with `>200K` bloat):** **Breached.** `22` active coding mega-waves occurred (`v2.0.5`: `7`, `v2.0.7`: `8`, `v2.0.8`: `7`, up to `175` steps) alongside **`7` first-ever `Execution Subagent` compactions** (`v2.0.5`: `3`, `v2.0.7`: `3`, `v2.0.8`: `1` in `2017da35`), ending the prior `257`-dispatch zero-compaction streak. `Execution Subagent` `avgCtx` rose to `173K–195K`, `>200K%` to `31%–39%`, and `p95` steps to `56 / 82 / 74` (also breaching `M4 p95 > 45`).
- **Sub-trigger 2 (`pages/page_*.md > 100 KB` driving early `<=17`-step `>200K` crossings):** **Breached in `v2.0.8`.** `48/95` (`50.5%`) dispatches inherited `>100 KB` `Living Memory Window` snapshots (up to `7` pages / `235 KB`, booting at `94K–110K` by Step 3), causing `15/48` (`31.3%`, including `5` short `<=30`-step waves) to cross `>200K` by Step 17 vs `3/47` (`6.4%`) when `LMW <= 100 KB` (`4.9x` jump). Strongly coupled to late `432K–500K` `Trunk Session` `/compact` timing.
- **Sub-trigger 1 (`Trigger #1` `>4`-iteration `shifting-error` spirals):** **Not breached** (`3` candidates `3eddcf89`, `e434df0a`, `49075a32` capped at `2–3` consecutive failures). Note `M3` (`depth=2` delegation) remains dormant (`v2.0.8`: `0/95`).
- **Resolved in Section 6 P5:** Close/park `W3` without wave-slicing state machines or lossy `Living Memory Window` truncation; rely on `Gemini Helium (High)` (`-54%` repeat reads, `-40%+` output tokens) + disciplined `200K–250K` (`40%–50%` UI meter) manual `Trunk Session` `/compact`.

### `W4` — Public Docs Parity & `docs/research/16` Archival *(NEW / Docs Hygiene — Resolved in Section 6 P4)*

- **Evidence:** [README.md](../../../README.md) and [README.zh-CN.md](../../../README.zh-CN.md) still state `"0 child compactions"` (in both `README.md` and its `README.zh-CN.md` equivalent) and `"119K–131K avg context"` (accurate for the `v2.0.1`–`v2.0.2` cohort, outdated against cumulative `613` dispatches = `7` child compactions [`1.14%`] and `v2.0.5`–`v2.0.8` `173K–195K`), and `PreBreak > 45m` / `~50 min` TTL wording should note server-side TTL volatility (observed `Dec 11` shift to `~15m`).
- **Resolved in Section 6 P4:** Update cohort scope/metrics and all exact line-level targets (`L45` only for `D-01` while protecting `L85`, plus `L79`, `L115`, `L130`, `L161–L167`, `L190`/`L203`, `L214–L219`) in `README.md` & `README.zh-CN.md` (preserving `Seam 2B` and `< 1,000`-byte thin-pointer adoption contracts) and archive 100%-desensitized `docs/research/16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md`.

### `W5` — Server KV-Cache TTL Recovery & Watchdog Rationale *(SETTLED by 2026-12-19 `OP-1` Probe — Closed in Section 6 P4 / P5)*

- **Evidence (`Dec 14–19` `OP-1` follow-up probe, `7` human roots / `1,756` same-model `ctx >= 30K` transitions):**
  - `Dec 11–15` was a transient 5-day server-side TTL contraction (`10–20m` cold-start spikes `24%–67%`, `45–60m` `100%`).
  - `Dec 16–18` fully recovered to the historical `~50–60 min` baseline (`Dec 17–18`: `10–15m` `0/15`, `15–20m` `0/6`, `30–45m` `0/6`, `45–60m` `0/6`, `>60m` `77.8%`).
  - Combined with `v2.0.8` dispatch duration data (`92.6%` = `88/95` finished `<= 48m`; `>48m`: `7/95 = 7.4%`), shortening `DurationSeconds=2880` (`48 min`) would trigger noisy false wakeups on healthy long waves.
- **Resolution (Settled):** Keep `DurationSeconds=2880` (`48 min`) unchanged as the deadlock airbag, document non-stationary TTL behavior (normal `~50–60m` with transient `Dec 11–15` `~15m` contraction and `Dec 16–18` recovery) in `README*` and `docs/research/16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md`, and close `W5`.

### `W6` — Support Exact `invoke_subagent.Model` Names in Static Rules *(NEW / Host Capability Unlock, 2026-12-19 — Superseded by Section 6 P1)*

- **Host probe evidence (`2026-12-19`, post-`Gemini Helium` & Antigravity `v2.42.0` update):**
  - Host expanded `invoke_subagent.Model` `enum` from 4 tier aliases (`inherit | flash_lite | flash | pro`, unchanged as of `2026-12-19 01:39` in `fccd219a`) to `21` values exposing exact account-catalog model + thinking-level names (`Gemini Neon/Carbon/Helium/Hydrogen` thinking variants plus `Orchestrator (Neon/Carbon)`).
  - Live 5-probe `gen_metadata` verification (`2026-12-19 09:40 UTC+8`):
    - `flash_lite` -> `gemini-3.5-flash-lite` (`MODEL_PLACEHOLDER_M198`) — unchanged.
    - `flash` -> `gemini-4-hydrogen-tiered-high` (`Gemini Hydrogen (High)`, `MODEL_PLACEHOLDER_M530`) — unchanged (not migrated to `Gemini Helium`).
    - `pro` -> `gemini-helium-tiered-xhigh` (`Gemini Helium (XHigh)`, `MODEL_PLACEHOLDER_M562`) — upgraded from `gemini-4-hydrogen-tiered-xhigh`.
    - Explicit `"Gemini Helium (High)"` -> `gemini-4-helium` (`MODEL_PLACEHOLDER_M556`) — routed accurately with zero fallback.
    - Explicit `"Gemini Hydrogen (High)"` -> `gemini-4-hydrogen` (`MODEL_PLACEHOLDER_M525`, matching official App `userSettings.orchestratorExecutorModel` in `~/.gemini/config/config.json`) — routed accurately with zero fallback.
- **Host boundary vs. Native Orchestrator:** Native Orchestrator's executor selection (`Settings > Models > Orchestrator Settings` -> `userSettings.orchestratorExecutorModel` in App; `settings.json` `"orchestrator": {"planner", "executor"}` in CLI) relies on host-privileged single-thread `exit_plan_mode` / `enter_plan_mode` switching and cannot be replicated by a pure-skill plugin (see [02-exploratory-notes-and-host-probes.md](../../../docs/research/02-exploratory-notes-and-host-probes.md) and [04-post-v1-host-primitives-and-model-matrix-audit.md](../../../docs/research/04-post-v1-host-primitives-and-model-matrix-audit.md)). Antigravity's expanded `invoke_subagent.Model` `enum` instead unlocks exact `Execution Subagent` model pinning natively (satisfying the host schema clause *"Use options without a description only if explicitly requested by the user"* via static user rules).
- **Initial Draft (Plan B — Superseded by Section 6 P1: `orchestrator-model:`, zero hardcoded whitelist, and `Orchestrator` / `Orchestrator (*)` exclusion):**
  - *(Historical Round-1 draft kept only for audit traceability; do **not** implement the superseded `orchestrator-tier:` keyword or dual-whitelist design below — follow Section 6 `P1` instead.)*
  - Originally proposed retaining `orchestrator-tier:` alongside the 4 canonical tier aliases (`flash`, `pro`, `flash_lite`, `inherit`), validating concrete model names present in `invoke_subagent.Model` `enum` while excluding only `Orchestrator (*)`, and preserving strict static-rule authority / fail-closed validation across [SKILL.md](../../../skills/orchestrator/SKILL.md), [harnesses.md](../../../skills/orchestrator/references/harnesses.md), [README.md](../../../README.md), [README.zh-CN.md](../../../README.zh-CN.md), [test_package_contracts.py](../../../tests/test_package_contracts.py), `engineering-kit/rules/AGENTS.md`, and `docs/research/16`. Section 6 `P1` supersedes this draft by renaming to `orchestrator-model:` (with no legacy alias), eliminating all hardcoded model/tier whitelists in favor of the live host `enum`, and excluding both bare `Orchestrator` and `Orchestrator (*)`.
- **Zero-code interim path (pre-`v2.1.0`):** Setting `orchestrator-tier: pro` routes `Execution Subagent` to `Gemini Helium (XHigh)` (`M562`) on `v2.0.8` without plugin changes.

---

## 4. Verified Non-Issues / Confirmed Hold-Steady Boundaries

- **Health Bars `M1` / `M2` / `M5` / `M6`:** All passing (`M1`: `100%` boot / `100%` non-killed `<report>`; `M2`: `0` observed undisclosed escapes; `M5`: `0.67–1.04` `read_file` per clean terminal review `<= 2.0`; `M6`: `0` `v2.0.8` deadlocks with verified cancel+`reset` closure).
- **`CUT-01` (`sync_memory.py` watermark gating):** Confirmed `2026-12-13` `<ADDITIONAL_METADATA>` still exposes only the local timestamp (zero context token count field); keep `sync_memory.py` unchanged.
- **Host physical UX & runtime ceilings:** Confirmed no new host soft-interrupt or inline child trace primitives exist; maintain boundaries in [host-physical-ux-and-runtime-ceilings.md](../../../.out-of-scope/host-physical-ux-and-runtime-ceilings.md).
- **Installed plugin parity:** Local installed plugin cache verified clean (`8/8` allowlisted runtime files SHA256 match).

---

## 5. CogPrism Chamber R1 Audit (`orchestrator-v208-r1`, 2026-12-19) & `OP-1` Ground-Truth Supplements

### 5.1 `CogPrism Chamber R1` Full-Repo Findings

- **Run summary:** `graph_mode="full"`, `277` nodes / `792` denoised edges (after `OP-1` pruned `2,049` noise edges across `241` groups), `1` shard (`221.7 KB`), `2` passes, **`CONVERGED / ZERO_EDITS`** in `789.71s`. Runtime/protocol load-bearing walls passed with **`0` Urgent defects, `0` Cuts, and `0` F3 gates**.
- **Verified findings (all confirmed against primary source files):**
  - **`D-01` [MINOR / CONTRACT_DRIFT]:** [README.md](../../../README.md) L45 and [README.zh-CN.md](../../../README.zh-CN.md) L45 state that [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) exports `10 KB` pages, drifting from actual `MAX_PAGE_BYTES = 40000` / `MAX_PAGE_LINES = 750` (`< 40 KB` per page) and [ADR-0002](../../../docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md).
  - **`D-02` [MINOR / CONTRACT_DRIFT]:** [compact-watermark-payback.svg](../../../docs/assets/compact-watermark-payback.svg) L85 states `"105 occurred within 1-10m sporadic backend evictions"` vs. primary ledger [15-trunk-watermark-and-manual-compact-calibration.md](../../../docs/research/15-trunk-watermark-and-manual-compact-calibration.md) L45 `"<10m: 101"` (`101 + 21 + 7 + 57 = 186`).
  - **`HYG-29` (`NOTE-HYGIENE-01`):** [test_package_contracts.py](../../../tests/test_package_contracts.py) (`test_relative_markdown_links_and_repo_hygiene`) failed `1/39` solely on the CJK quote previously in Ticket 29 L105 (resolved in this update).

### 5.2 `OP-1` `Living Memory Window` Byte Composition Probe (`30` Local Sessions)

- **Observed byte breakdown across `30` local sessions:** `Planner` = `49.7%` (`1,018 KB`), `Checkpoint Summary` = `28.7%` (`587 KB`), `Execution Report` = `16.2%` (`332 KB`), `User` = `5.4%` (`109 KB`).
- **Causal diagnosis:** `>100 KB` `Living Memory Window` bloat stems from late `432K–500K` `Trunk Session` `/compact` cycles accumulating `30–40` discussion turns per epoch, not a [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) defect. Programmatically dropping earlier `Planner` turns within an active epoch would violate [ADR-0002](../../../docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md) Depth Matching (`fail-open` context loss), trading `~$0.06` in child input reads for `$0.15–$0.75` `Trunk Session` rework.

---

## 6. Adopted `v2.1.0` Optimal Solution Blueprint (Graph `G` x First Principles, Zero Legacy Burden)

> **Maintainer Authorization (`2026-12-19`):** Zero backwards-compatibility obligation and zero legacy-test constraints apply. Existing tests must be rewritten cleanly around the optimal `v2.1.0` Single Source of Truth rather than preserving stale assertions.

### `P1` — `W6` -> `v2.1.0` Zero-Whitelist Model Governance (`orchestrator-model:`)

- **Directive rename:** Replace `orchestrator-tier:` with **`orchestrator-model:`** 1:1 with `invoke_subagent(Model=...)` (no legacy dual-keyword alias).
- **Host-anchored SSOT:** Remove every hardcoded model/tier allowlist from [SKILL.md](../../../skills/orchestrator/SKILL.md) and `AGENTS.md`. Valid values equal the active session's live `invoke_subagent.Model` `enum`, explicitly excluding **any `Orchestrator` virtual mode (`Orchestrator` or `Orchestrator (*)`)** — not only `Orchestrator (*)` — because unified/Enterprise host selectors can expose bare `"Orchestrator"`.
- **Unchanged governance invariants:**
  - **Static precedence:** `workspace AGENTS.md / GEMINI.md > direct ~/.gemini/GEMINI.md (after @[...]) > @[...] shared rules > built-in unconfigured default "flash"` (last declaration wins within a block).
  - **Strict static lock & fail-closed:** Conversational model requests in chat never override `orchestrator-model:`. Any static declaration absent from the active session's live `invoke_subagent.Model` `enum` or matching any `Orchestrator` virtual mode (`Orchestrator` or `Orchestrator (*)`) halts dispatch and reports the invalid configuration clearly.
- **Companion `engineering-kit` update (`C:/Users/17386/Desktop/Dev/engineering-kit/rules/AGENTS.md`):**
  - Upgrade `orchestrator-tier: flash` -> **`orchestrator-model: Gemini Helium (High)`**.
  - Apply the identical first-principles zero-whitelist upgrade to `subagent-default-tier: flash` -> **`subagent-default-model: Gemini Helium (High)`** (preserving `per-conversation explicit override > static precedence`, validated against live `invoke_subagent.Model` `enum` excluding `Orchestrator` or `Orchestrator (*)`).
  - **Built-in specialized agent exemption:** Explicitly exclude host built-in specialized agents (`browser`, `image-generator`) alongside the bound `Execution Subagent`, and generalize precedence to *"subject to host built-in agent rules and Skill/plugin-specific rules"* so `subagent-default-model: Gemini Helium (High)` never collides with Antigravity's built-in `browser` `"flash"` default.
- **Full active cross-repo blast radius & live carrier check:**
  - Update all active cross-repo references uncovered by full-workspace scan: [ADR-0003](../../../docs/adr/0003-matt-pure-skill-packaging-and-shared-rule-adoption.md), [ADR-0004](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md) (L11), [execution-protocol.md](../../../skills/orchestrator/references/execution-protocol.md) (L53 `model-tier overrides` -> `model overrides`), `engineering-kit/README.md` (L9, L24, L28), `engineering-kit/templates/README.md` (L16), and `engineering-kit/docs/adr/0001-global-include-decoupling-and-always-on-rules-boundary.md` (L20). Note non-workspace legacy sibling repos (e.g., `GUIHENG-L0/AGENTS.md` if carrying old `orchestrator-tier:`) as external follow-up reminders.
  - **Always-on thin-pointer SSOT (`-45%` global token tax, `R3-4`):** Restore `## Orchestrator` in [README.md](../../../README.md), [README.zh-CN.md](../../../README.zh-CN.md), and `engineering-kit/rules/AGENTS.md` to a pure thin pointer: keep ONLY the activation trigger, `orchestrator-model: ...`, and a concise static lock (`conversational requests never override it; resolution and fail-closed rules live in SKILL.md`). Remove duplicated precedence, enum, and fail-closed prose and never leak `invoke_subagent` into the always-on snippet (shrinking the global block from `~769–810 B` to `~420–430 B`, `-45%` across every session and subagent). Because `subagent-default-model:` in `engineering-kit/rules/AGENTS.md` has no separate `SKILL.md`, it retains its own concise precedence, live-`enum`, `browser`/`image-generator` exclusion, and fail-closed sentence directly.
  - **Live `OP-1` carrier & nested-depth verification closed (`R3-1`):** Completed live probe `7a799dce-acdf-44f5-9c61-9857014857e0` (`TypeName="self"`, `Model="Gemini Helium (High)"`), verifying `req.model = gemini-helium-high`, `resp = gemini-4-helium` (`MODEL_PLACEHOLDER_M556`, `subagent_type = self`), and zero fallback. Nested `depth=1 -> depth=2` child schema inspection (`e1c9eb46` and `7a799dce`) confirmed that `depth=1` `TypeName="self"` children also receive the full `21`-item `invoke_subagent.Model` `enum` (including `"Gemini Helium (High)"`), proving companion `subagent-default-model: Gemini Helium (High)` in `engineering-kit/rules/AGENTS.md` is safe for nested subagent calls. Prior `TypeName="self"` probe requirement is verified and closed.
- **Comparison honesty & release parity:** Update [README.md](../../../README.md) and [README.zh-CN.md](../../../README.zh-CN.md) Comparison Row 6 honestly (Official Native supports global App/CLI Executor selection over a 4-model allowlist with no per-repo override; Dual-Brain provides per-repo static `orchestrator-model:` locking over any non-Orchestrator model in `invoke_subagent.Model`). Sync [plugin.json](../../../plugin.json) (`2.1.0`), [CHANGELOG.md](../../../CHANGELOG.md), [SKILL.md](../../../skills/orchestrator/SKILL.md), [harnesses.md](../../../skills/orchestrator/references/harnesses.md), `README*`, and the installed plugin cache (`agy plugin validate --strict`).

### `P2` — `W1` -> `<SkillDir>` Exact Anchor

- Anchor `<SkillDir>` in [harnesses.md](../../../skills/orchestrator/references/harnesses.md) §1 L9 with its concrete structural shape (`dirname` of the loaded `SKILL.md` path verbatim from `<skills>`, e.g., `.../plugins/orchestrator/skills/orchestrator`, never truncating `skills/orchestrator/` to the plugin root `.../plugins/orchestrator`), and reinforce in [SKILL.md](../../../skills/orchestrator/SKILL.md) L36 that `scripts/sync_memory.py` is resolved relative to `SKILL.md`'s own directory.
- **Closed irreducible flag-typo noise (`R5-3`):** The single `1/187` (`0.5%`) `s=2774` `--artifact-dir` CLI flag typo is explicitly closed as irreducible noise under `OP-3` (do **not** add a `--artifact-dir` compatibility alias in `sync_memory.py`; exact flags remain documented in `harnesses.md` §2).

### `P3` — `OP-3` Clean Subtractions Unlocked by Zero Legacy Burden

- **`sync_memory.py` + `ADR-0002` + `test_sync_memory.py`:** Remove dead `v1.1.x` / `v1.2.x` legacy schema compatibility keys (`_STATE_LEGACY_KEYS`, `_PENDING_LEGACY_KEYS`) and dual-allowlist checks in [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py). Enforce strict 4-key `state.json` and 1-key `pending_sync` schemas (stale `v1.x` files fail closed with `invalid state.json` and self-heal via the existing single `reset --purge` path). Function-level verification of all `39` functions (`865` lines, max `64` lines, `0` unused symbols) confirms no other redundant state machines exist beyond `_STATE_LEGACY_KEYS` / `_PENDING_LEGACY_KEYS`. Sync [ADR-0002](../../../docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md) and [test_sync_memory.py](../../../tests/test_sync_memory.py).
- **Fix silent `fail-open` quarantine bug in `extract_system_report` (`R3-2`, `R6-2`):** In [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) (`extract_system_report`), `state["retired_subagent_max_step"].get(sender, step_idx)` silently failed OPEN whenever a non-bound sender in `execution_subagent_ids` was absent from `retired_subagent_max_step` (`step_idx > step_idx` is always `False`). (`R6-2`: `sub-1` at [test_sync_memory.py](../../../tests/test_sync_memory.py) L321 was `bound_subagent_id`, so fixing `.get(sender, step_idx)` -> **`.get(sender, -1)`** breaks zero existing tests; add a dedicated missing-watermark quarantine test in `test_sync_memory.py`.)
- **Gate 3(b) `check-origin` de-redundancy & pre-`sync` guard (`R3-3`, `R4-2`):** Empirical audit across `CogPrism-6` (`27` compactions -> `36` `check-origin` calls, `9` intra-epoch repeats, and `6/7` `W1` path crashes hitting `check-origin`), `Orchestrator-5` (`1` compaction -> `2` calls), and `Wave-Delivery-0` (`6` compactions -> `6` calls), paired with UI fork `195089f8` verification (`scratch/orchestrator/state.json` IS copied on UI forks, so `check-origin` must remain in `sync_memory.py` rather than trusting `state.json` presence alone), motivates two tightenings in [SKILL.md](../../../skills/orchestrator/SKILL.md) Gate 3(b) (L35–L36): (a) run `check-origin` **at most once per compacted epoch** (skip once `"TRUNK"` is verified since the latest compaction summary), and (b) allow skipping `check-origin` **only when `sync` is the immediate first mutating/state action** (read-only `manage_subagents(Action="list")` before `sync` is safe because `cmd_sync` L716 runs the identical fail-closed `classify_origin()` check with zero disk writes before mutating state/pages; **never** run `kill`, `reset`, Route 1 `[plan review]`, or multi-step investigation before origin is verified as `"TRUNK"` once in the current compacted epoch via either `check-origin` or `sync`).
- **`SKILL.md` runtime prose slimming (`16.4 KB` -> `~13 KB`, `~2–3 KB` saved, `R4-3`):** Refactor [SKILL.md](../../../skills/orchestrator/SKILL.md)'s 3 long run-on paragraphs (L16, L53, L67, `1,350–1,568 B` each) into crisp, scannable sub-bullets without sacrificing any `WALL-01` invariant (preserving Gate 0–3, Three-Way Routing, Direct Answer Q&A fast-path, Command Ownership, `list < investigate < sync`, Read-Discipline, 5-section `<plan>`, and 3-tier `[plan review]` ladder); remove obsolete third-party `egm-*` plugin mentions in L16/L33 (replace with generic `plugin/skill reviewers`); rename `## Static Execution Tier Resolution` -> `## Static Execution Model Resolution`.
- **`harnesses.md` deduplication, runtime purge & cross-doc parity (`~1.8–2.5 KB` saved / `-12%` to `-17%`, zero load-bearing wall loss, `R3-4`, `R4-1`):**
  - Keep [SKILL.md](../../../skills/orchestrator/SKILL.md) L14 intact (load-bearing `WALL-01` for pure Q&A turns that never load `harnesses.md`).
  - Slim [harnesses.md](../../../skills/orchestrator/references/harnesses.md) §1 L21 to Antigravity-only physical bindings (`WaitMsBeforeAsync <= 10000 ms`, immediate `manage_task(Action="kill")` on unexpected auto-backgrounding, `sync_memory.py` timeout halt), removing its verbatim duplication of `SKILL.md` L14 Q&A fallback and §3 L78 `Execution Subagent` `NotificationTimeoutSeconds` tiers.
  - Consolidate the 4x verbatim `cancel any armed Trunk Session watchdog timer via manage_task(Action="kill") (inspecting manage_task(Action="list") if its task ID was lost across compaction)` clause in [harnesses.md](../../../skills/orchestrator/references/harnesses.md) (L46, L90, L92, L93) into one top-of-§4 shared rule referenced concisely by L90/L92/L93.
  - Remove [harnesses.md](../../../skills/orchestrator/references/harnesses.md) §5 (`Future Client Adapter Seam`, `765 B` developer architecture note), rename `harnesses.md` title cleanly to `# Antigravity Runtime Bindings`, and update [ADR-0005](../../../docs/adr/0005-universal-native-subagent-carrier-and-swarm-deference.md) (L3), [README.md](../../../README.md) (L190, L203), and [README.zh-CN.md](../../../README.zh-CN.md) (L190, L203) (`P4` parity) so they state that the client-isolation boundary is the file split between [execution-protocol.md](../../../skills/orchestrator/references/execution-protocol.md) (harness-neutral) and [harnesses.md](../../../skills/orchestrator/references/harnesses.md) (Antigravity bindings) rather than expecting a prose `§5` section inside `harnesses.md`. Strip historical benchmark storytelling from §3 L84 (`~220 B`, `"at a 3.8% wakeup rate across 262 dispatches"` / `"inside the measured 50 min KV-cache cliff"`, owned by [14-v207-ticket27-deadlock-airbags-chamber-audit.md](../../../docs/research/14-v207-ticket27-deadlock-airbags-chamber-audit.md) and `docs/research/16`), retaining only actionable operational parameters (`2880s` / `5400s` heavy / no short `900s` / auto-cancel / no polling loop).

### `P4` — `D-01` + `D-02` + `W4` + `W5` + SVG Parity & `docs/research/16`

- Fix **`D-01`** strictly at `README*` **L45** (`10 KB` -> `< 40 KB` / `<= 750` lines) and **`D-02`** ([compact-watermark-payback.svg](../../../docs/assets/compact-watermark-payback.svg) L85 `105` -> `101`). **Non-regression guard on `D-01` (`R5-2`):** do **not** alter `README*` **L85** (`10 KB / N` compaction shrinkage), which accurately cites the `v1.x` stateful shrinkage formula in [ADR-0002](../../../docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md) L5.
- **Complete `README.md` / `README.zh-CN.md` line-level targets (`R5-2`, `R6-1`):** Beyond `L45` (`D-01`), `L62` (Comparison Row 6), `L139` / `L212` (remove brittle `42,756 B` / `39` literals), and `L190` / `L203` (`R4-1` parity), apply all line-level updates for BOTH [README.md](../../../README.md) and [README.zh-CN.md](../../../README.zh-CN.md):
  - `L6` (`R6-1`): update release badge `v2.0.8` -> `v2.1.0`.
  - `L32` (`R6-1`): replace unqualified `zero child compactions` (`TL;DR`) with `near-zero child compactions (~1.1% across 613 runs)` (and its equivalent in `README.zh-CN.md`).
  - `L79` (`When to Use Which`): update `orchestrator-tier: pro` -> `orchestrator-model:` (e.g., `Gemini Helium (XHigh)` / `Gemini Helium (High)`) and remove unqualified `zero child compactions`.
  - `L115` (`Primary Research Ledgers`): append link to [16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md](../../../docs/research/16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md).
  - `L130` (`Global Compatibility`): update `untouched by orchestrator-tier:` -> `untouched by orchestrator-model:`.
  - `L161–L167` (`3. Per-Project Tier Override`): upgrade to `Per-Project / Global Model Override` with `orchestrator-model: Gemini Helium (High)` / `(XHigh)` examples.
  - `L214–L219` (`Seam 2B` checklist): update `Static Tier Lock` -> `Static Model Lock` (`orchestrator-model:`, fail-closed invalid/`Orchestrator` rejection, and orthogonal subagents `untouched by orchestrator-model:`).
- Refresh `README*` cohort framing (`v2.0.1`–`v2.0.2` baseline vs. cumulative `613`-dispatch `v2.0.0`–`v2.0.8` reality: `7` child compactions [`1.14%`], `173K–195K` heavy-wave `avgCtx`; non-stationary KV-cache TTL `~50–60m` normal with `Dec 11–15` transient `~15m` contraction and `Dec 16–18` recovery) and replace brittle hardcoded release-zip byte counts (`42,756 B` at L139) and static test counts (`39` at L212) in `README.md` / `README.zh-CN.md` with stable phrasing.
- Sync [architecture-vs-official.svg](../../../docs/assets/architecture-vs-official.svg) and [hero-banner.svg](../../../docs/assets/hero-banner.svg) to `v2.1.0` (removing fragile hardcoded `flash / pro` and `0 Child Compactions` claims; keeping historical cohort charts explicitly cohort-scoped).
- Archive 100%-desensitized [16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md](../../../docs/research/16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md).

### `P5` — `W2` / `W3` / `W5` Formal Closures (Zero Prompt Bloat)

- **Close [Ticket 24](24-v204-high-context-stdout-spills-and-markdown-reread-watch.md) (`W2`):** Pareto floor reached ([SKILL.md](../../../skills/orchestrator/SKILL.md) L53 + [harnesses.md](../../../skills/orchestrator/references/harnesses.md) L20 already encode the bounds; residual spills cost `~$0.09` across `3.6k` steps; zero prompt additions).
- **Close/park `W3` (Historical Ticket 20):** No wave-slicing state machines and no lossy `Living Memory Window` truncation; rely on `Gemini Helium (High)` (`-54%` repeat reads, `-40%+` output tokens) + disciplined `200K–250K` manual `/compact`.
- **Close `W5`:** Settled by the `Dec 14–19` `OP-1` probe (`~50–60m` TTL restored; keep `DurationSeconds=2880` unchanged).

### `P6` — Invariant-Driven Test De-Bloat & Pre-Implementation Audit Gates (`R3-5`)

- **Rewrite [test_package_contracts.py](../../../tests/test_package_contracts.py) (`740` lines / `32.9 KB` -> `~250` lines, `~6` invariant test methods):** Replace brittle historical-ticket prose regexes (`test_v114_*`, `test_v200_*`, `test_ticket21_*`) with `~6` structural and safety invariants:
  1. Manifest & zero-forbidden-bundle packaging (`2.1.0`);
  2. Skill frontmatter & non-spontaneous triggers;
  3. Repo hygiene (UTF-8, zero BOM, LF-only, zero CJK outside `README.zh-CN.md`, zero machine-local `C:`/`file:` links, zero broken relative links/heading anchors);
  4. SSOT thin-pointer adoption snippets (`< 1,000 B`, `orchestrator-model:`, zero `SKILL.md` internal leaks including `invoke_subagent`, zero legacy `orchestrator-tier:`);
  5. Core protocol & harness invariants (Gate 0–3, `orchestrator-model:` live-`enum` + `Orchestrator` exclusion + fail-closed, once-per-epoch / skip-before-`sync` Gate 3(b), `list < investigate < sync`, `SKILL.md` standalone/harness-neutrality, `harnesses.md` `<SkillDir>` + airbags + `kill`-before-`reset`);
  6. Conditional local host transcript schema probe.
- **Rewrite [test_sync_memory.py](../../../tests/test_sync_memory.py) cleanly:** Remove the legacy `v1.x` upgrade test (`test_3_legacy_v12x_state_zero_purge_upgrade_writes_clean_4key_schema`) and add strict 4-key/1-key rejection + L501 fail-closed (`-1`) quarantine tests.
- **CI Python `3.10`–`3.13` & Linux `ubuntu-latest` guard (`R4-4`):** Keep rewritten [test_package_contracts.py](../../../tests/test_package_contracts.py) and [test_sync_memory.py](../../../tests/test_sync_memory.py) strictly Python `3.10`-compatible (aligned with [test.yml](../../../.github/workflows/test.yml) matrix `3.10`–`3.13` on `ubuntu-latest`, avoiding Python `3.12+` f-string backslash syntax) and preserve conditional skip of the local host transcript schema probe when `~/.gemini/antigravity/brain` is absent in Linux CI.
- **Pre-implementation audit gates:** Rounds 2 through 6 (`R3-1`–`R3-5`, `R4-1`–`R4-4`, `R5-1`–`R5-3`, `R6-1`–`R6-3`) are fully reconciled above.

---

## 7. Execution & Verification Checklist (`R6-3` Slimmed)

- [x] **Triage & Rounds 2–6 adversarial reconciliation (`R3-1`–`R3-5`, `R4-1`–`R4-4`, `R5-1`–`R5-3`, `R6-1`–`R6-3`):** Adopted `v2.1.0` blueprint (`P1`–`P6`) with zero legacy burden; closed `W2`, `W3`, and `W5`; fixed `HYG-29` and folded `R6-1` (`README*` L6/L32), `R6-2` (`test_sync_memory.py` L321 correction), and `R6-3` (`< 46,080` B size trim).
- [x] **Wave 1 (`orchestrator` core runtime, ADRs & unit tests):** Implemented `P1`–`P3` (`sync_memory.py`, `SKILL.md`, `harnesses.md`, `execution-protocol.md`, `plugin.json` `2.1.0`, `ADR-0002`–`0005`, `tests/test_sync_memory.py` `28/28 OK`).
- [x] **Wave 2 (`orchestrator` docs, SVGs, `docs/research/16`, Ticket 24/29, contract tests & plugin sync):** Updated `README.md`, `README.zh-CN.md`, `compact-watermark-payback.svg`, `architecture-vs-official.svg`, `hero-banner.svg`, `CHANGELOG.md`, Ticket 24 (`wontfix`), `docs/research/16`, invariant-driven `tests/test_package_contracts.py`, and synced 8-file runtime cache (`agy plugin validate --strict`).
- [x] **Wave 3 (`engineering-kit` companion sync):** Update `rules/AGENTS.md`, `README.md`, `templates/README.md`, and `docs/adr/0001` (`orchestrator-model:`, `subagent-default-model: Gemini Helium (High)`, `browser`/`image-generator` exemption).
- [x] **Wave 4 (Closing `CogPrism Chamber` audit):** `orchestrator-v210-closing-r1` converged (`CONVERGED / ZERO_EDITS`, `0` Urgent / `0` Cuts / `0` F3; single Low polish `D-01` `544 B` / `532 B` fixed in `CHANGELOG.md` & `docs/research/16`; `34/34` tests OK, `8/8` plugin SHA256 parity & `agy plugin validate --strict` pass).
