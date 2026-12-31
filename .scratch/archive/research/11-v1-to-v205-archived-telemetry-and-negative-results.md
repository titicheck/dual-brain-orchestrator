# v1 to v2.0.5 Archived Empirical Telemetry, Calibration Proofs, and Negative Results

> **Historical snapshot (v1.0.0–v2.0.5 archive):** Chronological empirical record only; active contracts live in `skills/orchestrator/` and `docs/adr/`.

Consolidated reference ledger preserving high-value primary-source telemetry, forensic disk proofs, analytical regressions, and falsified/rejected interventions distilled from the `v1.0.0` through `v2.0.5` engineering records (Historical Tickets `10`--`23`) plus the live `v2.0.4` baseline from Active Ticket `24`. Companion empirical logs remain in [03](03-ab-benchmark-and-kv-cache-telemetry.md), [05](05-production-telemetry-ttl-and-lifecycle-audit.md), [06](06-v2-stateless-benchmark-and-pareto-evaluation.md), [07](07-v2-live-production-telemetry-and-l0-5-validation.md), [09](09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md), and [10](10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md).

---

## 1. Async Command Polling & Cron Runaway Proof (Historical Ticket `10`)

- **`Execution Subagent` status-polling loop (`L0-3` `2581ba32`, `transcript_full.jsonl`):** Recorded `35` `manage_task(Action="status")` polling calls (including `15+` rapid polls over `18:22-18:26` while `task-1003` ran `pytest`), burning warm steps (`~$1.5-$2.0` total) and `~30`-turn budget because `harnesses.md` (`"turn-internal polling is discouraged"`) was read only by `Trunk Session`.
- **`Trunk Session` cron polling (`L0-3` `d1e362b3`, `step 392`):** Invoked `schedule("*/10 * * * *")` to poll `task-380`, triggering `4` cron wakeups (`steps 396, 400, 404, 408`) costing `$4.92`.
- **Negative clarifications (explicitly excluded non-facts):** `d1e362b3` steps `234`, `243`, `272`, and `322` were genuine `Command exited with code 0` / `1` completions rather than a phantom 60-minute host watchdog heartbeat; bound child `2581ba32` recorded `0` `schedule` calls and `0` `sleep` or detached-process launches.

---

## 2. Dual-Brain Boundary Telemetry & Live Host Primitives Probes (Historical Tickets `11` & `12`)

### 2.1 `L0-4` vs. Official `L0-1` / `L0-2` and `L0-3` Baselines (Historical Ticket `11`)

- **`L0-4` (`fa0dc277`, `orchestrator v1.1.1`):** `1,074` steps (`149` Trunk `Neon XHigh` + `207` Sub1 `53240da8` + `718` Sub2 `b6f60460` `Hydrogen High`), `$66.19` ALL-IN (`$0.0616/step`, `$0.2202/1M` tok, `$0.0413/1k out`, `95.02%` cache hit, `8` compactions = `1/134.2` steps, `67.0%` steps / `81.6%` cost `>200K`), with `0` `schedule`, `0` `manage_task(status)`, and `0` Trunk background leaks.
- **Single-thread degradation observed in `L0-4`:** `fa0dc277` read `184` files directly (inflating Trunk to `308K-497K`, `7` cold wakeups = `$7.79`) and ran DAG Waves `03 -> 04 -> 05` serially inside one `b6f60460` (`718` steps, `6` self-compactions, `706` `read_file` across `80` files, `0` `invoke_subagent`, `4` short-gap `13s-72s` server-side cache evictions at `280K-464K` costing `$2.94`).
- **Controlled-variable benchmarks (normalized to `L0-4` `1,074` steps):**
  - Pre-Opt `v1.0.0` (`L0-3` pre-cutoff): `$0.0922/step`, `$0.3388/1M` tok, `90.62%` hit -> `$99.04` scaled.
  - Depth-matched Official `L0-2` (`d89020d4`): `268K` avgCtx, `$0.0829/step` Carbon / `$0.0939/step` Neon-eq -> `$89.00` / `$100.81` scaled, `89.22%` hit, `77.4%` model-switch cache miss, `1/58.2` compactions; spawned `10/10` parallel Wave Implementers.
  - Shallow-sliced Official `L0-1` (`24cd98b2`): `164K` avgCtx (`32.7%` steps `>200K`), `$0.0516/step` Carbon / `$0.0589/step` Neon-eq; Execution Mode (`Orchestrator Worker (Hydrogen)`) spawned `56` shallow `self` slice implementers/reviewers (`42` write + `14` review) plus `25` `egm-*`, and Plan Mode spawned `11` read-only `research` subagents.

### 2.2 Live Antigravity `depth=2`, Cascade `kill`, and `waiting_for_dependents` Probes (`2026-11-22`)

- **Live `depth=1 -> depth=2` probe (Historical Ticket `11`):** Historical SQLite (`conversation_summaries.db`) showed `0` `nesting_depth >= 2` across `224` depth-1 subagents, though `b6f60460` `systemToolsTokens = 7962` matched Trunk `7962`. A live read-only probe from `depth=1` `b6415f63-1f69-4049-9edb-d1c7b8d875ae` (`TypeName="self"`, `MODEL_PLACEHOLDER_M530` / `gemini-4-hydrogen-tiered-high`) spawned `286db00e-0771-4f07-82b2-67077539ce51` (`Model="inherit"`), returning `DEPTH2_SELF_OK` via `<SYSTEM_MESSAGE>`. SQLite confirmed `parent_conversation_id='b6415f63-1f69-4049-9edb-d1c7b8d875ae'`, `nesting_depth=2`, `agent_name='self'`, `step_count=4`, `status='CASCADE_RUN_STATUS_IDLE'`, `0` `orchestrator` recursion, and `gen_metadata[0]` confirming `gemini-4-hydrogen-tiered-high` / `MODEL_PLACEHOLDER_M530` (`Model="inherit"` inherited active `Execution Subagent` `b6415f63`, not `Trunk` `7623344f` `MODEL_PLACEHOLDER_M535` / `gemini-4-neon`).
- **Live `waiting_for_dependents` & `depth=2` cascade `kill` probes (Historical Ticket `12`):**
  - *Probe 1 (`6b9d9b6d` `depth=1` -> `c75619d1` `depth=2`, `lastStepTime: 2026-11-22T05:30:41Z`):* `manage_subagents(Action="list")` natively reports `"state": "waiting_for_dependents"` (not `"idle"`) while awaiting a child subagent or `schedule` task.
  - *Probe 2 (`ef421003` `depth=1`, `parent=7623344f` -> `4120dffe` `depth=2`, `parent=ef421003`):* `4120dffe/task-2` (`DurationSeconds=25`, `05:31:40Z -> 05:32:05Z`, `step_count=5`) and `ef421003/task-6` (`DurationSeconds=40`, `05:31:42Z`, `step_count=9`) were armed; parent killed `ef421003-bb46-40db-938f-acf1badaee4d` at `05:32:03Z -> 05:32:04Z` (`"Successfully killed 1 subagent(s) and their descendants."`). Audited at `05:32:32Z` (`+27s` past deadline): `4120dffe` stayed frozen at `step_count=5` (`CASCADE_RUN_STATUS_IDLE`, `task-2.log` `0` bytes, `0` wakeup) and `ef421003` stayed frozen at `step_count=9`.
  - *Probe 3 (`BgCmd` `1baa9297`, 30s read-only `run_command` sampled at `t+19s`):* `manage_subagents(Action="list")` also natively reports `"state": "waiting_for_dependents"` for backgrounded commands.
- **Host JSONL schema & post-`v1.1.3` validation (Historical Ticket `12`):** Cross-checked against `255` host transcript pairs (`476` `USER_INPUT` records place `@[ITEM]` inside trailing `<ADDITIONAL_METADATA>`; `0` valid `created_at` mismatches in `comp_folded.get(step_idx)`; `5c03c8fc` non-zero-start branch at `step 960` `USER_INPUT` with bare `\r` in steps `964-965`), then re-verified across `264` (`252 SUBAGENT`, `12 TRUNK`; `5c03c8fc -> TRUNK`, `f84130e1 -> SUBAGENT`) and `267` host transcripts (`398` `USER_INPUT`s; `-52.5%` `24cd98b2` `RESUME_EXISTING` latency vs `2.61s`/`50 MB` prior companion re-fold).

---

## 3. No-Heartbeat Proof, `M1`--`M6` Falsification Suite, and `L0-4b` Checkpoint (Historical Ticket `13`)

- **Normalized engine anchors (`L0-4` `1,074` steps / `1,603K` output):**
  - `v1.0.0` (`L0-3` pre-opt): `271K` avgCtx (`68.6% >200K`), `90.62%` hit, `1/183` compactions, `$99.04` Neon / `$80.84` Carbon (`$183.61` Neon at `>200K=2x`).
  - `v1.2.0 / v1.2.1` (`73`-resume backtest / `14` children): `+$12.95` `1x` (`-11.5%` child) / `+$32.52` `2x` (`-18.3%` child); compactions cut `13 -> 6` (`-54%`).
  - `v2.0.0` (`75`-dispatch audit vs `v1.2.1` `1511ee5`): `+$13.45` `1x` / `+$36.37` `2x` vs `v1.1.x` (`+$0.57` `1x` / `+$3.76` `2x` ahead of `Pure q=0`); `4.27s` empirical spawn boot (`~1.6s` net overhead); `45/45` wins vs Official across `314` measured switches (`LMW = 20 / 50 / 100 KB`, `K = 1..12`), winning from Turn 2 whenever `LMW >= 2.8 KB`.
- **Empirical no-heartbeat proof (`2026-11-22`, referenced by [host-physical-ux-and-runtime-ceilings.md](../../../.out-of-scope/host-physical-ux-and-runtime-ceilings.md)):** Forensic inspection of `L0-4` (`fa0dc277`, `53240da8`, `b6f60460`) and `264` local transcripts proved Antigravity sends `0` silent keepalive packets: `gen_metadata` rows match visible `PLANNER_RESPONSE` steps `1:1`; `>= 300s` hit rate on `SYSTEM_MESSAGE` active waits is **`49.1% / 35.5% / 3.6%`** vs **`51.2% / 41.2% / 4.0%`** on pure human-idle `USER_INPUT`, and `12/12` `> 30 min` gaps in `L0-4` hit `0.0%`. Agent-level DIY keepalive heartbeats are **explicitly rejected**: any mid-wait eviction forces a `100%` cold prefill (`20x` cache-read price), waits `> 60-80 min` lose money even at `100%` hit rate, and synthetic turns bloat context toward compaction.
- **`M1`--`M6` capability & rework falsification bars and `v2.0.0` rollback triggers:** Tracked `M1` net rework (`>25%` or `Exit 2 >30%`), `M2` Tier-1 escape (`>=1`), `M3` `depth=2` activation (`<30%`) vs merge rework (`>20%`), `M4` intra-dispatch runaway (`p95 > 45` with drift), `M5` `P0/P1` defect density & Trunk `read_file` (`>2` per clean review), and `M6` discarded kill spend (`>10%`) / stall rate (`>=2/1k`). All `3` `v2.0.0` rollback triggers (`>5%` boot read failure, `M1 > +10 pp` or `>25%` memory-loss rework, `>=25%` `K <= 3` follow-up friction) subsequently passed `0/3` in `v2.0.1` (`161` dispatches; see [07](07-v2-live-production-telemetry-and-l0-5-validation.md)).
- **`L0-4b` interim `v2.0.0`/`v2.0.1` live telemetry checkpoint (`2026-11-23`):** Audited `L0-4` tail (`Trunk steps 1028-1260`, `255` inference steps across `7` stateless dispatches): `0/7` rollback triggers, `3.86s` mean boot, `0` child compactions, `0` timeouts/`retryInfos`, `0` polling across an `8.76h` overnight wait; RB `avgCtx = 126.9K` (`0/112 >200K` across `6` `v2.0.1` dispatches, `$0.0273` `1x` / `$0.0320` `2x` per `1k out`, beating `v1.2.x` by `-17%` at `2x`); `1.4m` `#5 -> #6` warm follow-up beat `Pure q=0` by `-$0.09` (`1x`) / `-$0.70` (`2x`); `1/7` flash premature `send_message` self-corrected `38s` later; `3` `230K-340K` Trunk overnight cold reloads cost `$2.59` (`1x`) / `$5.18` (`2x`).

---

## 4. Full-Corpus Dual-Axis Pareto Evaluation `S1`--`S9` (Historical Ticket `14`)

Evaluated across `trajectory_usage_cache.json` (`2026-11-22T07:50Z`: `281` trajectories, `17,414` steps = `17,137` inference + `277` compactions, `3,566.91M` tokens / `32.14M` output, `90.12%` hit, `$1,195.51` list = `$1,324.72` Neon-eq | `$1,123.90` Carbon-eq | `$1,712.37` `Carbon 3.0x` Sub-Eq | `$2,181.33` `Neon >200K=2x`, `17` active roots + `5` empty) under `pricing-catalog.json` (`2026.11.21.1`, `0` unpriced steps: `Neon` `$3.00/$0.15/$15.00` `1.0x`, `Carbon/Argon` `$2.00/$0.10/$10.00` `3.0x` pool / scheduled `2x` hike `2026-12-01Z`, `Hydrogen` `$1.50/$0.075/$7.50`, `Opus 5.5` `$4/$0.20/$20`, `Sonnet 5.5` `$2/$0.10/$10`):

- **Pareto verdict (`v1.1.3` counterfactual vs Official / `v1.1.1`):** `70%-80%` of `v1.1.3`'s quota reduction (`~36%-43%` at `1.0x` Neon, `~55%-68%` at `Carbon 3.0x` or `>200K=2x`) is zero-sacrifice pure-waste elimination; vs Official = `1` Strict Pareto Win (`S9`), `8` Real Trade-offs (`S2`/`S6`/`S7`/`S8b` and conditional `S8a` strongly favor `v1.1.3`; `S3`/`S5` situational; `S4` favors Official on debug UX), and `1` Inferior (`S1` 1-2 turn edits); vs `v1.1.1` = `7/10` Strict Pareto Win + `3/10` favorable Real Trade-off (`0/10` Inferior).
- **Anchor sessions:** `S4` `9dde0d3d` (`Official Carbon`, `132` st: `72.58%` hit, `76.9%` `10/13` switch miss, `$12.74` Neon-eq / `$21.12` Sub-3x); `S6` `8d058da7` (`Official Carbon`, `775` st, `34` subs: `82.54%` hit, `59.5%` `47/79` switch miss, `4` anomalies incl. `632.8s` timeout, `$99.59` Neon-eq / `$155.81` Sub-3x); `S7` `d1e362b3` (`v1.0.0`, `715` st: `$9.83` Trunk cold wakeups) & `fa0dc277 W4B+Perf` (`v1.1.1`, `340` st: `308.9K` avgCtx, `$28.11` Neon incl. `$3.44` = `12.2%` Trunk `B1` burst); `S8a` `24cd98b2` (`Official L0-1`, `8,138` st, `92` subs: `161.5K` avgCtx, `90.45%` hit, `69.7%` zero-cache / `82.7%` `<70%` miss, `1/44.2` compactions, `21.2%` `cmdFail`, `$59.43/1k` Neon-eq / `$89.92` N-2x) vs `fa0dc277 W3 DAG` (`510` st serial: `271.1K` avgCtx, `95.15%` hit, `$60.02/1k` / `$110.65` N-2x); `S8b` `d89020d4` (`Official L0-2`, `3,751` st, `39` subs: `263.6K` avgCtx, `89.16%` hit, `66.3%` zero-cache / `77.4%` `<70%` miss, `1/58.6` compactions, `31` `retryInfos` = `6` timeouts + `10` disconnects + `13` capacity, `$95.98/1k` / `$173.47` N-2x / `$129.30` Sub-3x) vs `fa0dc277 W1+4A` (`467` st: `289.1K` avgCtx, `95.60%` hit, `0` timeouts, `$60.81/1k` / `$110.71` N-2x); `S9` `7623344f` (`/swarm` + `v1.1.x`, `1,321` st, `60` subs: `174.0K` avgCtx, `91.59%` hit, `1/440` compactions, `$81.85/1k`).
- **Rework break-even thresholds (`Delta R*` extra steps beyond `v1.1.1`'s `10.5%` `cmdFail` per `1,000` steps):**
  - `S7` (`$62.0/1k` expected): **`+54.8%`** (`+447` steps) vs Official (`+71.8%` `N-2x`, `+108.5%` `Sub-3x`), `+33.4%` (`+272` steps) vs `v1.1.1`; fallback (`0%` delegation) `+26.9%` vs Official / `+9.3%` vs `v1.1.1`.
  - `S8a` (`$47.3/1k` expected): **`+25.8%`** (`+234` steps) vs Official (`+29.4%` `N-2x`), `+27.0%` vs `v1.1.1`; fallback (`0%` delegation) drops to `+1.9%` (`+21` steps) at `1.0x` and **`-16.4%` underwater at `>200K=2x`**.
  - `S8b` (`$54.3/1k` expected): **`+76.9%`** (`+673` steps) vs Official (`+90.6%` `N-2x`, `+138.3%` `Sub-3x`); fallback `+63.0%` (`+598` steps), easily absorbing `orchestrator-tier: pro` (`Hydrogen XHigh`, same rate, `~10%-18%` thinking tokens = `< 1/5` of margin).
- **Disk evidence `E1`--`E6` & stability indicator calibration:** `E1` (`b6f60460` ran `2,196` raw records across `8` `<report>`s with a `446`-tool-call gap `tc 786 -> 1232`); `E2` (`b6f60460` `7` invisible self-compactions, `2` inside that `446`-tc gap); `E3` (`d1e362b3` weakened tests twice: `step 124` `inspect.getsource` parity gate, `step 190` `_FORBIDDEN_LIVE_DIR` bypass, caught only via `<report> §3`); `E4` (`fa0dc277` read `5-8` extra files/review); `E6` (`Living Memory Window` omits `GENERIC`/calls/thinking). Crucially, raw `ERROR_MESSAGE` stream counts appear similar across engines, so SQLite `retryInfos` timeouts/disconnects—not `ERROR_MESSAGE`—is the valid stability indicator.

---

## 5. Rejected Interventions & Calibration Laws (Historical Tickets `15`, `16`, `18`, `20`, `23`)

### 5.1 Rejected Tier-1 Scans & Hard Read Caps (Historical Ticket `15`, Closed `wontfix`)

Closed into `M2`/`M5` after rejecting: (1) unconditional or two-step `-U0` `git diff`/`show` scans (`git log --stat` lacks `A`/`M` flags, `-U0` does not bound new `+` test additions, adds `+1` Trunk turn on `~70%+` TDD waves, misses non-test guard bypasses, `0 / 17,414` undisclosed escapes); (2) Tier-1 `transcript.jsonl` exit-code scans (`0%` recall on weakened-but-passing tests); (3) `skip`/`xfail` regex heuristics; (4) boilerplate `<report> §2` negative attestation (`Living Memory Window` bloat); and (5) hard numeric `read_file` caps.

### 5.2 Host `10 KB` `# Parent Agent Messages` Compaction Truncation Law (Historical Ticket `16`)

Direct audit of all `7` child `CHECKPOINT`s in `b6f60460` `transcript_full.jsonl` falsified verbatim retention: host compaction allocates a fixed `~10,240 B` total budget to `# Parent Agent Messages` split evenly across `N` parent messages, tail-truncating each message with `<truncated K bytes>`:
- `N=2` (`ckpt 293`) -> `4,994 B`
- `N=3` (`ckpt 801`) -> `3,287 B`
- `N=8` (`ckpt 2116`) -> `1,154 B` (dropping up to `32,456 B` per message; `2193` `Re-plan if:` obedience came from `<summary>` §6/7 rather than verbatim `<plan>` retention)

Design law: only the first `~(10240/N - 127) B` of each parent envelope reliably survives compaction. This calibrated `harnesses.md` `SPAWN_NEW` re-read offset `< 600 B` (`484 B`, surviving `N <= 16`) and `RESUME_EXISTING` `(never plain text alone)` offset (`< 1,050 B`, `N <= 8/9`), while rejecting `sync_memory.py` child-`CHECKPOINT` rotation and forced mid-dispatch interim `<report>`s (`+$2-$4` cold Trunk wakeup tax).

### 5.3 `Pure q=0` OLS Calibration & `Option D` Deferral (Historical Ticket `18`)

Counterfactual replay across `14` bound right-brains and `73` `RESUME_EXISTING` dispatches (`L0-3`, `L0-4`, `S3`, `S9`) rejected idle-time heuristics `q(t_idle)` (lost money on `300-600s` hot hits) and locked **Option 1A (`Pure q=0`, `K0 = 12, m = 1x, F = 15,000`)**:
- `C_old = 35,627 + 0.5703 * child_bytes_since_ckpt` (`R^2 = 0.950`)
- `C_new = 23,730 + 0.4097 * est_lmw_bytes` (`R^2 = 0.991`)
- Rotate strictly when `0.60 * C_old > 1.55 * C_new + 15,000` (equivalently `C_old > 2.583 * C_new + 25,000`), saving `+$12.95` (`1x`, `-11.5%` RB) / `+$32.52` (`2x`, `-18.3%` RB), cutting child compactions `13 -> 6` (`-54%`), with `0/9` high-`N` truncation drift. `Option D` (`active_plan.md`) stayed deferred to `M4`. Note `Pure q=0` rotation was later retired in `v2.0.0` (`Always-New`, `N_max = 1`).

### 5.4 Wave-Slicing `wontfix` Watch Triggers & Cross-Audit Note (Historical Ticket `20`)

Alongside the `v2.0.1` P&L ceiling (`1.78%` `1x` / `3.26%` `N-2x`) and Post-FastKit self-healing (`91` dispatches: `106.4K` avgCtx, `7.1% >200K`, `max 48` steps, `0` coding waves `>30m`, archived in [07](07-v2-live-production-telemetry-and-l0-5-validation.md)), Ticket `20` folded two silent watch sub-triggers into its `wontfix` reopen rule:
1. **Trigger #1 `shifting-error` spiral watch:** Tighten `execution-protocol.md` Trigger #1 wording only if Post-FastKit production runs exhibit `>4`-iteration whack-a-mole debug spirals on the same underlying bug with mutating error strings.
2. **Long-epoch `Living Memory Window` growth watch:** Investigate only if `v2.0.2+` telemetry shows uncompacted `pages/page_*.md > 100 KB` driving early (`<=17`-step) short-wave `>200K` crossings (preserving [ADR-0002](../../../docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md) lossless epoch inheritance with zero hard byte truncation).
3. **Cross-audit note (`CogPrism Module 2 Bench 2C` on pre-`v2.0.2` `aad674f`):** Independently surfaced `$0.1165` LMW-inclusive prefill, `0/73` soft-prompt cadence compliance, `76.3%` executor re-reads, and `depth=2` `M3` merge risk while lacking later combined Left+Right P&L (`$0.31`/`$0.63` Left wakeup tax), Post-FastKit self-healing, `flat1m` billing confirmation, and `v2.0.2` Pure-Navigator.

### 5.5 `v2.0.5` Single-Repo Audit Baseline (`optb-single-orchestrator`, Historical Ticket `23`)

Full-repo CogPrism audit `optb-single-orchestrator` (`41` files / `481.5 KB`, `2` passes, `678.92s`, `CONVERGED / ZERO_EDITS`, `Q1 = false`) found `0` Slice-1 Urgent defects, `1` minor doc lag (`D-01`: `SKILL.md` / `ADR-0004` swarm-fork & board-assignment alignment), and `4` subtractive cleanups (`CUT-01` unused middle `bool` in `_pop_*_envelope`, `CUT-02` redundant `tmp_path.exists()` / `is_empty` checks shrinking `sync_memory.py` `841 -> 835` lines, `CUT-03` `-455 B` duplicate terminal-state phrasing in `execution-protocol.md`, and `CUT-04` duplicate `"manage_task"` contract token).

---

## 6. `v2.0.4` Live Production Baseline & Residual Tails (`be3088ce`, Active Ticket `24`)

Measured from untruncated `transcript_full.jsonl` and local SQLite telemetry under strict `512K flat1m` pricing for `be3088ce` (`2026-11-30 22:10` to `2026-12-02 14:19 UTC+8`; `488` active `v2.0.4` `Trunk Session` steps + `23` `Execution Subagent` dispatches / `341` steps = `829` Core steps), compared against same-repo `Cogprism-3` (`v2.0.2`, `368` `Trunk Session` steps, same `Neon xhigh` tier):

- **Trunk efficiency gains vs. `Cogprism-3` (`v2.0.2`):**
  - Total `Trunk Session` context growth: **`-20.9%`** (`7.75 -> 6.13 MB/1k` steps).
  - `read_file` frequency & raw volume: **`-43.2%`** frequency (`429.3 -> 243.9 / 1k`; `-53.4%` vs `v2.0.2` cohort) and **`-37.9%`** volume (`4.85 -> 3.01 MB/1k`; `-43.0%` vs `v2.0.2` cohort; `-72.2%` vs `v2.0.1`).
  - Raw `.json`/`.jsonl`/`output.txt` pagination: **`-70.6%`** (`591.6 -> 173.8 KB/1k`; `-83.5%` vs `v2.0.2` cohort), with **`0` giant JSON/JSONL `read_file` walks**, `122` Python projections, and `181` PowerShell `@' ... '@` here-strings at `98.3%` first-try clean execution.
- **Hard protocol & invariant compliance:**
  - `investigate-before-sync`: `0/23` (`0.0%`) duplicate `sync` and `0/23` (`0.00`) post-`sync` stray reads.
  - Command ownership: `3/3` (`100%`) immediate `manage_task(kill)` on auto-backgrounded `run_command`s with `0` `<plan>` leak.
  - `harnesses.md` Q&A isolation: `0` Q&A `harnesses.md` reads (`6/6` strictly on dispatch/post-compaction).
  - Navigator restraint: `0` ad-hoc navigator subagent spawns.
- **Brain health & cost (`512K flat1m`):**
  - `Execution Subagent`: `23/23` (`100%`) clean boot/`<report>`, `0` compactions, **`$0.0201/1k out`** (`257` cumulative stateless dispatches with `0` compactions).
  - `Trunk Session`: **`96.87%` KV-cache hit rate** and **`$0.0453/1k out`** (near parity with `$0.0446/1k out` in `Cogprism-3` `v2.0.2` despite heavy analysis/workflow shift and `3` late `501K-512K` compactions).
- **Two parked observation-only residual tails (watch gate: `>= 3` additional multi-hour `v2.0.4+` / `v2.0.5` sessions):**
  1. `run_command` stdout spills to `output.txt`: `18/261` (`6.9%`) invocations exceeded the host stdout cap, triggering `4` follow-up `output.txt` `read_file` slices (`67.9 KB` total; `run_command` total output `683.4 KB` = `1.37 MB/1k`).
  2. High-context (`370K-512K`) post-compaction Markdown full re-reads: `rf.markdown = 861.3 KB` (`57.3%` of all `read_file` volume, `30` `>=10KB` full reads = `61.5/1k`), and post-compaction workspace re-reads totaled `367.6 KB` (`753 KB/1k`, `73.5 KB/compaction` -- down `-18.2%` vs `Cogprism-3` and `-51.2%` vs `v2.0.2` cohort).
