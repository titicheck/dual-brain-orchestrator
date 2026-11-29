# 20: Bound Right-Brain Mega-Dispatch Tail and Prevent 30-Minute Trunk Cache Expiry

**What to build:** Intake for root-cause decomposition and triage -- no runtime code or protocol edits yet. Eliminate the extreme right-skewed tail of Right-Brain dispatches (`3/161` `1.0-2.2h` mega-waves causing `57.6%` of all Right-Brain `>200K` steps and `12/161` `>=30`-step waves causing `83.8%`, with `0` `depth=2` activations on mega-waves) that simultaneously pushes Right Brain into `2x` context pricing and drags waiting `Trunk Session` past the `30 min` server KV-cache TTL boundary.

**Blocked by:** None

**Category:** enhancement / efficiency

**Status:** wontfix

**References:** [07-v2-live-production-telemetry-and-l0-5-validation.md](../../../docs/research/07-v2-live-production-telemetry-and-l0-5-validation.md) | [ADR-0002](../../../docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md) | [ADR-0004](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md) | [ADR-0006](../../../docs/adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md) | [Ticket 11](11-dual-brain-vs-native-subagent-boundary.md) | [Ticket 13](13-v113-empirical-watch-and-residual-boundaries.md) | [Ticket 16](16-soft-cadence-runaway-and-child-self-compaction.md) | [Ticket 19](19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md)

## Problem & Forensic Root-Cause Evidence

Although aggregate `v2.0.1` `Right_Brain` telemetry looks healthy (`130.7K` avgCtx, `16.7% >200K`, `0/2,357` compactions across `161` dispatches), per-dispatch distribution analysis reveals a severe right-skewed tail that drives both Right-Brain `2x` pricing and `Trunk Session` cache expiration:

1. **`3` Mega-Dispatches Drive `57.6%` of Right-Brain `>200K` Steps:** Just `3/161` (`1.9%`) dispatches -- all in `L0-5` on `2026-11-23` -- generated **`227 / 394` (`57.6%`)** of all Right-Brain `>200K` steps:
   - `3a8d7acf`: `121` steps, `290` tool calls, `2.2h` runtime, `291.8K` avgCtx, `83` `>200K` steps, `$7.93` `1x`.
   - `6a2c95cb`: `117` steps, `269` tool calls, `1.25h` runtime, `257.1K` avgCtx, `79` `>200K` steps, `$5.08` `1x`.
   - `f69a32db`: `91` steps, `267` tool calls, `1.0h` runtime, `256.8K` avgCtx, `65` `>200K` steps, `$3.86` `1x`.
2. **`>=30`-Step Tail Concentration:** Extending to all `12/161` (`7.5%`) dispatches with `>=30` steps accounts for **`83.8%` (`330 / 394`)** of all Right-Brain `>200K` steps and `33.6%` (`$31.95 / $95.06`) of Right-Brain `1x` spend (`>200K` steps represent `37.4%` of Right-Brain `N-2x` spend). By contrast, roots without mega-waves (`cogprism-1`, `cogprism-2`, `R76S`) kept Right-Brain averages at `75K-116K` with only `0%-8.6% >200K`.
3. **`depth=2` Activation Failure on Mega-Waves (`depth2_spawns = 0`):** All `4` `depth2_spawns` observed across the `161`-dispatch corpus occurred on tiny `7-12`-step dispatches (`1` in `cogprism-2`, `3` in `ziping`); all `3` `L0-5` mega-waves had `depth2_spawns = 0`.
4. **Dual-Brain `30 min` TTL Cascade:** Running a single Right-Brain wave for `1.0-2.2h` simultaneously traps `Right_Brain` in `257K-292K` `2x` pricing and forces the waiting `Trunk Session` past the `30 min` server KV-cache TTL boundary (`4` `ROUTE1_RB_WAIT >30m` Trunk cold reloads = `$3.93` `1x` / `$7.86` `2x`). Given `Always-New` cold-start cost is only **`$0.0404/spawn`** (`24.5K` tokens), splitting a `2h` mega-wave into sequential milestone waves avoids both Right-Brain `>200K` pricing and Trunk `>30m` cache expiry at negligible spawn cost.

## Open Root-Cause Triage Decisions

1. **Decision A (Trunk-Side Milestone Wave Scoping -- Recommended):** Guide `Trunk Session` in `SKILL.md` planning to decompose oversized refactors into verifiable milestone waves targeting **`~10-25 min` / `~10-30` execution steps** per `<plan>`. Leveraging `$0.04` `Always-New` resets cuts Right-Brain `>200K` steps by `~80%`, keeps waiting `Trunk` inside the `<30 min` server KV-cache window (`~91%` warm wakeup), and avoids `depth=2` cross-slice merge-defect risk (`M3`).
2. **Decision B (Explicit `depth=2` Delegation Nudging Inside `Execution Subagent`):** Add stronger `depth=2` parallel slicing prompts inside `execution-protocol.md` / `<plan>` templates for independent DAGs, accepting potential `flash`-foreman merge coordination risk (`M3`).
3. **Preserve `ADR-0006` Pure-Skill Boundaries:** Enforce zero hard step counters, zero wall-clock kill timers, and zero lifecycle hooks regardless of whether Decision A, Decision B, or a combination is chosen.

## Empirical Sweet-Spot Calibration Telemetry (2026-11-29)

Full step-bucket and runtime decomposition across all `161` `v2.0.1` Right-Brain dispatches (archived in [07-v2-live-production-telemetry-and-l0-5-validation.md](../../../docs/research/07-v2-live-production-telemetry-and-l0-5-validation.md) Section 7.4) reveals two clear calibration boundaries for maintainer discussion:

1. **Step-Bucket Sweet Spot (`6-30` Steps) vs. `>30`-Step Cliff:**
   - *Micro (`1-5` st, `n=9`):* `0.9m` avgDur (`p90 1.6m`), `52.7K` avgCtx, `0.0% >200K`, `$0.0275/1k out`, `25.0%` cold-start share.
   - *Sweet spot (`6-30` st, `n=142` across `6-10` / `11-20` / `21-30`):* `$0.0205-$0.0220/1k out`, `0.0%-6.5% >200K`, `$33.41-$40.90` `1x` / `$35.45-$43.57` `N-2x` (`6-10` st `n=80`: `1.7m` avgDur, `76.4K` avgCtx, `0.0% >200K`, `$38.07` `1x`/`2x`, `13.3%` cold-start; `11-20` st `n=51`: `25.4m` avgDur, `109.4K` avgCtx, `6.3% >200K`, `$40.90`/`$43.57`; `21-30` st `n=11`: `27.2m` avgDur, `122.4K` avgCtx, `6.5% >200K`, `$33.41`/`$35.45`).
   - *`>30`-step cliff (`31-45` st `n=3` / `>45` st `n=7`):* `>200K` jumps to **`28.3%-54.4%`**, output unit cost spikes to **`$0.0359-$0.0371/1k out`**, and `N-2x` escalates to **`$58.78-$77.93/1k`** (`maxCtx 307.9K-502.1K`, cold-start `2.1%-1.2%`).
2. **`>200K` Crossing Inflection (`17/161 = 10.6%` Dispatches Ever Crossed `>200K`):**
   - First crossing step: `min=6`, `p25=11`, **`p50=17`**, **`p75=30`**, `max=44`.
   - Cumulative tool calls at crossing: `min=20`, `p25=37`, **`p50=55`**, **`p75=77`**, `max=93`.
3. **Active Coding Mega-Waves vs. Legitimate Long-Running External Jobs (`13` Dispatches `>30m`):**
   - **`9/13` (`67.0m-525.5m`, `11-49` steps, `avgCtx 56.1K-139.6K`) had `0` `>200K` steps:** Legitimate long-running external ML/benchmark jobs waiting on compute rather than runaway coding loops.
   - **`4/13` (`39.0m-132.5m`, `59-121` steps, `102-290` tools, `avgCtx 167.1K-291.8K`, `$34.32` combined `N-2x`):** Active coding mega-waves (`3a8d7acf`, `6a2c95cb`, `f69a32db`, `18b1a904`) where milestone decomposition directly eliminates `>200K` pricing and `>30m` Trunk wait expiry.

## Resolution: Closed `wontfix` After Combined Dual-Brain P&L and Post-FastKit Audit (2026-11-29)

1. **Left-vs-Right Combined Spend Scale (`9` `v2.0.1` roots, Core Dual-Brain `$363.78` `1x` / `$584.75` `N-2x`):**
   - `Trunk Session` (Left Brain, [Ticket 19](19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md)): **`$267.83` (`73.6%` `1x`) / `$466.56` (`79.8%` `N-2x`)**, with `$198.73` in `>200K` `2x` premium alone across `8/9` roots (`201K-292K`).
   - `Execution Subagent` (Right Brain, Ticket 20): `$95.95` (`26.4%` `1x`) / `$118.19` (`20.2%` `N-2x`), with only `$22.24` in `>200K` `2x` premium (`1/9` of Left Brain), concentrated in a single session (`L0-5`).
2. **Combined Left-Wakeup + Right-Split P&L Ceiling (`1.78%` `1x` / `3.26%` `N-2x`):**
   - Real `Route 1` wakeup zero-cache rate (`n=136` wakeups across `7` `v2.0.1` sessions): `<5m` `6.3%` (`7/111`), `5-10m` `11.1%` (`1/9`), `10-30m` `0.0%` (`0/5`: `10-20m` `0/4`, `20-30m` `0/1`), `>30m` `45.5%` (`5/11`).
   - Each extra wave boundary still costs `~4` warm `Neon` steps (`$0.25` `1x` / `$0.50` `N-2x` at `270K` Trunk; `$0.18` at `150K` Post-T19 Trunk) plus `~8%` expected LRU jitter = `$0.31` `1x` / `$0.63` `N-2x` at `270K` Trunk (`$0.21` at `150K` Post-T19 Trunk).
   - Analytical break-even (`g = 6,933` tok/step empirical median, `25K` start, `12K` cross-wave re-read): splitting waves `<= 30-35` steps loses money (`-$0.25` to `-$0.65` at `15-30` steps under `270K` Trunk); break-even only begins around `40-50` steps.
   - Counterfactual replay across all `4` `L0-5` coding mega-waves (`59`/`91`/`117`/`121` steps, `$19.09` `1x` / `$34.32` `N-2x` actual): `K=2` nets `+$4.08` `1x` / `+$12.69` `N-2x` (`+$4.87` / `+$15.63` Post-T19); optimal `K=3` nets `+$6.46` `1x` / `+$19.08` `N-2x` (`+$7.06` / `+$21.74` Post-T19; `+$3.75` / `+$13.66` under Pre-11-21 `50%` TTL stress), while over-splitting to `K=4` degrades net savings (`+$5.18` / `+$16.67`; `+$6.37` / `+$21.62` Post-T19). Across the full `9`-root Core Dual-Brain corpus, maximum theoretical net savings from wave-slicing is only **`1.78%` (`1x`) / `3.26%` (`N-2x`)** -- over an order of magnitude smaller than [Ticket 19](19-trunk-context-bloat-from-unoffloaded-reads-and-compaction-rereads.md).
3. **Post-FastKit Natural Resolution (`2026-11-25 13:58` Cutoff):**
   - Pre-FastKit (`70` dispatches, `1,357` steps): `148.6K` avgCtx, `23.8%` `>200K` (`323` steps), `7` dispatches `>=45` steps, `max 121` steps (`4/4` coding mega-waves occurred here in `L0-5`).
   - Post-FastKit (`91` dispatches, `1,000` steps): **`106.4K` avgCtx**, **`7.1%` `>200K`** (`71` steps), only `1` dispatch `>=45` steps (`48` steps, `16.4m`), **`max 48` steps**, **`0` coding waves `>30m`**.
4. **Risk Asymmetry & Zero Protocol Complexity:** Wave wall-clock duration is highly volatile and unestimatable upfront, and artificially splitting cohesive tasks introduces cross-wave precision loss and rework risk that easily erases `1.78%` savings. Therefore, zero wave-slicing rules will be added to `SKILL.md`.
5. **Reopen Trigger:** Reopen only if Post-FastKit production telemetry records `>= 2` active coding mega-waves exceeding `60` steps with measurable `>200K` bloat.

## Acceptance Criteria

- [x] Choose between Decision A (Trunk-side milestone wave scoping), Decision B (Right-Brain `depth=2` nudging), or a combined approach with the maintainer. (Resolved as `wontfix` after combined Dual-Brain P&L and Post-FastKit audit; zero wave-slicing rules added.)
- [ ] If approved, apply minimal `SKILL.md` / `execution-protocol.md` updates aligned with [ADR-0002](../../../docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md), [ADR-0004](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md), and [ADR-0006](../../../docs/adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md).
- [ ] Verify contract and link/hygiene tests pass with `py -3 -m unittest discover -s tests -t . -v` (`0` regressions).

## Comments

- 2026-11-29 (Intake): Split out from [Ticket 13](13-v113-empirical-watch-and-residual-boundaries.md) Boundary 1 following per-dispatch tail decomposition across all `161` `v2.0.1` Right-Brain dispatches in [07-v2-live-production-telemetry-and-l0-5-validation.md](../../../docs/research/07-v2-live-production-telemetry-and-l0-5-validation.md) Section 6.5. Kept at `needs-triage` pending maintainer decision between milestone wave scoping and `depth=2` nudging.
- 2026-11-29 (Sweet-Spot Telemetry Added -- Open for Maintainer Calibration): Added `161`-dispatch step-bucket cliff (`6-30` step sweet spot vs. `>30` step cliff), `>200K` crossing distribution (`p50 = step 17 / 55 tools`, `p75 = step 30 / 77 tools`), and `>30m` separation between active coding mega-waves (`4/13`) and legitimate long-running external jobs (`9/13` with `0` `>200K` steps) from [07-v2-live-production-telemetry-and-l0-5-validation.md](../../../docs/research/07-v2-live-production-telemetry-and-l0-5-validation.md) Section 7.4. Status remains `needs-triage` for maintainer calibration before any `SKILL.md` edit.
- 2026-11-29 (Closed wontfix -- Combined P&L & Post-FastKit Audit): Closed as `wontfix` following full Left-vs-Right combined P&L (`$267.83/$466.56` Left vs. `$95.95/$118.19` Right; `1.78%` `1x` / `3.26%` `N-2x` theoretical savings ceiling across `9` `v2.0.1` roots) and Pre/Post-FastKit split (`91` Post-FastKit dispatches: `106.4K` avgCtx, `7.1% >200K`, `max 48` steps, `0` coding waves `>30m`), plus volatile/unestimatable wall-clock duration and cross-wave precision-loss risk. Zero `SKILL.md` wave-slicing rules added; see [07-v2-live-production-telemetry-and-l0-5-validation.md](../../../docs/research/07-v2-live-production-telemetry-and-l0-5-validation.md) Section 7.4. Reopen only if Post-FastKit production telemetry records `>= 2` active coding mega-waves `>60` steps with measurable `>200K` bloat.
