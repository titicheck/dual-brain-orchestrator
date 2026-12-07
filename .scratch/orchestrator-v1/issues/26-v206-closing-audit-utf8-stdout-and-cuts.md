# 26: v2.0.6 Closing Audit UTF-8 Stdout Fix and Chamber Cuts (D-01, CUT-01..03)

**What to build:** Archive the converged `v2.0.6` closing `CogPrism v2.6.0 Chamber` audit (`orch-v206-closing-chamber-20261207`) and remediate `D-01` (`cp936`/`gbk` stdout corruption/crash on non-ASCII `--state-dir` paths) plus `CUT-01..03` before running the follow-up Module 1 `Chamber` verification and any release version bump.

**Blocked by:** None

**Category:** bugfix / cleanup

**Status:** resolved

**References:** [13-v206-cogprism-v260-closing-audit.md](../../../docs/research/13-v206-cogprism-v260-closing-audit.md) | [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) | [harnesses.md](../../../skills/orchestrator/references/harnesses.md) | [test_sync_memory.py](../../../tests/test_sync_memory.py) | [test_package_contracts.py](../../../tests/test_package_contracts.py) | [ADR-0002](../../../docs/adr/0002-checkpoint-bounded-living-memory-inheritance.md)

---

## Summary & Remediation Scope

See [13-v206-cogprism-v260-closing-audit.md](../../../docs/research/13-v206-cogprism-v260-closing-audit.md) (Sections 2 and 3) for the full converged `orch-v206-closing-chamber-20261207` ledger (`0` Urgent defects, `1` Polish defect `D-01`, `3` cuts `CUT-01..03`, `Q1 = false`, `WALL-01..04`).

| Item | Severity / Type | Target | Remediation |
|---|---|---|---|
| `D-01` | `MINOR / DATA_CORRUPTION` | [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py), [harnesses.md](../../../skills/orchestrator/references/harnesses.md), [test_sync_memory.py](../../../tests/test_sync_memory.py) | Reconfigured `sys.stdout` (`utf-8`) and `sys.stderr` (`utf-8`, `errors="replace"`) at the start of `main()`, added `-X utf8` to the four CLI invocations in [harnesses.md](../../../skills/orchestrator/references/harnesses.md#L29) (`L29`, `L36`, `L44`, `L50`), and added `test_sync_stdout_utf8_non_ascii_state_dir_without_pythonutf8` (`PYTHONUTF8`/`PYTHONIOENCODING` stripped, CJK/Latin/Greek/emoji path). |
| `CUT-01` | Zero-behavior-change cleanup | [test_package_contracts.py](../../../tests/test_package_contracts.py) | Removed redundant `list < sync` check in `test_v200_stateless_always_new_contracts` (subsumed by `list < Depth Matching & Read-Only Investigation < Then run sync`). |
| `CUT-02` | Zero-behavior-change cleanup | [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) | Removed redundant `pages_dir.mkdir(parents=True, exist_ok=True)` in `cmd_sync` (covered by `atomic_write_text`). |
| `CUT-03` | Zero-behavior-change cleanup | [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) | Removed redundant trailing `.strip()` on the `<report>...</report>` slice in `extract_system_report`. |
| Follow-up `D-01` | `MINOR / PERF_OOM_SCALE` (`orch-v206-post-t26-chamber-20261207`) | [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py), [test_sync_memory.py](../../../tests/test_sync_memory.py) | Converted `paginate_blocks` (`_page_fits`, `_max_fitting_line_end`, `_max_fitting_char_end`, cursor `char_pos`) to strict `O(N)` (`12 MB` single-line CLI `sync`: `10.266s -> 0.710s`), and added `test_paginate_blocks_linear_on_large_single_line` (`8 MB` ASCII + `200,000`-char CJK). |
| Follow-up `CUT-01` | Zero-behavior-change cleanup (`orch-v206-post-t26-chamber-20261207`) | [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) | Removed redundant `if rendered_pages:` wrapper around `for page_num, rendered in enumerate(rendered_pages, start=1):` in `cmd_sync`. |
| Run 4 `D-01` | `MINOR / SILENT_FAIL_OPEN` (`orch-v206-pre-v207-final-chamber-20261207`) | [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py), [test_sync_memory.py](../../../tests/test_sync_memory.py) | Restricted `fold_jsonl_file` `json.JSONDecodeError` tolerance strictly to unterminated EOF lines (`line_idx == len(raw_lines) - 1 and not line.endswith("\r")`), removed `last_non_empty_idx`, and added `test_newline_terminated_corrupt_last_line_fails_closed`. |
| Run 4 `CUT-01` | Zero-behavior-change cleanup (`orch-v206-pre-v207-final-chamber-20261207`) | [test_sync_memory.py](../../../tests/test_sync_memory.py) | Deleted duplicate `assertLessEqual(len(p.encode("utf-8")), sync_memory.MAX_PAGE_BYTES)` directly above `assertLess` in `test_paginate_blocks_linear_on_large_single_line`. |
| Run 5 `D-01` | `MINOR / SILENT_FAIL_OPEN` (`orch-v206-grand-slam-chamber-20261207`) | [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py), [test_sync_memory.py](../../../tests/test_sync_memory.py) | Unified UTF-8 decoding and JSON parsing in `fold_jsonl_file` into a single `raw_bytes.splitlines(keepends=True)` loop sharing `is_unterminated_eof` across `\n`, `\r\n`, and bare `\r`, and added `cr_spaces`, `bad_utf8_cr`, and `bare_cr_records` (`\u2028`/`\u2029`) regression cases. |

---

## Acceptance Criteria

- [x] Archived full converged `orch-v206-closing-chamber-20261207` ledger (Sections 1-3), follow-up `orch-v206-post-t26-chamber-20261207` ledger + `O(N)` timings (Section 4), pre-`v2.0.7` `orch-v206-pre-v207-final-chamber-20261207` ledger + fail-closed JSONL fix (Section 5), and final closing `orch-v206-grand-slam-chamber-20261207` ledger + bare-`\r` root fix + `v2.0.7` release (Section 6) in [13-v206-cogprism-v260-closing-audit.md](../../../docs/research/13-v206-cogprism-v260-closing-audit.md).
- [x] (`D-01`) Forced UTF-8 `stdout`/`stderr` in `sync_memory.py` `main()`, added `-X utf8` in [harnesses.md](../../../skills/orchestrator/references/harnesses.md), and added the non-ASCII `--state-dir` subprocess regression test without `PYTHONUTF8`/`PYTHONIOENCODING` in [test_sync_memory.py](../../../tests/test_sync_memory.py).
- [x] (`CUT-01..03`) Removed redundant `list < sync` check in [test_package_contracts.py](../../../tests/test_package_contracts.py), redundant `pages_dir.mkdir` in `cmd_sync`, and redundant trailing `.strip()` in `extract_system_report`.
- [x] (Follow-up `D-01` & `CUT-01`) Optimized `paginate_blocks` to strict `O(N)`, removed redundant `if rendered_pages:` in `cmd_sync`, and added `test_paginate_blocks_linear_on_large_single_line` in [test_sync_memory.py](../../../tests/test_sync_memory.py).
- [x] (Run 4 `D-01` & `CUT-01`) Restricted `fold_jsonl_file` `json.JSONDecodeError` tolerance to unterminated EOF lines, deleted duplicate `assertLessEqual` in `test_paginate_blocks_linear_on_large_single_line`, and added `test_newline_terminated_corrupt_last_line_fails_closed` in [test_sync_memory.py](../../../tests/test_sync_memory.py).
- [x] (Run 5 `D-01` & `0` Cuts) Unified `fold_jsonl_file` onto `raw_bytes.splitlines(keepends=True)` for consistent bare-`\r` fail-closed/record-separator handling, verified `0` Urgent defects and `0` Verified Cuts in `orch-v206-grand-slam-chamber-20261207`, and extended `test_newline_terminated_corrupt_last_line_fails_closed` (`cr_spaces`, `bad_utf8_cr`, `bare_cr_records` with literal `\u2028`/`\u2029`).
- [x] Full repository test suite passes (`py -3 -B -X utf8 -m unittest discover -s tests -t . -v`, `39/39 OK`).
- [x] Follow-up Module 1 `CogPrism v2.6.0 Chamber` verification on the updated repository passes cleanly.
- [x] Version bump (`plugin.json`, `README*`, `tests/test_package_contracts.py`, `CHANGELOG.md`), 8-file runtime allowlist installed plugin sync (`8/8` SHA256 parity + `agy plugin validate --strict`), commit, and push completed (`v2.0.7`).
