<div align="center">

<img src="docs/assets/hero-banner.svg" alt="Dual-Brain Orchestrator" width="100%" />

<p>
  <a href="https://github.com/titicheck/dual-brain-orchestrator/releases/tag/v2.2.1"><img src="https://img.shields.io/badge/release-v2.2.1-2ea44f?style=flat-square&logo=github" alt="Release v2.2.1" /></a>
  <a href="https://github.com/titicheck/dual-brain-orchestrator/actions/workflows/test.yml"><img src="https://img.shields.io/github/actions/workflow/status/titicheck/dual-brain-orchestrator/test.yml?branch=main&style=flat-square&logo=githubactions&logoColor=white&label=tests" alt="Tests" /></a>
  <a href="skills/orchestrator/scripts/sync_memory.py"><img src="https://img.shields.io/badge/python-3.10%2B%20stdlib%20(zero%20deps)-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+ Stdlib" /></a>
  <a href="plugin.json"><img src="https://img.shields.io/badge/antigravity-pure--skill-6E56CF?style=flat-square" alt="Antigravity Pure-Skill" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="License MIT" /></a>
</p>

<p>

**English** | [简体中文](README.zh-CN.md)

</p>

<p>
  <a href="#why-dual-brain">Why Dual-Brain</a> ·
  <a href="#dual-brain-vs-official-native-orchestrator">Full Comparison</a> ·
  <a href="#when-to-use-which">When to Use Which</a> ·
  <a href="#core-capabilities">Capabilities</a> ·
  <a href="#benchmarks-and-cost-breakdown">Benchmarks</a> ·
  <a href="#best-practices-for-active-watermark-control">Best Practices</a> ·
  <a href="#quick-start">Quick Start</a>
</p>

</div>

> [!TIP]
> **TL;DR:** Any Antigravity single-model session can run **Plan-and-Execute** dual-model orchestration with **34%–84% lower quota spend**, **~95% warm KV-cache hit**, **near-zero child compactions (~1.1% across 613 runs)**, and **zero runtime dependencies**—simply by keeping a frontier `Trunk Session` warm for planning/review and dispatching every execution wave to a fresh stateless `Execution Subagent`.

---

## Why Dual-Brain

![Architecture Comparison](docs/assets/architecture-vs-official.svg)

Same-thread model hot-swapping (`Frontier -> Fast Tier -> Frontier` inside one conversation) invalidates the active KV-cache prefix on every switch (**69.7%–75.1% uncached tokens**), bloating context to **264K avg** and forcing **69–89s compaction freezes** every **44–58 steps**.

**Dual-Brain Orchestrator** eliminates cache thrashing with a strict stateless isolation loop (`N_max = 1`):

1. **Read-Only `Trunk Session` (Left Brain):** Investigates read-only using `Read-Discipline` (**-53% read bytes**), stays warm in KV-cache (**94.7%–96.9%** hit rate), and never edits files directly.
2. **Lossless `Living Memory Window` (`37–436 ms`):** A pure Python stdlib script (`sync_memory.py`) exports bounded `< 40 KB` (`<= 750` lines) context pages strictly from the active non-compacted epoch—never exporting stale `<plan>` bodies or bloated tool output.
3. **Stateless `Execution Subagent` (Right Brain, `orchestrator-model:`):** Boots fresh in `~3.9s` on any non-Orchestrator model in `invoke_subagent.Model` (e.g., `Gemini Helium (High)` or `flash`) with zero planning confirmation bias, executes one self-contained five-section `<plan>` cleanly (**119K–131K** baseline / **173K–195K** heavy multi-hour waves), and obeys calibrated deadlock airbags.
4. **Tier-1 Footprint Verification:** `Trunk Session` treats every returned `<report>` as untrusted data and verifies workspace impact via lightweight `git status --short` / `git diff --stat` checks before advancing or closing.

---

## Dual-Brain vs Official Native Orchestrator

A transparent, end-to-end 13-dimension engineering comparison against Antigravity's built-in **Official Native Orchestrator**:

| Dimension | Dual-Brain Orchestrator (`v2.2.1`) | Official Native Orchestrator |
|---|---|---|
| 🎯 **1. Model Availability & Positioning** | Works in **any** Antigravity single-model session—unlocking dual-model Plan-and-Execute even for frontier models without a built-in native orchestrator mode. | Available only on host-curated built-in profiles (`Orchestrator (Neon)` / built-in plan modes). |
| 🧠 **2. Architecture & KV-Cache Physics** | Separate `Trunk Session` (Frontier, zero edits) + fresh stateless `Execution Subagent` (`N_max = 1`). Trunk KV-cache hit reaches **94.7%–96.9%** with **~0%** cross-model switch thrash. | Same-thread hot-swap invalidates the active KV-cache prefix on every model switch (**69.7%–75.1%** uncached tokens per switch; **89.2%** overall hit rate). |
| 💰 **3. Quota & Cost Efficiency** | **-43% to -48%** same-task spend vs. Plain Frontier (`$56.3` vs `$98.1` `1x`; `$88.6` vs `$171.8` `2x` stress lens); **-31% to -34%** vs. Official Native in multi-hour & live core runs (`$66.2–$68.1`); **-45% to -84%** on Turn 2+ follow-ups. | **-7%** at `1x` flat pricing (`$91.0`) and only **-1%** under `>200K` `2x` tiered stress (`$169.8` vs `$171.8`), because switch cache misses erase Flash savings. |
| ⚡ **4. Compaction & Stream Stability** | **119K–131K** avg execution context & **0** child compactions (`v2.0.1`–`v2.0.2` baseline; cumulative `613` runs: **7** child compactions = **1.14%**, **173K–195K** heavy waves), **3.5m** vs **17.9m** freeze / 1k steps, and **0** stream timeouts. | **264K** avg context (`65% >200K`), compacts every **44–58** steps (**69–89s** freeze each), with **31** observed stream retries/timeouts in multi-hour runs. |
| 🔍 **5. Mutual Verification (Anti-Bias)** | Fresh worker has zero planning confirmation bias and verifies `<plan>` against live files/tests before editing; `Trunk` verifies every `<report>` as untrusted data. | Same-thread execution directly inherits planning bias inside one shared context. |
| 🔒 **6. Execution Model Governance** | Target-workspace static `orchestrator-model:` locking across **any non-Orchestrator model** in live `invoke_subagent.Model` `enum` (ignoring sibling workspaces & plugin `rules/`; 2-stage final-value validation; differing multi-target models split into sequential waves, intra-workspace/coupled conflicts halt fail-closed; chat never overrides). | Global App/CLI Executor selection over a fixed 4-model allowlist with no per-repository static override. |
| 🗂️ **7. Memory & Rewind Quarantine** | Bounded `Living Memory Window` (`pages/page_*.md`) quarantines UI rewinds (`cmd_reset` `-1` watermark) and keeps active-epoch context crisp without child log pollution. | Relies on a single linear conversation transcript subject to lossy host compaction. |
| 🛡️ **8. Deadlock Airbags & Fault Recovery** | **3-layer airbags:** `1,724`-command calibrated `NotificationTimeoutSeconds` (`60 / 180–300 / 600–1200s`), Windows `ProcessPoolExecutor` `<ArtifactDir>/scratch/` guard, `2880s` outer watchdog, plus self-healing Active-Child Teardown (watchdog cancel + kill + reset) on quota/API errors. | Host-managed turn lifecycle without user-configurable timeout tiers, Windows stdin multiprocessing guards, or automatic state recovery after API aborts. |
| 📏 **9. Read-Discipline & Ownership** | Built-in `Read-Discipline` (**-53%** Trunk read bytes via targeted slicing & read-only projections) plus strict `Command Ownership` (never yielding with running background tasks/subagents). | No explicit Trunk read-budget discipline or synchronous read-only extraction guard. |
| 🤝 **10. Global Coexistence** | Unconditionally defers to Official Native (`exit_plan_mode` / `enter_plan_mode`) and `/swarm`; zero overhead on pure Q&A; orthogonal to `research`, `code-review`, and `Isolated Subagent`s. | Built-in mode selected per session via the host model/mode picker. |
| 💬 **11. Non-Blocking Discussion & Cache Keepalive** | After `bind`, `Trunk Session` returns to idle immediately: ask Q&A, brainstorm architecture, or plan next waves with zero CLI/disk overhead—organically warm-refreshing the non-stationary KV-cache TTL (**~50–60 min** normal baseline; transient `Dec 11–15` `~15m` shift recovered `Dec 16–18`) while writes stay serialized (`N_max = 1`). | Single-thread execution locks the whole conversation; mid-run Q&A or architecture brainstorming requires waiting or interrupting execution. |
| 🎨 **12. Interactive Canvas UX & Turn-1 Micro-Edits** | ⚠️ *(Trade-off)* Isolated child execution does not stream live inline diffs on the main canvas; pays `~$0.04–$0.07` (`+25–40s`) spawn overhead on Turn-1 `1–2`-line empty-session edits. | ✅ **Wins on Turn-1 micro-edits & live canvas UX:** renders inline diffs directly in the main chat and supports native interactive UI plan prompts (`exit_plan_mode`). |
| 📦 **13. Runtime Footprint & Portability** | **8 allowlisted files**, `< 1 KB` global rule snippet, **zero** third-party dependencies (`Python 3.10+` stdlib), and isolated client boundary (`harnesses.md`) for future Codex / Claude Code adapters. | Closed host-native implementation coupled to Antigravity client releases. |

---

## When to Use Which

| ✅ Choose **Dual-Brain Orchestrator** when... | ⚡ Choose **Official Native Orchestrator** when... |
|---|---|
| You run **multi-wave implementations, refactors, debugging, or Turn 2+ iterative follow-ups** and want **34%–84% lower quota burn**. | You want **live inline diffs streamed directly on the main chat canvas** or native interactive `exit_plan_mode` UI plan cards. |
| Your preferred frontier model **does not ship** with Official Native Orchestrator support. | You are making a **one-off 1–2 line micro-edit** in a brand-new empty chat where cold-spawning a child adds unnecessary overhead. |
| You want **per-repo static model control** (`orchestrator-model: Gemini Helium (XHigh)` on complex repos, `Gemini Helium (High)` or `flash` elsewhere) and **near-zero child compactions (~1.1%)**. | Your session is already running cleanly on a native built-in `Orchestrator` profile (Dual-Brain auto-defers automatically!). |

---

## Core Capabilities

- **Stateless Always-New Dispatch (`N_max = 1`):** Every wave runs in a fresh `Execution Subagent` with full `~8.6–8.8 KB` `<plan>` fidelity—eliminating `10 KB / N` compaction shrinkage and multi-turn child drift.
- **3-Layer Deadlock Airbags:**
  - *Inner Command Timeout:* Empirically calibrated `NotificationTimeoutSeconds` (`60s` probes, `180–300s` unit tests, `600–1200s` heavy suites from `1,724` real commands) with single-check `manage_task(Action="status")` inspection—never polling loops.
  - *Windows Multiprocessing Guard:* Bans `multiprocessing` / `ProcessPoolExecutor` via `-c` or stdin pipes on Windows in favor of self-cleaning `<ArtifactDir>/scratch/` scripts guarded by `if __name__ == "__main__":`.
  - *Outer Watchdog (`2880s` / `48 min`):* Armed automatically on `bind` (`TimerCondition=<conversationId>`), calibrated as a deadlock airbag (with opportunistic warm-refresh under normal `~50–60 min` TTL regimes) with symmetric cancellation and stale-timer filtering.
- **Self-Healing Recovery:** Confirmed quota/API aborts automatically cancel armed watchdogs, terminate idle aborted workers, and `reset` state cleanly so Turn N+1 resumes without wedging; post-`§4` `transcript.jsonl` salvage prevents duplicate non-idempotent commits or pushes.
- **Trunk `Read-Discipline`:** Investigates read-only *before* `sync` using targeted line slices and synchronous bounded read-only projections—cutting Trunk read volume by **53%** without external tool dependencies.
- **Zero-Dependency Pure-Skill Runtime:** Just `SKILL.md`, two reference contracts, and `sync_memory.py` (`Python 3.10+` stdlib, `37–436 ms` CLI latency, fail-closed JSONL EOF parsing across `\n` / `\r\n` / bare `\r`).

---

## Benchmarks and Cost Breakdown

![Same-Task 3-Way Cost Breakdown](docs/assets/cost-breakdown-3way.svg)

*Normalized per 1,000 engineering steps (`~1.48M` output tokens) under **natural auto-compaction (without proactive manual `/compact`)**. Plain Single-Model pays Frontier rates on every execution step; Official Native loses nearly all Flash savings under a high-context `>200K` `2x` stress-test pricing lens (`$169.8` vs `$171.8`) due to cross-model switch cache misses. Dual-Brain isolates Left (`Trunk`: `$36.6` 1x / `$65.6` 2x) from Right (stateless `Flash`: `$19.7` 1x / `$23.0` 2x) to cut total spend by **43%–48%**. (Note: production frontier tiers run `512K` flat pricing with zero `>200K` `2x` step-up; the right panel isolates high-context switch-miss impact under a `2x` stress lens.)*

![Dual-Brain vs Official Benchmark](docs/assets/benchmark-vs-official.svg)

<details>
<summary>Empirical Telemetry Summary &amp; Research Reports</summary>

- **Corpus Scale:** `281` baseline trajectories (`17,414` steps), `314` measured Official Native cross-model switches, `220+` core stateless dispatches (`7,150` core steps), `19` clean `v2.0.x` Trunk sessions (`7,240` steps, `513` dispatches) for watermark calibration, plus the full-corpus `v2.0.0`–`v2.0.8` audit (`4,894` conversations, `44,375` deduplicated human steps, `613` cumulative dispatches, `262` duration CDF samples, `1,724` command timings, and `1,756` `Dec 14–19` TTL transitions).
- **Live Stateless Performance (Natural Auto-Compaction):** `v2.0.1`–`v2.0.2` baseline achieved `94.7%–95.5%` aggregate hit (`96.9%` peak Trunk hit), **119K–131K** avg Right-Brain context (`0.0% >300K`), **0** child compactions, **0** stream timeouts, and **`$68.1` vs `$98.1`** (`-31%`) normalized `1k`-step core spend vs. Official Native. Across all **`613` cumulative `v2.0.0`–`v2.0.8` dispatches**, child compactions totaled **7 (`1.14%`)**, heavy multi-hour waves ran **173K–195K** avgCtx (`3.5m` vs `17.9m` freeze/1k), and `Dec 11–15` showed transient server KV-cache TTL contraction (`~50m -> ~15m`) that fully recovered to `~50–60 min` by `Dec 16–18`.
- **Archived Research Ledgers:**
  - [.scratch/archive/research/03-ab-benchmark-and-kv-cache-telemetry.md](.scratch/archive/research/03-ab-benchmark-and-kv-cache-telemetry.md) — Same-task A/B benchmark & switch-miss telemetry
  - [.scratch/archive/research/05-production-telemetry-ttl-and-lifecycle-audit.md](.scratch/archive/research/05-production-telemetry-ttl-and-lifecycle-audit.md) — Production TTL & lifecycle audit
  - [.scratch/archive/research/06-v2-stateless-benchmark-and-pareto-evaluation.md](.scratch/archive/research/06-v2-stateless-benchmark-and-pareto-evaluation.md) — `v2.0` stateless benchmark & 10-scenario Pareto evaluation
  - [.scratch/archive/research/11-v1-to-v205-archived-telemetry-and-negative-results.md](.scratch/archive/research/11-v1-to-v205-archived-telemetry-and-negative-results.md) — Archived `v1.x -> v2.0.5` telemetry & negative results
  - [.scratch/archive/research/14-v207-ticket27-deadlock-airbags-chamber-audit.md](.scratch/archive/research/14-v207-ticket27-deadlock-airbags-chamber-audit.md) — `v2.0.8` deadlock airbags, TTL curve & `1,724`-command calibration
  - [.scratch/archive/research/15-trunk-watermark-and-manual-compact-calibration.md](.scratch/archive/research/15-trunk-watermark-and-manual-compact-calibration.md) — `19`-session Trunk watermark calibration, manual `/compact` replay (`-30%` to `-36.5%`), and Denominator Paradox
  - [.scratch/archive/research/16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md](.scratch/archive/research/16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md) — `613`-dispatch full-corpus telemetry, `Dec 11–18` TTL shift & recovery, `Gemini Helium` 21-item live matrix, and `CogPrism Chamber R1` consolidation

</details>

---

## Global Compatibility and Coexistence

Configure once globally—`orchestrator` activates only when safe and stays invisible everywhere else:

| Session / Feature | Behavior When Enabled Globally | Interference / Overhead |
|---|---|---|
| **Official Native `Orchestrator`** (`Orchestrator (Neon)` / built-in plan modes exposing `exit_plan_mode` / `enter_plan_mode`) | Unconditional auto-deference | **Zero** (`sync_memory.py` never runs; zero spawned workers) |
| **`/swarm` Multi-Agent Workflows** | Silent auto-deference outside single-model sessions (including headerless forked workers) | **Zero** (coexists cleanly alongside `/swarm`) |
| **Pure Q&A & Read-Only Code Reviews** | Answered directly inside `Trunk Session` | **Zero** CLI calls, zero disk writes, zero subagents |
| **Other Native Subagents** (`research`, `code-review`, plugin workers, `Isolated Subagent`s, in-plan slices) | Strictly orthogonal routing and execution | **Zero** `Living Memory Window` injection; completely untouched by `orchestrator-model:` |

---

## Quick Start

### 1. Install (`v2.2.1` Pure-Skill Package)

**Option A — Download Release Archive (Recommended):**
Grab [`orchestrator-v2.2.1.zip`](https://github.com/titicheck/dual-brain-orchestrator/releases/download/v2.2.1/orchestrator-v2.2.1.zip) (`8` allowlisted runtime files) from [Releases](https://github.com/titicheck/dual-brain-orchestrator/releases/tag/v2.2.1) and extract it to `~/.gemini/config/plugins/orchestrator`.

**Option B — Clone from GitHub:**

```bash
git clone https://github.com/titicheck/dual-brain-orchestrator.git ~/.gemini/config/plugins/orchestrator
```

*(Or run `agy plugin install <path>`, copy `skills/orchestrator` into your skills directory, or simply type `/orchestrator` in any unconfigured chat to run on built-in default `flash`. When syncing a local dev clone into `~/.gemini/config/plugins/orchestrator`, copy only the 8-file runtime allowlist—`plugin.json`, `README.md`, `README.zh-CN.md`, `CHANGELOG.md`, and `skills/orchestrator/`—so `agy plugin validate --strict` passes with zero warnings.)*

### 2. Enable Globally (`< 1,000` bytes)

Add this exact snippet once to your shared `AGENTS.md` or `~/.gemini/GEMINI.md` (individual projects need zero configuration):

```markdown
## Orchestrator

Load `orchestrator` (`SKILL.md`) only in top-level human-originated (including post-compaction) single-model sessions—without exact lowercase `exit_plan_mode`/`enter_plan_mode` and outside `/swarm`—when planning or executing tasks that modify files, state, or external side effects, or when handling a bound `Execution Subagent` report. Lock `Execution Subagent` to static `orchestrator-model:` rules (conversational requests never override it; resolution & fail-closed rules live in `SKILL.md`).

orchestrator-model: flash
```

### 3. Target-Workspace / Global Model Override (Optional)

Precedence (highest to lowest): current target-workspace `<RULE[...]>` (skipped when there is no target workspace; sibling-workspace and plugin `rules/` blocks are ignored) > direct global `~/.gemini/GEMINI.md` (after `@[...]`) > `@[...]`-imported shared rules > default `"flash"` (conversational requests never override it). Write a standalone non-fenced `orchestrator-model: <value>` line (empty or malformed values fail closed in Stage 2; 2-stage validation checks only the final winning value against live `invoke_subagent.Model` `enum`, excluding `Orchestrator` virtual modes; empty/invalid/excluded winners or unavailable/empty `enum` halt fail-closed). Differing effective models across targets default to sequential single-target waves; intra-workspace distinct-block conflicts or coupled multi-target dispatches halt fail-closed:

```markdown
orchestrator-model: Gemini Helium (High)
```

---

## Best Practices for Active Watermark Control

![Manual /compact Payback Curve](docs/assets/compact-watermark-payback.svg)

Because `Trunk Session` holds only high signal-to-noise architectural decisions, `<plan>` contracts, and distilled `<report>` summaries (zero raw tool dumps or file reads), manual `/compact` preserves architectural truth far better than Official Native's noisy single thread—and grows back slowly.

Across `19` clean `v2.0.x` Trunk sessions (`7,240` steps, `513` dispatches; [full calibration ledger](.scratch/archive/research/15-trunk-watermark-and-manual-compact-calibration.md)), higher watermarks yield monotonically greater single-compact payback (`+$0.046` at `150K` -> `+$0.136` at `200K` -> `+$0.226` at `250K` -> `+$0.316` at `300K` -> `+$0.496` at `400K`, breaking even in `3.3–6.0` warm steps once context crosses `>= 200K`). Use these **open-ended minimum floors**—never a closed range or rigid upper cap:

- **Avoid compacting `<= 100K`:** Each `/compact` pays a fixed `~7,946`-output-token + `~30.1K` cold-reload tax (`~$0.18–$0.24`), producing a net loss (`-$0.044` to `-$0.080`) even if a cold start occurs immediately afterward.
- **`>= 150K` Empirical Break-Even Floor (Pre-Break Rule):** Whenever context is `>= 150K` (`8.1`-step warm payback) and you plan a `>45 min` break, run `/compact` before stepping away—pushing headline cache hit to **`95.95%`** and cutting Trunk spend **`-14.4%`**.
- **`>= 200K` / `>= 250K+` (`>= 40%–50%` on Antigravity's native UI context-meter) Open-Ended Golden Floor:** Once context crosses **`>= 200K`**—and especially **`>= 250K+`**—any milestone compaction yields high and monotonically rising payback (`+$0.136` at `200K` -> `+$0.226` at `250K` -> `+$0.316` at `300K` -> `+$0.496` at `400K`, breaking even in **`3.3–6.0` warm steps**, with **no upper cap**). In 19-session replay, compacting at milestones once above `>= 200K` / `>= 250K+` cuts an additional **`31.7%–36.5%`** off Trunk spend (`$511.33–$475.07` vs `$748.40`) and up to **`-33.3%`** off uncached tokens, neutralizing the `>= 200K` high-watermark cold starts that accounted for **`43.6%`** of all natural-run uncached input across just `1.7%` of steps.

> **Cache Hit-Rate Denominator Paradox:** Lowering bloated `300K–500K` cached reads (`2,033.6M` prompt tokens) back down to the `30.1K` post-compact base once context crosses `>= 200K` / `>= 250K+` (`842.1M–1,012.9M` total prompt) cuts real dollar spend **`-31.7%` to `-36.5%`** and uncached tokens down to **`59.1M–63.0M`**, even though headline `Hit%` looks slightly lower (`93.0%–93.8%` vs `95.6%`) simply because the cached-read denominator shrank by more than half.

---

## Limitations and Honest Boundaries

- **Backend Implicit KV-Cache TTL Physics (Non-Stationary):** Normally holds **`~50–60 min`** (`Dec 16–18` `10–60m`: `0%–14%` cold vs. `>60m`: `77.8%` cold), though transient server-side contractions occur (observed `Dec 11–15` shifting to `~15 min`). The plugin keeps the outer watchdog at **`2880s` (`48 min`)** as a deadlock airbag (warm-refreshing long waves under normal regimes without noisy false wakeups); before deliberate `>30 min` breaks or major milestones, run `/compact` to cut cold-reload cost by `~90%` (DIY keepalive heartbeats remain intentionally rejected as net-negative).
- **Antigravity-Only Today:** Currently targets Antigravity exclusively (`invoke_subagent`, `manage_subagents`, `schedule`, `transcript*.jsonl`). Adapters for **Codex** (`spawn_agent`), **Claude Code** (`Agent`), and other agent harnesses are **not yet implemented** (client isolation lives in the clean file split between harness-neutral [execution-protocol.md](skills/orchestrator/references/execution-protocol.md) and Antigravity-specific [harnesses.md](skills/orchestrator/references/harnesses.md)).
- **Host Physical UX Ceilings:** No live inline child diffs on the main chat canvas during execution, no mid-flight soft `[plan review due]` interrupts without cancelling/waiting, and no persistent local daemons or dev servers outliving a single dispatch.
- **First-Turn Empty-Session Micro-Edit Overhead:** On a brand-new empty session, a trivial `1–2`-line edit pays fixed `sync` + `SPAWN_NEW` + `[plan review]` overhead (`~$0.04–$0.07`, `+25–40s`); net savings begin immediately from Turn 2 onward once session context reaches `>= 2.8 KB`.

---

<details>
<summary>Architecture, Automated Tests &amp; Live Verification (Seam 2B)</summary>

### Package Map

- [skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md) — `Trunk Session` control loop, Entry Gate, Three-Way Routing, `Read-Discipline`, Planning & `[plan review]`.
- [skills/orchestrator/references/execution-protocol.md](skills/orchestrator/references/execution-protocol.md) — Harness-neutral single-phase `Execution Subagent` contract.
- [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md) — `# Antigravity Runtime Bindings` (`invoke_subagent`, `manage_subagents`, `schedule`, `sync_memory.py` CLI), separated cleanly from harness-neutral `execution-protocol.md`.
- [skills/orchestrator/scripts/sync_memory.py](skills/orchestrator/scripts/sync_memory.py) — Zero-dependency Python 3 stdlib CLI (`check-origin`, `sync`, `bind`, `reset`; `37–436 ms`).

### Automated Tests

```powershell
py -3 -m unittest discover -s tests -v
```

*(POSIX: `python3 -m unittest discover -s tests -v` — automated contract and unit tests covering UTF-8/LF hygiene, origin anti-spoofing, pagination bounds, deadlock airbags, and adoption snippet parity.)*

### `Seam 2B` -- Antigravity Live Smoke Verification Checklist

1. **Unconditional Native Deference**: In an `Orchestrator (Neon)` / built-in plan session exposing exact lowercase `exit_plan_mode` / `enter_plan_mode`, confirm native same-thread hot-swap runs untouched with zero `sync_memory.py` calls or spawned `Execution Subagent`.
2. **Non-Recursion, Post-Compaction Q&A & Routing**: Confirm `check-origin` keeps child subagents (`"SUBAGENT"` / `"UNKNOWN"`) single-phase, post-compaction pure Q&A executes zero CLI/disk writes, and non-bound subagent replies stay on `Trunk Session`.
3. **Static Model Lock & Continuity**: Confirm shared-rule adoption and `/orchestrator` scope strictly to target-workspace `<RULE[...]>` + `<RULE[user_global]>` (ignoring sibling workspaces and plugin `rules/`), validate only the final winning `orchestrator-model:` (e.g. `Gemini Helium (High)`, `pro`, or default `"flash"`), fail closed on unavailable/empty `enum`, empty/invalid/excluded winners, or intra-workspace/coupled conflicts, split differing workspace models into sequential single-target waves, and preserve Approve-First / cancel / `[plan review]` across compactions.
4. **Orthogonal Native Subagents**: Confirm `Isolated Subagent`s (`research`, `code-review`, plugin workers) and in-plan child subagents receive zero `Living Memory Window` injection and remain untouched by `orchestrator-model:`.

### Documentation & License

- [CHANGELOG.md](CHANGELOG.md) | [GLOSSARY.md](GLOSSARY.md) | [docs/adr/](docs/adr/0001-unified-subagent-report-return-into-plan-review.md) | [.scratch/archive/research/](.scratch/archive/research/06-v2-stateless-benchmark-and-pareto-evaluation.md) | [LICENSE](LICENSE)

</details>
