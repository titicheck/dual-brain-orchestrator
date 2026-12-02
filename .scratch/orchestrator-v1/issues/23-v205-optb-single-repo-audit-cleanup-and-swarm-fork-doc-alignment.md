# 23: v2.0.5 Single-Repo Audit Cleanup and Swarm-Fork Doc Alignment

**What to build:** Implement and release **`orchestrator v2.0.5`** applying all `5` converged findings from the full-repo CogPrism audit `optb-single-orchestrator` (`41` files / `481.5 KB`, `2` passes, `678.92s`, `CONVERGED / ZERO_EDITS`, `Q1 = false`): `0` Slice-1 Urgent defects, `1` Slice-2 `MINOR/FAIL_SAFE` defect (`D-01`), and `4` verified subtractive cleanups (`CUT-01`..`CUT-04`) across [SKILL.md](../../../skills/orchestrator/SKILL.md), [ADR-0004](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md), [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py), [execution-protocol.md](../../../skills/orchestrator/references/execution-protocol.md), [test_package_contracts.py](../../../tests/test_package_contracts.py), and release metadata ([plugin.json](../../../plugin.json), [README.md](../../../README.md), [README.zh-CN.md](../../../README.zh-CN.md), [CHANGELOG.md](../../../CHANGELOG.md)).

**Blocked by:** None

**Category:** cleanup / docs / bugfix

**Status:** resolved

**References:** [Ticket 22](22-v204-cogprism-m1-seam-hardening-and-read-discipline-trim.md) | [Ticket 24](24-v204-high-context-stdout-spills-and-markdown-reread-watch.md) | [ADR-0004](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md) | [ADR-0005](../../../docs/adr/0005-universal-native-subagent-carrier-and-swarm-deference.md) | [SKILL.md](../../../skills/orchestrator/SKILL.md) | [execution-protocol.md](../../../skills/orchestrator/references/execution-protocol.md) | [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) | [test_package_contracts.py](../../../tests/test_package_contracts.py) | [test_sync_memory.py](../../../tests/test_sync_memory.py)

---

## Converged Audit Findings (`optb-single-orchestrator`)

Full-repository single-repo CogPrism audit (`41` files / `481.5 KB`, `2` passes, `678.92s`, `CONVERGED / ZERO_EDITS`, `Q1 = false`) confirmed zero Urgent/architecture defects (`Slice 1` empty) and surfaced `1` minor documentation lag plus `4` dead-code/duplication trims:

1. **`D-01` (`MINOR/FAIL_SAFE`) -- Swarm-Fork & Board-Assignment Doc Alignment:**
   - [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) `classify_origin` already detects host-injected forked-swarm (`"You are @<worker> on the swarm."` + `"Everything before this turn is @... conversation history."`) and board-assignment (`"You have just started. Your assignment (recorded on the board as #...)"`) `<SYSTEM_MESSAGE>` worker prompts while excluding spoofed strings inside `<USER_REQUEST>`, model prose, or ordinary subagent `[Message]` payloads (`test_sync_memory.py:L807-850`), failing safe with `SKIP_SUBAGENT_SESSION` and zero disk writes.
   - Updated [SKILL.md](../../../skills/orchestrator/SKILL.md#L28-L29) (Gate 2 and Gate 3(a)) and [ADR-0004](../../../docs/adr/0004-coexistence-boundaries-and-foreman-subagent-delegation.md#L12-L13) (Gate 2 and Gate 3) so uncompacted doc checks match `sync_memory.py` without an extra `check-origin`/`sync` hop, and locked `"forked-swarm"` and `"board-assignment"` parity in [test_package_contracts.py](../../../tests/test_package_contracts.py).
2. **`CUT-01` -- Unused Return Value in Envelope Stripping:**
   - Removed the unused middle `bool` (`open_tag == "<ADDITIONAL_METADATA>"`) from `_pop_leading_envelope` and `_pop_trailing_envelope` in [sync_memory.py](../../../skills/orchestrator/scripts/sync_memory.py) after verifying `extract_user_input` is the sole caller in the repository.
3. **`CUT-02` -- Redundant Empty/Existence Guards in `sync_memory.py`:**
   - Removed the redundant `if tmp_path.exists():` check directly preceding `tmp_path.unlink(missing_ok=True)` in `atomic_write_text`, and removed the redundant `is_empty` (`not transcript_path.exists() or transcript_path.stat().st_size == 0`) check strictly subsumed by `if not folded:` in `cmd_sync`.
   - Reduced `sync_memory.py` from `841` to `835` lines and updated the package-map line counts in [README.md](../../../README.md#L104) and [README.zh-CN.md](../../../README.zh-CN.md#L104).
4. **`CUT-03` -- Duplicate Terminal-State & Anti-Polling Clauses in `execution-protocol.md`:**
   - Trimmed `-455` bytes (`5,615 -> 5,160` bytes) of repeated terminal-state, anti-polling, and terminate-first phrasing at [execution-protocol.md](../../../skills/orchestrator/references/execution-protocol.md#L41) and `L53` (already specified in `L19`, `L31`, and `harnesses.md`), strictly preserving `"consolidate and verify their outputs before returning one <report>"` and every contract marker tested by `test_package_contracts.py`.
5. **`CUT-04` -- Duplicate Contract Token Entry:**
   - Removed the duplicate `"manage_task"` item inside `forbidden_protocol_tool` in [test_package_contracts.py](../../../tests/test_package_contracts.py#L303-L318) (already asserted in `forbidden_host_token` directly above), bumped the `plugin.json` version lock to `"2.0.5"`, and added `D-01` alignment assertions.

---

## Acceptance Criteria

- [x] Align `SKILL.md` (`L28-L29`) and `ADR-0004` (`L12-L13`) with `sync_memory.py` forked-swarm / board-assignment worker detection (`D-01`) and lock via contract test.
- [x] Apply `CUT-01` and `CUT-02` in `skills/orchestrator/scripts/sync_memory.py` (`841 -> 835` lines) and synchronize line counts in `README.md` (`L104`) and `README.zh-CN.md` (`L104`).
- [x] Apply `CUT-03` in `skills/orchestrator/references/execution-protocol.md` (`-455` bytes, `5,615 -> 5,160` bytes) while preserving all required nested-subagent consolidation and `<report>` contract markers.
- [x] Apply `CUT-04`, `"2.0.5"` version lock, and `D-01` assertion in `tests/test_package_contracts.py`, and update `plugin.json`, `README.md`, `README.zh-CN.md`, and `CHANGELOG.md` for `v2.0.5`.
- [x] File parked observation watch [Ticket 24](24-v204-high-context-stdout-spills-and-markdown-reread-watch.md) (`Status: needs-triage`) for `be3088ce` high-context residual tails without adding new `SKILL.md` prose.
- [x] Pass full `py -3 -B -m unittest discover -s tests -t . -v` (`34/34 OK`), ASCII/privacy/hygiene checks (`0` `__pycache__`, `0` local-user path hits), `11/11` SHA256 mirror parity and `34/34 OK` in the installed plugin directory, and commit/push `v2.0.5` to `origin/main`.
