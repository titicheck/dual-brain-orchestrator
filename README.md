# Dual-Brain Orchestrator

English | [简体中文](README.zh-CN.md)

[![Version v2.0.7](https://img.shields.io/badge/version-v2.0.7-blue.svg)](CHANGELOG.md)
[![Tests](https://github.com/titicheck/dual-brain-orchestrator/actions/workflows/test.yml/badge.svg)](https://github.com/titicheck/dual-brain-orchestrator/actions/workflows/test.yml)
[![Python 3 Stdlib](https://img.shields.io/badge/python-3.10%2B%20stdlib%20%28zero%20deps%29-3776AB.svg)](skills/orchestrator/scripts/sync_memory.py)
[![Antigravity Pure-Skill](https://img.shields.io/badge/antigravity-pure--skill-6E56CF.svg)](plugin.json)
[![License MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Stateless Plan-and-Execute dual-model orchestration for **Antigravity single-model sessions** -- keeping a frontier `Trunk Session` warm in KV-cache while dispatching each execution wave to a fresh stateless `Execution Subagent` for **34%-84% lower quota** with zero runtime dependencies.

---

## How It Works

![Architecture Comparison](docs/assets/architecture-vs-official.svg)

- **Warm, Zero-Edit `Trunk Session`:** Investigates read-only, authors self-contained five-section `<plan>` dispatches, and verifies every `<report>` via lightweight Tier-1 footprint checks (`git status --short` / `git diff --stat`) without hot-swapping models in the same thread.
- **Stateless `Execution Subagent` (`N_max = 1`):** Each dispatch boots fresh (`~3.9s`), reads the lossless active-epoch `Living Memory Window` snapshot (`37-436 ms`), and runs single-phase -- preventing multi-dispatch compaction truncation and cross-model KV-cache thrashing.

---

## Performance & Cost Comparison

![Same-Task 3-Way Cost Breakdown](docs/assets/cost-breakdown-3way.svg)

*Plain Single-Model pays Frontier rates on every execution step, while Official Native loses nearly all Flash savings under a legacy/stress-test `>200K` `2x` tiered-pricing lens (`$169.8` vs `$171.8`) due to cross-model switch cache misses; Dual-Brain isolates Left (`Trunk Session`: `$36.6` 1x / `$65.6` 2x) from Right (stateless `Flash`: `$19.7` 1x / `$23.0` 2x) to cut total spend by **43%-48%** (verified telemetry includes real >300s implicit KV-cache TTL cold reloads; note Gemini 4 Neon/Hydrogen/Carbon run `512K flat1m` pricing in production with zero `>200K` `2x` step-up per [docs/research/07](docs/research/07-v2-live-production-telemetry-and-l0-5-validation.md) and [09](docs/research/09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md)).*

![Dual-Brain vs Official Benchmark](docs/assets/benchmark-vs-official.svg)

| Dimension | Dual-Brain Orchestrator | Official Native Orchestrator |
|---|---|---|
| **Quota & Cost Rate** | **-43% to -48%** same-task spend vs Plain Frontier; **-34%** historical `L0-4` (`v1.1.1`) multi-hour (`$66.2` vs `$100.8` `1x`); **-45% to -84%** ongoing Turn 2+ follow-ups; **-47% to -54%** under legacy/stress-test `>200K` `2x` tiered lens (Gemini 4 Neon/Hydrogen/Carbon run `512K flat1m` with `0` `2x` step-up) | **-7%** at `1x` (`$91.0`) and only **-1%** under legacy/stress-test `>200K` `2x` lens (`$169.8`) because switch cold misses wipe out cheaper Flash execution |
| **KV-Cache & Context Control** | Historical `L0-4` (`v1.1.1`) **95.0%** session KV-cache hit; live stateless `v2.0.1` Full-Tree **91.55%** (`Right_Brain` **130.7K** avg / **16.7%** `>200K`, `161` dispatches) -> `v2.0.2` Core **94.61%** (`Right_Brain` **118.8K** avg / **0.0%** `>300K`); `v2.0.4` `be3088ce` `Trunk` **96.87%** (`0` child compactions) ([07](docs/research/07-v2-live-production-telemetry-and-l0-5-validation.md), [09](docs/research/09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md), [11](docs/research/11-v1-to-v205-archived-telemetry-and-negative-results.md)) | **89.2%** session cache hit; **69.7%-75.1%** uncached tokens on cross-model switch; **264K** avg context (`65%` `>200K`) |
| **Speed & Stream Stability** | Historical `L0-4` (`v1.1.1`): **1 / 134** compactions; live stateless `v2.0.x`: **1 / 159.8** (`v2.0.1`) -> **8 / 1,378** (`v2.0.2`), **0** child compactions (`v2.0.1-v2.0.4`), **0** timeouts (**15-25 min / 1k steps** faster), `3.9s` cold subagent boot | Compacts every **44-58** steps (**69-89s** freeze each) with **31** observed stream retries/timeouts |
| **Mutual Plan / Execute Checking** | Fresh stateless `Execution Subagent` has zero planning confirmation bias and verifies `<plan>` assumptions against live files/tests before editing; `Trunk Session` gates every `<report>` as untrusted data | Same-thread execution inherits planning bias directly inside one shared context |
| **Static Tier Lock & Architecture** | Static `orchestrator-tier:` lock (`flash` / `pro` / `flash_lite` / `inherit`) with per-project override; stateless worker seam ready for future cross-client adapters | Fixed host-managed model pairing with no per-repo static tier rule |

---

## Limitations & Current Boundaries

- **Google Backend `~300s` (5-Minute) Implicit KV-Cache TTL:** Pre-`2026-11-21` telemetry showed implicit KV-cache dropping past **`~300s`** (`~50%` at `5-10 min`, `~35%-41%` at `10-30 min`, `< 4%` past `30 min`). Following the `2026-11-21` server-side TTL shift, `5-30 min` hit rates rose to **`88.3% / 83.9%`** ([docs/research/07](docs/research/07-v2-live-production-telemetry-and-l0-5-validation.md)) and **`93.0% / 94.2%`** ([docs/research/09](docs/research/09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md)), concentrating cold reloads mainly in `>30 min` breaks (tip: run `/compact` before long breaks or between major milestones to cut cold-reload spend by `~90%`; DIY keepalive heartbeats are intentionally rejected as net-negative).
- **Antigravity-Only Today (No Codex / Claude Code Adapter Yet):** Currently targets Antigravity exclusively (`invoke_subagent`, `manage_subagents`, `transcript.jsonl`). Adapters for **Codex** (`spawn_agent`), **Claude Code** (`Agent`), and other agent harnesses are **not yet implemented** (the client boundary is isolated in [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md)).
- **Host Physical UX Ceilings:** No live inline child diffs on the main chat canvas during execution, no mid-flight soft `[plan review due]` interrupts without cancelling/waiting, and no persistent local daemons or dev servers outliving a single dispatch.
- **First-Turn Empty-Session Micro-Edit Overhead:** On a brand-new empty session, a trivial `1-2`-line edit pays fixed `sync` + `SPAWN_NEW` + `[plan review]` overhead (`~$0.04-$0.07`, `+25-40s`); net savings begin immediately from Turn 2 onward once session context reaches `>= 2.8 KB`.

---

## Global Compatibility & Coexistence

Install once globally -- `orchestrator` activates only when safe and stays invisible everywhere else:

| Session / Feature | Behavior When Enabled Globally | Interference / Overhead |
|---|---|---|
| **Official Native `Orchestrator`** (`Orchestrator (Neon)` / `Carbon` / `Argon` exposing `exit_plan_mode` / `enter_plan_mode`) | Unconditional auto-deference | **Zero** (`sync_memory.py` never runs; zero spawned workers) |
| **`/swarm` Multi-Agent Workflows** | Silent auto-deference outside single-model sessions | **Zero** (coexists cleanly alongside `/swarm`) |
| **Pure Q&A & Read-Only Code Reviews** | Answered directly inside `Trunk Session` | **Zero** CLI calls, zero disk writes, zero subagents |
| **Other Native Subagents** (`research`, `code-review`, `egm-*` `Isolated Subagent`s, in-plan parallel slices) | Strictly orthogonal routing and execution | **Zero** `Living Memory Window` injection; completely untouched by `orchestrator-tier:` |

---

## Quick Start

### 1. Install (Pure-Skill Package)

```bash
git clone https://github.com/titicheck/dual-brain-orchestrator.git ~/.gemini/config/plugins/orchestrator
```

*(Or run `agy plugin install <path>`, copy `skills/orchestrator` into your skills directory, or simply type `/orchestrator` in any unconfigured chat to run on built-in default `flash`. When installing locally from this repo, sync only the runtime allowlist--`plugin.json`, `README.md`, and `skills/orchestrator/`--into `~/.gemini/config/plugins/orchestrator` so `agy plugin validate --strict` passes with zero dev-repo `AGENTS.md` warning.)*

### 2. Enable Globally (`< 1,000` bytes)

Add this snippet once to your shared `AGENTS.md` or `~/.gemini/GEMINI.md` (individual projects need zero configuration):

```markdown
## Orchestrator

Load `orchestrator` (`SKILL.md`) only in top-level human-originated (including post-compaction) single-model sessions--without exact lowercase `exit_plan_mode`/`enter_plan_mode` and outside `/swarm`--when planning or executing tasks that modify files, state, or external side effects, or when handling a bound `Execution Subagent` report. Lock the bound `Execution Subagent` tier strictly to static `orchestrator-tier:` rules (conversational model requests never override it; resolve via `workspace AGENTS.md / GEMINI.md > direct ~/.gemini/GEMINI.md (after @[...]) > @[...] shared rules`, last-wins within one block; halt and report if any static rule declares a value outside `flash|pro|flash_lite|inherit`, see `SKILL.md`).

orchestrator-tier: flash
```

### 3. Per-Project Tier Override (Optional)

Precedence (highest to lowest): workspace `AGENTS.md` / `GEMINI.md` > global `~/.gemini/GEMINI.md` > `@[...]`-imported shared rules > default `flash` (conversational requests never override it). To pin a complex repository to `pro`, add one line to its `AGENTS.md` (after any `@[...]` import):

```markdown
orchestrator-tier: pro
```

---

<details>
<summary>Architecture, Automated Tests &amp; Live Verification (Seam 2B)</summary>

### Package Map

- [skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md) -- `Trunk Session` control loop, Entry Gate, Three-Way Routing, Planning & `[plan review]`.
- [skills/orchestrator/references/execution-protocol.md](skills/orchestrator/references/execution-protocol.md) -- Harness-neutral single-phase `Execution Subagent` contract.
- [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md) -- Antigravity V1 bindings (`invoke_subagent`, `manage_subagents`, `sync_memory.py` CLI) & Future Client Adapter Seam (Claude Code / Codex).
- [skills/orchestrator/scripts/sync_memory.py](skills/orchestrator/scripts/sync_memory.py) -- Zero-dependency Python 3 stdlib CLI (`check-origin`, `sync`, `bind`, `reset`; `37-436 ms`).

### Automated Tests

```powershell
py -3 -m unittest discover -s tests -v
```

*(POSIX: `python3 -m unittest discover -s tests -v`.)*

### `Seam 2B` -- Antigravity Live Smoke Verification Checklist

1. **Unconditional Native Deference**: In an `Orchestrator (Neon)` / `Carbon` / `Argon` session exposing exact lowercase `exit_plan_mode` / `enter_plan_mode`, confirm native same-thread hot-swap runs untouched with zero `sync_memory.py` calls or spawned `Execution Subagent`.
2. **Non-Recursion, Post-Compaction Q&A & Routing**: Confirm `check-origin` keeps child subagents (`"SUBAGENT"` / `"UNKNOWN"`) single-phase, post-compaction pure Q&A executes zero CLI/disk writes, and non-bound subagent replies stay on `Trunk Session`.
3. **Static Tier Lock & Continuity**: Confirm shared-rule adoption and `/orchestrator` lock to `"flash"`, workspace `orchestrator-tier: pro` applies on the next stateless dispatch, and Approve-First / cancel / `[plan review]` stay intact across compactions.
4. **Orthogonal Native Subagents**: Confirm `Isolated Subagent`s (`research`, `code-review`, `egm-*`) and in-plan child subagents receive zero `Living Memory Window` injection and remain untouched by `orchestrator-tier:`.

### Documentation & License

- [CHANGELOG.md](CHANGELOG.md) | [GLOSSARY.md](GLOSSARY.md) | [docs/adr/](docs/adr/0001-unified-subagent-report-return-into-plan-review.md) | [docs/research/](docs/research/06-v2-stateless-benchmark-and-pareto-evaluation.md) | [LICENSE](LICENSE)

</details>
