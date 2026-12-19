# Changelog

All notable changes to `orchestrator` (`dual-brain-orchestrator`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.1.0] - 2026-12-19

### Changed
- **Zero-whitelist `orchestrator-model:` SSOT across [skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md), [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md), [docs/adr/0003](docs/adr/0003-matt-pure-skill-packaging-and-shared-rule-adoption.md), [docs/adr/0004](docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md), [README.md](README.md), and [README.zh-CN.md](README.zh-CN.md):** Replaced `orchestrator-tier:` and all hardcoded tier/model allowlists with `orchestrator-model:` (mapped 1:1 to `invoke_subagent(Model=...)`), validating strictly against the active session's live `invoke_subagent.Model` `enum` while excluding any `Orchestrator` virtual mode (`Orchestrator` or `Orchestrator (*)`), halting fail-closed on invalid static entries, and slimming the always-on `## Orchestrator` thin-pointer adoption snippet to `544 B` EN / `532 B` ZH (`-29.3%` / `-34.3%` from `769 B` / `810 B`, well under the `< 1,000 B` gate).
- **Runtime slimming & client-boundary cleanup (`-18.8%` combined `SKILL.md` + `harnesses.md`):** Renamed `harnesses.md` to `# Antigravity Runtime Bindings`, slimmed [skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md) (`13,956 B`, replacing legacy `egm-*` mentions with generic `plugin/skill reviewers` and tightening `Gate 3(b)` to once-per-epoch `check-origin` / skip-when-`sync`-first while forbidding pre-origin-check `kill`/`reset`/Route 1/multi-step investigation), deduplicated §1/§4 watchdog cleanup in [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md) (`11,827 B`), updated `model-tier overrides` -> `model overrides` in [skills/orchestrator/references/execution-protocol.md](skills/orchestrator/references/execution-protocol.md), and updated [docs/adr/0005](docs/adr/0005-universal-native-subagent-carrier-and-swarm-deference.md) + `README*` to reflect the file split between `execution-protocol.md` and `harnesses.md`.
- **Invariant-driven contract & unit test rewrite:** Rewrote [tests/test_package_contracts.py](tests/test_package_contracts.py) cleanly around `6` structural/safety invariants (`manifest`, `frontmatter`, `hygiene/links`, `thin-pointer SSOT`, `protocol/harness invariants`, `host transcript probe`) and updated [tests/test_sync_memory.py](tests/test_sync_memory.py) for strict schema validation and fail-closed quarantine (`-1`).
- **Public docs & SVG calibration parity (`D-01` / `D-02` / `W4`):** Fixed `README*` L45 (`10 KB` -> `< 40 KB` / `<= 750` lines while preserving L85 `10 KB / N`), corrected [docs/assets/compact-watermark-payback.svg](docs/assets/compact-watermark-payback.svg) L85 (`105` -> `101`), updated [docs/assets/architecture-vs-official.svg](docs/assets/architecture-vs-official.svg) and [docs/assets/hero-banner.svg](docs/assets/hero-banner.svg) to `v2.1.0` cohort realities, and documented non-stationary server KV-cache TTL physics (`~50-60 min` baseline with `Dec 11-15` contraction and `Dec 16-18` recovery).

### Fixed
- **Fail-closed quarantine in [skills/orchestrator/scripts/sync_memory.py](skills/orchestrator/scripts/sync_memory.py) `extract_system_report`:** Changed `state["retired_subagent_max_step"].get(sender, step_idx)` to `.get(sender, -1)` so unregistered retired senders fail closed instead of leaking late messages.
- **`<SkillDir>` path-drop resilience (`W1`):** Anchored `<SkillDir>` in [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md) §1 to exact `dirname` of the loaded `SKILL.md` path verbatim from `<skills>` (never dropping `skills/orchestrator/`) and reinforced relative `scripts/sync_memory.py` resolution in [skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md).

### Added
- **Full-corpus `v2.0.5`-`v2.0.8` audit ledger:** Added [docs/research/16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md](docs/research/16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md) covering `4,894` conversations / `44,375` deduplicated steps / `613` dispatches, `Dec 14-19` `1,756`-transition TTL recovery proof, `30`-session `Living Memory Window` byte composition, the `2026-12-19` `Gemini Helium` 21-item `invoke_subagent.Model` live matrix, `CogPrism Chamber R1` (`orchestrator-v208-r1`), and closing `CogPrism Chamber` convergence (`orchestrator-v210-closing-r1`, `0` Urgent defects / `0` Cuts / `0` F3 gates), alongside closing [Ticket 24](.scratch/orchestrator-v1/issues/24-v204-high-context-stdout-spills-and-markdown-reread-watch.md) (`wontfix` at the Pareto floor) and resolving [Ticket 29](.scratch/orchestrator-v1/issues/29-v208-full-telemetry-audit-and-residual-remediation-backlog.md).

### Removed
- **Legacy `v1.1.x`/`v1.2.x` schema compatibility in [skills/orchestrator/scripts/sync_memory.py](skills/orchestrator/scripts/sync_memory.py) and [docs/adr/0002](docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md):** Dropped `_STATE_LEGACY_KEYS` and `_PENDING_LEGACY_KEYS` in favor of strict 4-key `state.json` / 1-key `pending_sync` validation (`reset --purge` self-heals stale `v1.x` state), and removed the obsolete §5 `Future Client Adapter Seam` prose essay and §3 benchmark narrative from [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md).

## [2.0.8] - 2026-12-08

### Fixed
- **Non-polling deadlock timeout airbags and Windows `multiprocessing`/`ProcessPoolExecutor` `-c`/stdin guard across [skills/orchestrator/references/execution-protocol.md](skills/orchestrator/references/execution-protocol.md) (`WALL-04` client-neutral) and [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md):** Added client-neutral non-polling timeout notification discipline in `execution-protocol.md:L19`, required realistic `NotificationTimeoutSeconds` (`60` probes, `180`-`300` unit tests, `600`-`1200` heavy suites, calibrated on `1,724` real `Execution Subagent` commands) with a single `manage_task(Action="status")` check on timeout wakeup in `harnesses.md:L21` and the `SPAWN_NEW` dispatch envelope (`L78`), and banned `-c`/stdin piping of `multiprocessing` or `ProcessPoolExecutor` on Windows in favor of a self-cleaning `<ArtifactDir>/scratch/` script guarded by `if __name__ == "__main__":` (`L20`, `L78`).
- **`Trunk Session` wide-budget `2880s` outer watchdog and Route 3 alignment across [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md), [skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md), and [docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md](docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md):** Added a parallel one-shot `schedule(DurationSeconds=2880, TimerCondition="<conversationId>", Prompt="Outer watchdog for <conversationId>: ...")` watchdog on `bind` (`L84`, empirically calibrated inside the `50.0 min` KV-cache cliff at a `3.8%` trigger rate across `262` dispatches) with symmetric `manage_task(Action="kill")` cleanup on `bind` failure (`L46`), mid-flight cancel (`L90`), quota/API abort (`L92`), and stall recovery (`L93`), `L59(b)` pre-dispatch routing of un-reported `"idle"`/`"stopped"` children into Section 4, `L94` stale-timer `<conversationId>` mismatch discard, and narrow client-neutral Route 3 outer-watchdog alignment (`SKILL.md:L33`, `L72` and `ADR-0004:L9`).
- **Permanent post-quota/API-abort `state.json` wedge fix ([skills/orchestrator/references/harnesses.md:L92](skills/orchestrator/references/harnesses.md#L92)):** On confirmed quota, capacity, or API errors, `Trunk Session` now cancels any armed watchdog timer, kills an `"idle"` aborted child via `manage_subagents(Action="kill")`, and runs `sync_memory.py reset` before reporting and stopping (still never silently switching `Model` or respawning), enabling clean Turn N+1 recovery once quota recovers or `orchestrator-tier:` changes.

### Added
- **Contract test coverage in [tests/test_package_contracts.py](tests/test_package_contracts.py):** Locked `NotificationTimeoutSeconds` and `TimerCondition` out of `execution-protocol.md` (`WALL-04`), locked `DurationSeconds=2880` and `<conversationId>` `Prompt` naming, enforced per-bullet Section 4 watchdog/reset cleanup, locked `L59(b)` and `L94` stale-timer mismatch guards, and enforced `D-02` Route 3 parity across `SKILL.md` and `ADR-0004`.
- **Grand-slam Chamber audit ledger & resolved Ticket 27:** Added [docs/research/14-v207-ticket27-deadlock-airbags-chamber-audit.md](docs/research/14-v207-ticket27-deadlock-airbags-chamber-audit.md) recording three converged `CogPrism Chamber` passes culminating in the `0`-defect / `0`-cut grand-slam (`orch-v207-t27-grand-slam-20261208`) plus TTL/`262`-dispatch/`1,724`-command telemetry, and closed [Ticket 27](.scratch/orchestrator-v1/issues/27-deadlock-timeout-airbags-and-windows-stdin-guard.md) (`Status: resolved`).

## [2.0.7] - 2026-12-07

### Fixed
- **Forced UTF-8 CLI streams on Windows (`cp936`/`gbk` hardening across [skills/orchestrator/scripts/sync_memory.py](skills/orchestrator/scripts/sync_memory.py), [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md), and [tests/test_sync_memory.py](tests/test_sync_memory.py)):** Reconfigured `sys.stdout` (`encoding="utf-8"`) and `sys.stderr` (`encoding="utf-8", errors="replace"`) at the entry of `main()`, added `-X utf8` to the remaining CLI invocations in `harnesses.md` (`L29`, `L36`, `L44`, `L50`), and added `test_sync_stdout_utf8_non_ascii_state_dir_without_pythonutf8` verifying strict UTF-8 stdout round-tripping on non-ASCII `--state-dir` paths even when `PYTHONUTF8` and `PYTHONIOENCODING` are unset.
- **Strict `O(N)` `paginate_blocks` for large unbroken single lines ([skills/orchestrator/scripts/sync_memory.py](skills/orchestrator/scripts/sync_memory.py) and [tests/test_sync_memory.py](tests/test_sync_memory.py)):** Added an `O(1)` character-sum fast rejection in `_page_fits`, bounded `_max_fitting_line_end`, and replaced remainder string slicing with cursor-indexed `_max_fitting_char_end` (`hi = min(len(line), start + max_body_bytes)` with ASCII fast path), reducing `12 MB` single-line CLI `sync` from `10.266s` (`> 10s` `WaitMsBeforeAsync` cap) to `0.710s` with lossless round-trip verification (`8 MB` ASCII + `200,000`-char CJK).
- **Fail-closed JSONL EOF parsing across `\n`, `\r\n`, and bare `\r` ([skills/orchestrator/scripts/sync_memory.py](skills/orchestrator/scripts/sync_memory.py) and [tests/test_sync_memory.py](tests/test_sync_memory.py)):** Unified UTF-8 decoding and JSON parsing in `fold_jsonl_file` into a single `raw_bytes.splitlines(keepends=True)` loop sharing `is_unterminated_eof = (line_idx == len(raw_lines) - 1 and not raw_line.endswith((b"\n", b"\r")))`, failing closed (`exit 2`) before state/page mutation on any terminated corrupt JSON or invalid UTF-8 line (`\n`, `\r\n`, `\r`, `\n   `, `\r   `), cleanly parsing `\r`-separated JSON records and literal `\u2028`/`\u2029` JSON strings, and tolerating genuine mid-write unterminated EOF lines.

### Changed
- **Converged Chamber cleanups ([skills/orchestrator/scripts/sync_memory.py](skills/orchestrator/scripts/sync_memory.py), [tests/test_package_contracts.py](tests/test_package_contracts.py), and [tests/test_sync_memory.py](tests/test_sync_memory.py)):** Removed the redundant `pages_dir.mkdir` and `if rendered_pages:` wrapper in `cmd_sync`, the redundant trailing `.strip()` in `extract_system_report`, the duplicate `list < sync` contract check in `test_package_contracts.py`, and the duplicate `assertLessEqual` in `test_paginate_blocks_linear_on_large_single_line`.

### Added
- **Closing `CogPrism v2.6.0 Chamber` audit ledger & Ticket 26 closure:** Added [docs/research/13-v206-cogprism-v260-closing-audit.md](docs/research/13-v206-cogprism-v260-closing-audit.md) documenting all four converged closing `Chamber` passes (`orch-v206-closing-chamber-20261207` through `orch-v206-grand-slam-chamber-20261207`, `0` Urgent defects and `0` Verified Cuts on the final run) and resolved [Ticket 26](.scratch/orchestrator-v1/issues/26-v206-closing-audit-utf8-stdout-and-cuts.md) (`Status: resolved`).

## [2.0.6] - 2026-12-07

### Fixed
- **Pre-investigation active-child check ordering (`D-01` across [skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md), [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md), and [tests/test_package_contracts.py](tests/test_package_contracts.py)):** Moved the non-Route-1 `manage_subagents(Action="list")` active-child check ahead of `Depth Matching & Read-Only Investigation` (while keeping both strictly before `Then run \`sync\`` and locking `list < Depth Matching < sync` in contract tests) so `Trunk Session` never reads half-mutated workspace files concurrently with an active `Execution Subagent`.
- **Swarm-fork origin root fix (`D-02` backed by `147`-worker local `/swarm` wire verification across [skills/orchestrator/scripts/sync_memory.py](skills/orchestrator/scripts/sync_memory.py), [skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md), [docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md](docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md), and [tests/test_sync_memory.py](tests/test_sync_memory.py)):** Removed the spoofable `[Message]` board-assignment heuristic (`You have just started. Your assignment (recorded on the board as #`) from `classify_origin()` after verifying all `146` clean `/swarm` workers boot with `step 0` `SYSTEM_MESSAGE/SYSTEM` and real forked workers (`f84130e1`) inject headerless (non-`[Message]`) `"You are @<worker>. Everything before this turn is @..."` framing; aligned `SKILL.md:L28-L29` and `ADR-0004:L9` with the real headerless framing and added spoof-resistance tests proving ordinary subagent `[Message]` payloads quoting board-assignment text remain `TRUNK` / `SPAWN_NEW`.

### Changed
- **Converged Chamber cleanup (`CUT-01`..`CUT-05`):** Removed duplicate `--force-spawn` / `RESUME_EXISTING` assertions in [tests/test_package_contracts.py](tests/test_package_contracts.py) (`CUT-01`); trimmed the redundant `-337` B `<plan>` author parenthetical from [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md) (`CUT-02`); and pruned the redundant `endswith("</SYSTEM_MESSAGE>")` guard, `exists` binding in `cmd_bind`, and unreachable `unknown command` `CliError` in [skills/orchestrator/scripts/sync_memory.py](skills/orchestrator/scripts/sync_memory.py) (`CUT-03`..`CUT-05`).

### Added
- **Empirical `/swarm` wire archive & remediated Ticket 25:** Appended Section 4 (`147`-worker local `/swarm` wire verification & `v2.0.6` resolution, retiring `[UNPROBED]`) to [docs/research/12-v205-cogprism-v260-clean-full-repo-audit.md](docs/research/12-v205-cogprism-v260-clean-full-repo-audit.md) and closed [Ticket 25](.scratch/orchestrator-v1/issues/25-v205-clean-full-repo-audit-remediation.md) (`Status: resolved`).

## [2.0.5] - 2026-12-02

### Fixed
- **Swarm-fork & board-assignment doc alignment (`D-01` across [skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md), [docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md](docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md), [tests/test_package_contracts.py](tests/test_package_contracts.py), and Historical Ticket `23` archived in [11-v1-to-v205-archived-telemetry-and-negative-results.md](docs/research/11-v1-to-v205-archived-telemetry-and-negative-results.md)):** Aligned Gate 2, Gate 3(a), and `ADR-0004` with `sync_memory.py` `classify_origin` (`test_sync_memory.py:L807-850`) to cover host-injected forked-swarm and board-assignment `<SYSTEM_MESSAGE>` worker prompts while excluding spoofed strings inside `<USER_REQUEST>`, model prose, or ordinary subagent `[Message]` payloads.

### Changed
- **Dead-code & duplication cleanup (`CUT-01`..`CUT-04`):** Removed the unused middle boolean from `_pop_leading_envelope` / `_pop_trailing_envelope` (`CUT-01`) and two redundant empty/existence guards (`atomic_write_text` pre-unlink `exists()` check and `cmd_sync` `is_empty` branch subsumed by `not folded`) in [skills/orchestrator/scripts/sync_memory.py](skills/orchestrator/scripts/sync_memory.py) (`841 -> 835` lines at `v2.0.5`) (`CUT-02`); trimmed `-455` bytes of duplicate terminal-state/anti-polling clauses from [skills/orchestrator/references/execution-protocol.md](skills/orchestrator/references/execution-protocol.md) while preserving `"consolidate and verify their outputs before returning one <report>"` (`CUT-03`); and removed the duplicate `"manage_task"` entry in `forbidden_protocol_tool` in [tests/test_package_contracts.py](tests/test_package_contracts.py) (`CUT-04`) from converged full-repo CogPrism audit `optb-single-orchestrator`.

### Notes
- Filed parked observation watch [Ticket 24](.scratch/orchestrator-v1/issues/24-v204-high-context-stdout-spills-and-markdown-reread-watch.md) (`Status: needs-triage`) capturing `be3088ce` live `v2.0.4` telemetry and 2 residual high-context tails without adding new `SKILL.md` prose.

## [2.0.4] - 2026-11-30

### Fixed
- **CogPrism Module 1 cross-file seam hardening (`D-01`–`D-06` across [skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md), [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md), [docs/adr/0007-session-bound-command-ownership.md](docs/adr/0007-session-bound-command-ownership.md), [tests/test_package_contracts.py](tests/test_package_contracts.py), and Historical Ticket `22`):** Aligned upfront uncertainty and post-background terminate-first read-only Q&A exemptions across `SKILL.md:L14`, `harnesses.md:L21`, and `ADR-0007` (falling back to targeted `read_file` slices, narrower read-only queries, or an honest limit report with zero `<plan>` dispatch); populated Windows PowerShell 5.1 single-quoted here-string (`@' ... '@ | py -3 -B -X utf8 -`), POSIX heredoc, `-B` bytecode, and concise stdout (`<= ~8 KB` before `output.txt`) bindings in `harnesses.md:L20` while keeping `SKILL.md:L52` from triggering superfluous Q&A `harnesses.md` reads; and added cross-file contract assertions for `SKILL.md`, `harnesses.md`, and `ADR-0007`.

### Changed
- **`Read-Discipline` trim (`CUT-03`–`CUT-05`):** Removed the dead ad-hoc navigator subagent parenthetical, the intra-line Command Ownership duplicate, host-specific `StartLine`/`EndLine` tokens from `SKILL.md:L52`, and the corresponding obsolete markers from `tests/test_package_contracts.py`.

### Added
- **CogPrism Module 1 audit ledger & cold-start/compaction verification archive:** Added [docs/research/10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md](docs/research/10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md) recording the complete 4-pass converged `orch-v203-audit-vs-v201-m1-20261130` ledger (`D-01`–`D-06`, `CUT-03`–`CUT-05`, `F3-01`–`F3-02`, `WALL-01`–`WALL-08`, `REJ-01`–`REJ-07`) and 4 unprimed local `v2.0.4` behavioral tests (374 KB JSON Q&A projection, 25s Q&A upfront refusal, 673-line pre-`sync` slicing/dispatch, and real-host `/compact` Turn 3 Q&A + Turn 4 Approve-First delta re-reads).

## [2.0.3] - 2026-11-30

### Changed
- **Zero-subagent-tax `Trunk` read discipline & `Pure-Navigator` retirement ([skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md), Historical Ticket `21`):** Retired the `0/610`-triggered mandatory/preferential `Pure-Navigator` `research`-routing clauses (`L34`, `L52`, `L68-L69`) while preserving `D-07` (`Depth Matching & Read-Only Investigation` strictly before `sync`), `SKILL.md:L54` (`"that must not guess"`), and `ADR-0004` optional ad-hoc read-only subagents (`path:Lstart-Lend` + objective symbol/heading anchors, no lengthy prose summaries or silent pre-filtering). Replaced with `Trimmed Proposal B` zero-latency read discipline covering: (1) `ADR-0007` synchronous read-only projection (`py -3 -B -c` / `python3 -B -c`) for bounded `.json`/`.jsonl`/`output.txt` files with all `4` `Screen` safety guards (keys/counts-first with `read_file` slice fallback, concise stdout cap, PowerShell single-quoted inline double-quote hygiene, and read-only Q&A backgrounded-command termination falling back directly to `read_file` slices instead of `<plan>`); (2) harness-agnostic index/heading-first targeted `StartLine`/`EndLine` slicing with full-read fallback (`CUT-02` standalone, zero FastKit coupling or rigid numeric caps); and (3) post-compaction `D-03` delta re-reads restricting full verbatim re-reads to protocol/reference docs (`SKILL.md`, `harnesses.md`).
- **Contract test migration ([tests/test_package_contracts.py](tests/test_package_contracts.py)):** Replaced `test_ticket19_pure_navigator_and_investigate_before_sync_contracts` with `test_ticket21_trunk_read_discipline_and_investigate_before_sync_contracts`, verifying `Pure-Navigator` retirement (`F3-1`), preserved `SKILL.md:L54` (`F3-2`), `Trimmed Proposal B` markers, `D-02` Step 6 / Exit 1 / Exit 2 coverage, `D-07` ordering, `CUT-01`, and `CUT-02`.

### Added
- **Full-corpus `512K flat1m` telemetry & CogPrism Module 2 archive:** Added [docs/research/09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md](docs/research/09-v202-live-telemetry-and-cogprism-m2-trunk-read-redesign.md) (`1,180` valid DBs / `37,725` deduplicated steps under `512K flat1m`, `v2.0.2` `50/50` stateless `Execution Subagent` and `-94.5%` `D-07` validation, `19.1%` / `643.8 KB` machine-artifact read diagnosis, and CogPrism Module 2 `RECOMMEND_B` ledger).

## [2.0.2] - 2026-11-29

### Added
- **Standalone Pure-Navigator read-only offloading ([skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md), Historical Ticket `19`):** Added host-agnostic, zero-dependency Pure-Navigator guidance covering `Direct Answer Gate` read-only reviews, `Trunk Session` planning investigation, and `[plan review]` Exit 1 / Exit 2 follow-up dispatches (`D-02`), keeping small known targets, localized slices, and verbatim protocol/reference docs on direct reads (`D-03`), falling back gracefully when no isolated read-only navigator subagent is available (`D-06`), and falling back to full reads whenever returned `path:Lstart-Lend` coordinates miss or remain ambiguous.
- **Contract coverage ([tests/test_package_contracts.py](tests/test_package_contracts.py)):** Added `test_ticket19_pure_navigator_and_investigate_before_sync_contracts` locking investigate-before-`sync` ordering, zero FastKit coupling / zero rigid numeric caps (`CUT-02`), and zero `sync_memory.py` Part-2 reminder bloat (`CUT-01`).
- **Full-corpus `v2.0.1` validation & CogPrism audit records:** Added [docs/research/07-v2-live-production-telemetry-and-l0-5-validation.md](docs/research/07-v2-live-production-telemetry-and-l0-5-validation.md) (`161` stateless dispatches, `862` conversations / `31,020` steps, `3/3` rollback gates passed, `L0-5` Core Dual-Brain `-24.9%` `1x` / `-44.3%` `Sub-3x` vs `L0-2`, `flat1m` billing verification) and [docs/research/08-ticket19-pre-implementation-cogprism-audit.md](docs/research/08-ticket19-pre-implementation-cogprism-audit.md) (3-pass converged Module 1 audit), closed Historical Ticket `13` as `resolved`, and closed Historical Ticket `20` as `wontfix` (`1.78%` `1x` ceiling and natural Post-FastKit resolution).

### Fixed
- **Investigate-before-`sync` planning order ([skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md), `D-07`):** Reordered `Depth Matching & Read-Only Investigation` strictly ahead of `Synchronize Before Dispatch` so read-only investigation and any async navigator Route 3 return complete cleanly before staging `pages/` and `pending_sync`, eliminating stale pages and double-`sync` overhead.

## [2.0.1] - 2026-11-22

### Fixed
- **`P2-1` pre-`sync` active-child ordering ([skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md), [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md)):** Moved the non-Route-1 `manage_subagents(Action="list")` running check before `sync` so an active child never overlaps and `pages/` or `pending_sync` are never staged prior to a §4 yield or `kill` + `reset` (preserving `cmd_reset` `-1` UI-rewind isolation).
- **Wording cleanups:** Removed two stale `v1.x` continuation phrases (`harnesses.md` §4 `reset` parenthetical and `execution-protocol.md` §1 `"or continuation"`).

### Added
- **Public benchmark & Pareto consolidation:** Added [docs/research/06-v2-stateless-benchmark-and-pareto-evaluation.md](docs/research/06-v2-stateless-benchmark-and-pareto-evaluation.md) synthesizing the `281`-trajectory / `17,414`-step telemetry corpus, `314` Official Native switch measurements, `75`-dispatch right-brain memory probe and `sim-vs-sim` backtests, `10`-scenario Pareto evaluation, cross-model scaling, honest trade-offs, and `L0-5` rollback criteria; added a superseded pointer note in [docs/research/05-production-telemetry-ttl-and-lifecycle-audit.md](docs/research/05-production-telemetry-ttl-and-lifecycle-audit.md) §6.
- **Repository & CI polish:** Added [LICENSE](LICENSE) (MIT), [CHANGELOG.md](CHANGELOG.md), [.github/workflows/test.yml](.github/workflows/test.yml) (Python `3.10`–`3.13` on `ubuntu-latest`), upgraded bilingual showcase [README.md](README.md) and [README.zh-CN.md](README.zh-CN.md), refreshed [plugin.json](plugin.json) metadata, and locked `P2-1` ordering in [tests/test_package_contracts.py](tests/test_package_contracts.py).

## [2.0.0] - 2026-11-22

### Changed (Breaking Architectural Simplification)
- **Stateless `Always-New` `Execution Subagent` (`SPAWN_NEW` on every dispatch, `N_max = 1`):** Removed `RESUME_EXISTING`, `Pure q=0` child-log scanning, `prefix_digest`, incremental `delta pages`, `--tier`, `--force-spawn`, `--subagent-transcript`, `~30`-turn self-counted interim cadence, dual-track `<plan>` phrasing, and `idle` nudges—cutting [skills/orchestrator/scripts/sync_memory.py](skills/orchestrator/scripts/sync_memory.py) by `-32.0%` (`1,237 -> 841` lines) and removing `879` net lines across `19` tracked files.
- **Minimal `state.json` schema with zero-purge hot upgrade:** Reduced `state.json` from `14` fields to `5` (`4` top-level keys plus `pending_sync.synced_through`) while cleanly tolerating and stripping legacy `v1.1.x` / `v1.2.x` keys on upgrade.
- **Eliminated `10 KB / N` cross-dispatch compaction truncation:** Because `N_max = 1` holds on every dispatch, active `<plan>` bodies preserve `~8.6–8.8 KB` across child compaction rather than shrinking to `~(10240/N - 127)` bytes.

### Added
- **Five red-team safety guardrails:** Pre-dispatch running-child guard and post-compaction retired-child cleanup, §4 child `transcript.jsonl` salvage check before respawn (preventing duplicate non-idempotent commits/pushes), Exit 1/2 `<plan>` restatement of prior failed attempts, `R1` self-contained `<plan>` guard, and `cmd_reset` `-1` retirement watermark when `pending_sync is None` (closing UI-rewind cancel races).
- **L0-5 watch & rollback anchor:** Recorded `v2.0.0` projections and `3` objective `L0-5` rollback criteria against tagged `v1.2.1` (`1511ee5`) in Historical Ticket `13` (archived in [docs/research/11](docs/research/11-v1-to-v205-archived-telemetry-and-negative-results.md) and validated in [docs/research/07](docs/research/07-v2-live-production-telemetry-and-l0-5-validation.md)).

## [1.2.1] - 2026-11-22 *(Tagged Rollback Baseline for Stateful `RESUME_EXISTING`: `1511ee5`)*

### Fixed
- **Self-contained `<plan>` restatement (`R1`):** Explicitly prevented `Trunk Session` from omitting remaining paths, verification commands, or `Re-plan if:` triggers based on prior dispatches (which are never exported to `pages/page_*.md`).
- **Envelope & rotation hardening:** Tightened `RESUME_EXISTING` `send_message` reminder offset below `1,100` UTF-8 bytes (`N <= 8/9` resilience), fixed Turn-1 Empty-Grace `last_synced_step == -1` cost rotation bypass, popped stale `lmw_bytes` in `cmd_bind`, pruned `-29` dead LOC and `~1.44 KB` redundant prompt prose, and closed `Ticket 15` into `M2`/`M5`.

## [1.2.0] - 2026-11-22

### Added
- **Clock-free `Pure q=0` expected-cost right-brain rotation:** Added `0.60 * C_old > 1.55 * C_new + 15,000` rotation via EOF reverse child-`CHECKPOINT` scanning, zero-extra-turn batched `kill` of `retired_subagent_id`, settled-dispatch investigation skip in `SKILL.md`, and `< 600` UTF-8 byte `SPAWN_NEW` re-read offset pinning.

## [1.1.4] - 2026-11-22

### Added
- **Post-compaction protocol re-read & failure excerpt cap:** Added silent one-time post-compaction re-read of [skills/orchestrator/references/execution-protocol.md](skills/orchestrator/references/execution-protocol.md) (`Ticket 16`) and capped failure excerpts in `<report> §3` to `<=15` verbatim lines (`first error + final summary`, `Ticket 17`).

## [1.1.3] - 2026-11-22

### Fixed & Added
- **State machine & Official alignment:** Hardened `sync_memory.py` (`C1` fast-path/companion handling, rewind/corrupt-state guards), aligned Official `Direct Answer Gate`, `Approve-First`, and `git log --stat` checks, adopted native `waiting_for_dependents` guard (`Ticket 12`), and established `L0-5` watch (`Ticket 13`) + full-corpus dual-axis evaluation (`Ticket 14`).

## [1.1.2] - 2026-11-22

### Changed
- **Unified Dual-Brain Scope & orthogonal native subagents:** Clarified that `orchestrator` governs strictly the single bound `Execution Subagent`, while `Isolated Subagents` (`research`, `egm-*`, `code-review`) remain orthogonal and untouched by `orchestrator-tier:`, and unblocked `depth=2` in-plan child delegation (`Ticket 11`, [ADR-0004](docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md)).

## [1.1.1] - 2026-11-20

### Fixed
- **Reactive async command ownership:** Enforced non-polling reactive await for started commands and child subagents (`Ticket 10`).

## [1.1.0] - 2026-11-20

### Added
- **Session-bound command ownership ([ADR-0007](docs/adr/0007-session-bound-command-ownership.md)):** Enforced symmetric no-yield-while-running invariant across `Trunk Session` and `Execution Subagent`, Antigravity `10,000 ms` wait cap isolation, and three-tier `[plan review]` verification ladder (`Ticket 08`).
- **SSOT thin-pointer adoption & telemetry audit:** Slimmed `README.md` and `README.zh-CN.md` adoption snippets `< 1,000` bytes (`Ticket 09`) and published [docs/research/05-production-telemetry-ttl-and-lifecycle-audit.md](docs/research/05-production-telemetry-ttl-and-lifecycle-audit.md).

## [1.0.0] - 2026-11-19

### Added
- **Initial Antigravity V1 pure-skill release:** Published root [plugin.json](plugin.json), `skills/orchestrator/` (`SKILL.md`, `execution-protocol.md`, `harnesses.md`, zero-dependency stdlib `sync_memory.py`), `Seam 1` + `Seam 2A` test suites, [ADR-0001](docs/adr/0001-unified-subagent-report-return-into-plan-review.md)–[ADR-0006](docs/adr/0006-pareto-boundary-reject-lifecycle-hooks-and-workflow-carrier.md), and foundational research `01`–`04`.
