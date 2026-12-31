# v2.0.5-v2.0.8 Full-Corpus Telemetry, KV-Cache TTL Recovery, Gemini Helium Matrix, and v2.1.0 First-Principles Audit

> **Historical snapshot (2026-11-13–2026-12-19, v2.0.5–v2.1.0):** Chronological empirical record only; active contracts live in `skills/orchestrator/` and `docs/adr/`.

Empirical full-corpus telemetry audit (`2026-11-13` through `2026-12-13`), live follow-up KV-cache TTL and model-matrix probes (`2026-12-14` through `2026-12-19`), and `CogPrism Chamber R1` (`orchestrator-v208-r1`) consolidation driving the `v2.1.0` release of `orchestrator`.

> **Scope & Desensitization Note:** This ledger is 100% desensitized (zero machine-local usernames or paths, zero raw filesystem URIs, and 8-character sanitized session prefixes only). Cost metrics use uniform flat `512K` pricing (`512K flat1m`) calibrated against the `L0-2` baseline in [09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md](09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md) (`0.03 pp` KV-cache hit delta, `0.25%` cost delta). Full remediation provenance is tracked in [Ticket 29](../../orchestrator-v1/issues/29-v208-full-telemetry-audit-and-residual-remediation-backlog.md).

---

## 1. Full-Corpus `v2.0.5`-`v2.0.8` Telemetry (`2026-11-13` to `2026-12-13`)

### 1.1 Corpus Scale & Calibration Anchor

- **Human engineering trees (`100%` corpus scan):** `4,894` indexed conversations (`4,886` SQLite DBs) yielded `1,235` human-tree DBs across `46` roots (excluding the audit session itself) and **`44,375` deduplicated human inference steps** after stripping `2,069` shared fork-prefix steps by `responseId` (including `195089f8` sharing `1,440` steps with `L0-5`), covering **`613` cumulative stateless `Execution Subagent` dispatches** across `v2.0.0`-`v2.0.8`.
- **Isolated automated workflow nodes:** `3,696` `cogprism-worker` runs (`294,103` raw steps) were segmented separately so automated review traffic never distorts human dual-brain metrics.
- **Exact step-boundary slicing:** Long-lived trees spanning multiple plugin releases are sliced at the exact inference step where updated `SKILL.md` / `harnesses.md` entered context rather than by DB modification time.

### 1.2 Core Dual-Brain Comparison (`Trunk Session` + `Execution Subagent` + `research`)

*(Excludes orthogonal `/swarm` and plugin/skill reviewer subagents; `Official_Native` vs. `v1.x` through `v2.0.8` under strict `512K flat1m` pricing.)*

| Cohort | Steps | Compactions | Freeze / 1k | Hit% | AvgCtx | N1x / 1k | Sub3 / 1k | N1x / 1k Out | Retry / 1k | Dispatches | Notes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `Official_Native` | 10,473 | 159 | `17.9m` | 90.19% | 194.3K | `$71.24` | `$104.09` | `$0.0443` | 2.39 | 67 | Built-in native baseline |
| `v1.x` (stateful) | 4,389 | 25 | `5.4m` | 93.07% | 244.4K | `$77.53` | `$77.53` | `$0.0523` | 0.46 | 22 | Pre-stateless |
| `v2.0.1` | 5,054 | 31 | `7.2m` | 92.96% | 196.7K | `$79.63` | `$79.63` | `$0.0407` | 1.58 | 169 | `0` child compactions |
| `v2.0.2` | 1,808 | 8 | `4.8m` | 94.76% | 178.7K | `$62.14` | `$62.14` | `$0.0329` | 0.00 | 61 | `0` child compactions |
| `v2.0.3 / v2.0.4` | 1,377 | 8 | `7.5m` | 95.30% | 222.9K | `$75.12` | `$75.12` | `$0.0378` | 0.73 | 38 | `0` child compactions |
| `v2.0.5` | 5,917 | 24 | `3.7m` | 94.43% | 212.8K | `$59.97` | `$59.97` | `$0.0378` | 6.25 | 144 | `3` child compactions |
| `v2.0.6` *(76m window)* | 718 | 3 | `4.3m` | 94.27% | 223.0K | `$76.72` | `$76.72` | `$0.0424` | 0.00 | 26 | `D-01` / `D-02` |
| `v2.0.7` | 3,186 | 12 | `3.5m` | 94.43% | 220.3K | `$63.45` | `$63.45` | `$0.0347` | `29.82`* | 61 | *Dec 7-8 `503`/EOF storm; `0` 5m timeouts |
| `v2.0.8` *(incl. Dec 11 shift)* | 3,605 | 14 | `3.5m` | 93.58% | 211.1K | `$74.03` | `$74.03` | `$0.0389` | 1.94 | 95 | `0` timeouts; see §2 for Dec 11 TTL shift |

### 1.3 Same-Repo `L0` Longitudinal Anchor & `v2.0.6`-`v2.0.8` Feature Compliance

- **Same-repo `L0` anchor:** `Official L0-2` (`$98.05/1k` N1x, `$143.66/1k` Sub3, `18.7m` freeze/1k; pooled `L0-1+2`: `$66.94/1k` N1x / `$96.03/1k` Sub3) vs. `v2.0.5` (`L0-5`: `$57.19/1k`, `3.7m` freeze/1k, `94.52%` hit, `220.3K` avgCtx, `92` dispatches), `v2.0.7` (`L0-5`: `$59.03/1k`, `2.6m` freeze/1k, `93.96%` hit, `226.9K` avgCtx, `29` dispatches), and `v2.0.8` (`L0-5+6`: `$63.37/1k`, `3.1m` freeze/1k, `93.92%` hit, `193.2K` avgCtx, `24` dispatches).
- **`v2.0.6`-`v2.0.8` structural compliance:**
  - `0` false `SKIP_SUBAGENT_SESSION` classifications, `0` `/swarm` recursion incidents, and `18` active-window `manage_subagents(Action="list")` pre-checks (`0` concurrent write races; `4` minor un-listed read-only overlaps).
  - `100%` `-X utf8` usage (`64/64` in `v2.0.7`, `96/96` in `v2.0.8`) and `0/187` `sync_memory.py` timeouts, encoding crashes, or premature EOF resets; `4` `v2.0.7` Windows `ProcessPoolExecutor` stdin violations (including `7a036d66` 2-hour deadlock, [Ticket 27](../../orchestrator-v1/issues/27-deadlock-timeout-airbags-and-windows-stdin-guard.md)) dropped to **`0/699`** in `v2.0.8`.
  - `NotificationTimeoutSeconds` compliance climbed from `33.8%` (`148/438` in `v2.0.7`) to **`99.6%` (`696/699`)** in `v2.0.8`, with `0` child status polls and `0` child `schedule` violations.
  - **`100%` (`94/94`)** `Trunk Session` outer watchdog arming (`84x 2880s`, `8x 5400s`, `1x 3600s`, `1x 1800s`), firing **`4/94` (`4.26%` vs. `3.8%` calibrated)** in `CogPrism-6` (`s=1967, 2105, 2448, 2673`) with textbook `list` + tail inspection -> progress report -> quiet wait (`0` false kills, `0` polling loops).
  - **`100%` (`95/95`)** boot protocol read, **`100%` (`92/92`)** non-killed `<report>` delivery (`2` clean mid-flight cancels with watchdog kill + `reset`, `1` live at cutoff), and **`0/96`** post-`sync` stray reads (down from `23` in `v2.0.7`). `Execution Subagent` hit its peak KV-cache efficiency in `v2.0.8` at **`94.75%` hit / `$39.82/1k` / `$0.0231/1k out`**.

---

## 2. Non-Stationary KV-Cache TTL Shift (`Dec 11-15`) & Full Recovery (`Dec 16-18`)

Controlled split of `v2.0.8` `Trunk Session` steps at virtually identical context watermarks (`266.0K` vs. `267.5K`; `>300K` share `41.4%` vs. `42.2%`) exposed an external server-side TTL contraction starting `2026-12-11`:

- **`2026-12-08` to `2026-12-10` (`720` steps):** `95.34%` KV-cache hit, `3.1%` zero-cache, **`$105.61/1k`** (`$0.0522/1k out`) — cheaper than `v2.0.7` (`$107.29/1k`) and `v2.0.6` (`$114.55/1k`).
- **`2026-12-11` to `2026-12-13` (`628` steps):** `89.11%` KV-cache hit, `8.4%` zero-cache, **`$159.64/1k`** (**`+51.2%`**, `$0.0656/1k out`).

A `2026-12-19` follow-up probe across **`7` human roots (`1,756` same-model `ctx >= 30K` inter-step transitions, `Dec 14-19`)** proved the contraction was a transient 5-day event (`Dec 11-15`) rather than a permanent policy change:

| Inter-Step Gap | `Dec 1-10` Cold (`n`) | `Dec 11-13` Cold (`n`) | `Dec 14-15` Cold (`n`) | `Dec 16-18` Cold (`n`) | Regime Verdict |
|---|---:|---:|---:|---:|---|
| `5-10m` | `6.4%` (`267`) | `15.4%` (`39`) | `18.2%` (`22`) | `4.5%` (`22`) | Recovered to `~50-60m` baseline |
| `10-15m` | `5.0%` (`100`) | `24.2%` (`33`) | `33.3%` (`9`) | `0.0%` (`18`) | `Dec 17-18`: `0/15` cold |
| `15-20m` | `14.6%` (`41`) | `63.6%` (`11`) | `66.7%` (`3`) | `0.0%` (`8`) | `Dec 17-18`: `0/6` cold |
| `20-30m` | `5.9%` (`34`) | `63.6%` (`11`) | `33.3%` (`3`) | `14.3%` (`7`) | `0-14%` cold across `10-60m` |
| `30-45m` | `9.3%` (`54`) | `100.0%` (`2`) | `100.0%` (`2`) | `0.0%` (`8`) | `Dec 17-18`: `0/6` cold |
| `45-60m` | `33.3%` (`15`) | `100.0%` (`2`) | `—` (`0`) | `0.0%` (`6`) | `Dec 17-18`: `0/6` cold |
| `>60m` | `—` | `—` | `—` | `77.8%` (`9`) | Cliff returns after `60m` |

- **Watchdog calibration decision (settled):** In `v2.0.8`, `92.6%` (`88/95`) of dispatches finished within `<= 48 min` (`>48m`: `7/95 = 7.4%`). Shortening `DurationSeconds=2880` (`48 min`) would create noisy false wakeups on healthy long waves while failing to chase transient server-side TTL dips. Keep **`DurationSeconds=2880`** unchanged as a deadlock airbag (with opportunistic cache warm-refresh under normal `~50-60 min` regimes) and document non-stationary TTL behavior honestly.

---

## 3. `Living Memory Window` Byte Composition & Pareto Closures

### 3.1 `30`-Session `Living Memory Window` Profile & `W3` (Historical Ticket 20)

Cumulative telemetry surfaced **`22` active coding mega-waves (`>60` steps)** (`v2.0.5`: `7`, `v2.0.7`: `8`, `v2.0.8`: `7`, max `175` steps) and **`7` first-ever `Execution Subagent` compactions** (`v2.0.5`: `3`, `v2.0.7`: `3`, `v2.0.8`: `1` in `2017da35`), pushing `avgCtx` to `173K-195K`, `>200K%` to `31%-39%`, and `p95` steps to `56 / 82 / 74`. In `v2.0.8`, `48/95` (`50.5%`) dispatches inherited `>100 KB` `Living Memory Window` snapshots (up to `7` pages / `235 KB`), driving a `4.9x` jump in `<=17`-step `>200K` crossings (`31.3%` vs. `6.4%`). No `>4`-iteration `shifting-error` spiral occurred (`3eddcf89`, `e434df0a`, `49075a32` all capped at `2-3` consecutive failures), and `depth=2` delegation remained `0/95`.

A `30`-session byte decomposition of exported `pages/page_*.md` isolates the true cause:
- **`Planner`:** `49.7%` (`1,018 KB`)
- **`Checkpoint Summary`:** `28.7%` (`587 KB`)
- **`Execution Report`:** `16.2%` (`332 KB`)
- **`User`:** `5.4%` (`109 KB`)

`>100 KB` `Living Memory Window` bloat stems directly from `Trunk Session` waiting until **`432K-500K`** (`8/9` explicit `/compact` calls in `CogPrism-6`, only `1` at `261K`) so one epoch accumulates `30-40` discussion turns. Under [ADR-0002](../../../docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md) Depth Matching, programmatically dropping earlier `Planner` turns inside an active epoch creates silent `fail-open` context loss—trading `~$0.06` in child input reads for `$0.15-$0.75` `Trunk Session` rework. **Disposition:** Keep `sync_memory.py` active-epoch export lossless with zero wave-slicing state machines; address at the source via **`Gemini Helium (High)`** (`-54%` repeat reads, `-40%+` output) and disciplined **`200K-250K`** (`40%-50%` UI meter) manual `/compact`.

### 3.2 Pareto Closure of [Ticket 24](../../orchestrator-v1/issues/24-v204-high-context-stdout-spills-and-markdown-reread-watch.md) (`W2`)

Across `10+` multi-hour `v2.0.4+`-`v2.0.8` sessions (`4,829` `Trunk Session` steps, exceeding the `>= 3` threshold):
- **Tail 1 (`run_command` stdout spills to `output.txt`):** `8.9%` in `v2.0.8` (`88.4%` = `145/164` from ad-hoc Python probes; `31` syntax/quoting errors in `v2.0.7`-`v2.0.8`), producing `20` follow-up `output.txt` reads (`255 KB`, costing **`~$0.09` across `3,605` steps** = `0.03%` of total spend).
- **Tail 2 (Workspace `>=10 KB` Markdown re-reads):** Excluding mandatory protocol re-reads (`SKILL.md` / `harnesses.md`), workspace `>=10 KB` reads held at `20.2-45.3/1k` (`spec.md` `16x`), with `5`-step post-compact workspace re-reads at `15.2 -> 49.9 -> 78.6 KB/ck` and full-epoch workspace re-reads at `202-211 KB/ck` during active spec revisions.
- **Disposition (`wontfix` at Pareto floor):** [SKILL.md](../../../skills/orchestrator/SKILL.md) and [harnesses.md](../../../skills/orchestrator/references/harnesses.md) already encode `<= ~8 KB` stdout caps, here-string piping, index slicing, and lazy post-compaction re-reads. Adding more prose raises fixed per-turn prompt tax beyond the `~$0.09` residual tail.

---

## 4. `2026-12-19` `Gemini Helium` Release & `invoke_subagent.Model` 21-Item Live Matrix

Following the `2026-12-18` **`Gemini Helium`** launch and host update (`2026-12-19`), `invoke_subagent.Model` expanded from `4` abstract tier aliases (`inherit | flash_lite | flash | pro`, confirmed `4`-item as of `2026-12-19 01:39` in `Wave-Delivery-0`) to a **`21`-item live `enum`** exposing exact account-catalog model and thinking-level names alongside `Orchestrator (Neon/Carbon)`.

Six live `gen_metadata` probes (`2026-12-19`) verified exact backend routing and nested-child enum parity:

| `invoke_subagent(Model=...)` Input | Probe Carrier (`TypeName`) | Actual Backend `responseModel` | `modelDisplayName` | Backend `model_enum` | Notes |
|---|---|---|---|---|---|
| `"flash_lite"` | `research` | `gemini-3.5-flash-lite` | `Gemini 3.5 Flash Lite` | `MODEL_PLACEHOLDER_M198` | Unchanged (`128K` ctx) |
| `"flash"` | `research` | `gemini-4-hydrogen-tiered-high` | `Gemini Hydrogen (High)` | `MODEL_PLACEHOLDER_M530` | Unchanged (not auto-migrated to Helium) |
| `"pro"` | `research` | `gemini-helium-tiered-xhigh` | `Gemini Helium (XHigh)` | `MODEL_PLACEHOLDER_M562` | Upgraded to Helium XHigh |
| `"Gemini Helium (High)"` | `research` | `gemini-4-helium` | `Gemini Helium (High)` | `MODEL_PLACEHOLDER_M556` | Exact routing, zero fallback |
| `"Gemini Helium (High)"` | **`self`** (`7a799dce`) | **`gemini-4-helium`** | **`Gemini Helium (High)`** | **`MODEL_PLACEHOLDER_M556`** | Real `Execution Subagent` carrier verified; `depth=1` child also sees full `21`-item `enum` (`e1c9eb46` / `7a799dce`) |
| `"Gemini Hydrogen (High)"` | `research` | `gemini-4-hydrogen` | `Gemini Hydrogen (High)` | `MODEL_PLACEHOLDER_M525` | Matches Official App `orchestratorExecutorModel` |

- **Official Native vs. `orchestrator` boundary:** Official Native Orchestrator configures Planner/Executor (`userSettings.orchestratorExecutorModel` in App, `"orchestrator": {"planner", "executor"}` in CLI over a `4`-model executor allowlist) via privileged host single-thread `exit_plan_mode` / `enter_plan_mode` hot-swapping—unavailable to pure-skill plugins ([02-exploratory-notes-and-host-probes.md](02-exploratory-notes-and-host-probes.md)). `invoke_subagent.Model`'s expanded `21`-item live `enum` satisfies *"Use options without a description only if explicitly requested by the user"* directly through static `AGENTS.md` / `GEMINI.md` rules, unlocking **`orchestrator-model:`** with zero hardcoded model allowlists.

---

## 5. `CogPrism Chamber R1` & `v2.1.0` First-Principles Consolidation

### 5.1 `CogPrism Chamber R1` (`orchestrator-v208-r1`)

- **Run summary:** `graph_mode="full"`, `277` nodes / `792` denoised edges (after pruning `2,049` noise edges across `241` groups), `1` shard (`221.7 KB`), `2` passes (`789.71s`), **`CONVERGED / ZERO_EDITS`**. Core runtime and protocol files passed with **`0` Urgent defects, `0` Cuts, and `0` F3 gates**.
- **Two verified documentation drifts fixed in `v2.1.0`:**
  - **`D-01`:** [README.md](../../../README.md) L45 and [README.zh-CN.md](../../../README.zh-CN.md) L45 stated `10 KB` pages for `sync_memory.py` instead of actual `< 40 KB` (`MAX_PAGE_BYTES = 40000` / `MAX_PAGE_LINES = 750` per [ADR-0002](../../../docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md), distinct from the historical `v1.x` `10 KB / N` shrinkage formula at L85).
  - **`D-02`:** [compact-watermark-payback.svg](../../../docs/assets/compact-watermark-payback.svg) L85 stated `"105 occurred within 1-10m sporadic backend evictions"` vs. `<10m: 101` in [15-trunk-watermark-and-manual-compact-calibration.md](15-trunk-watermark-and-manual-compact-calibration.md) (`101 + 21 + 7 + 57 = 186`).

### 5.2 First-Principles `v2.1.0` Consolidation

1. **Zero-whitelist `orchestrator-model:` SSOT:** Renamed `orchestrator-tier:` -> `orchestrator-model:` (1:1 with `invoke_subagent(Model=...)`), replacing static allowlists with the active session's live `invoke_subagent.Model` `enum` while excluding any `Orchestrator` virtual mode (`Orchestrator` or `Orchestrator (*)`) and halting fail-closed on invalid entries or conversational override attempts.
2. **`<SkillDir>` exact anchor (`W1`):** `CogPrism-6` logged `7` path-drop errors (`s=999, 1906, 2773, 4206, 5119, 5121, 5139`), including `s=5138` hitting `bind` right after `invoke_subagent` (threatening spurious child termination); anchored `<SkillDir>` in [harnesses.md](../../../skills/orchestrator/references/harnesses.md) §1 to exact `dirname(SKILL.md)` verbatim from `<skills>` (and reinforced sibling `scripts/sync_memory.py` lookup in [SKILL.md](../../../skills/orchestrator/SKILL.md)). Closed the single `1/187` `s=2774` `--artifact-dir` flag typo without an alias.
3. **`sync_memory.py` strict schema & L501 `-1` fail-closed quarantine:** Removed `_STATE_LEGACY_KEYS` / `_PENDING_LEGACY_KEYS` (`v1.x` sessions heal via `reset --purge`) and fixed `extract_system_report` (`retired_subagent_max_step.get(sender, -1)` instead of `step_idx`), closing a silent `fail-open` bug for unregistered retired senders.
4. **Gate 3(b) `check-origin` de-redundancy:** Empirical audit showed `CogPrism-6` ran `36` `check-origin` calls across `27` compactions (`9` intra-epoch repeats, `6/7` path crashes on `check-origin`), while UI fork `195089f8` proved `state.json` is copied on UI forks. Tightened Gate 3(b) to run `check-origin` at most once per compacted epoch and allow skipping it only when `sync` is the immediate first mutating/state CLI (never before `kill`, `reset`, Route 1 `[plan review]`, or multi-step investigation).
5. **Runtime & always-on slimming (`-18.8%` runtime / `-29.3%` to `-34.3%` thin pointer):** Slimmed the always-on `## Orchestrator` thin pointer to `544 B` EN / `532 B` ZH (from `769 B` / `810 B`, `< 1,000 B` gate), tightened [SKILL.md](../../../skills/orchestrator/SKILL.md) (`13,956 B`) and [harnesses.md](../../../skills/orchestrator/references/harnesses.md) (`11,827 B`, removing §5 `Future Client Adapter Seam` and §3 benchmark narrative), aligned [ADR-0005](../../../docs/adr/0005-universal-native-subagent-carrier-and-swarm-deference.md), and replaced brittle historical-prose contract tests with `6` structural/safety invariants in [test_package_contracts.py](../../../tests/test_package_contracts.py).

### 5.3 Closing `CogPrism Chamber` Audit (`orchestrator-v210-closing-r1`)

- **Run summary:** `graph_mode="full"`, `1` shard (`187.9 KB` graph), `2` passes (`814.77s`), **`CONVERGED / ZERO_EDITS`**.
- **Verification posture:** `0` Urgent defects, `0` Cuts, `0` F3 gates, and `34/34` unit and contract tests passing.
- **Single Low polish finding fixed (`D-01`):** Corrected the earlier `< 500 B` thin-pointer claim to the exact measured `544 B` EN / `532 B` ZH (`-29.3%` / `-34.3%` from `769 B` / `810 B`, `< 1,000 B` gate) in [CHANGELOG.md](../../../CHANGELOG.md) and this ledger.
