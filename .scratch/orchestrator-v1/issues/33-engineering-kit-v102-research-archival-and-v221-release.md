# 33: Engineering Kit v1.0.2 Alignment, Frozen Research Archival, and v2.2.1 Release

**What to build:** Align [AGENTS.md](../../../AGENTS.md) with `engineering-kit` `v1.0.2`, archive all 16 frozen historical research snapshots (`01`–`16`, `317.8 KB`) from `docs/research/` into Git-tracked `.scratch/archive/research/` with deterministic relative-link rewrites, extend `_is_historical_snapshot()` in [test_package_contracts.py](../../../tests/test_package_contracts.py), bump release anchors from `2.2.0` to `2.2.1`, sync the local plugin mirror, and publish GitHub Release `v2.2.1` with `orchestrator-v2.2.1.zip`.

**Blocked by:** None

**Category:** docs / release

**Status:** resolved

**References:** [AGENTS.md](../../../AGENTS.md) | [README.md](../../../README.md) | [README.zh-CN.md](../../../README.zh-CN.md) | [CHANGELOG.md](../../../CHANGELOG.md) | [plugin.json](../../../plugin.json) | [hero-banner.svg](../../../docs/assets/hero-banner.svg) | [test_package_contracts.py](../../../tests/test_package_contracts.py) | [Ticket 32](32-engineering-kit-v101-template-alignment.md)

---

## Scope & Decisions

- Sync [AGENTS.md](../../../AGENTS.md) byte-for-byte with `engineering-kit` `v1.0.2` `templates/project/AGENTS.md` (`17` lines, LF).
- Move all 16 frozen historical research snapshots (`01`–`16`, `317.8 KB` of `625.5 KB` active non-`.scratch/` footprint = `-50.8%`) via `git mv` into `.scratch/archive/research/` and remove empty `docs/research/`.
- Rewrite relative markdown links deterministically via `posixpath.relpath`: preserve `45` sibling links inside the 16 archived files, rewrite `384` outbound depth-shifted links, and rewrite `86` inbound links across `README.md`, `README.zh-CN.md`, `CHANGELOG.md`, `docs/adr/`, `.out-of-scope/host-physical-ux-and-runtime-ceilings.md`, and `.scratch/orchestrator-v1/issues/` with `0` line shift.
- Update `_is_historical_snapshot()` in [test_package_contracts.py](../../../tests/test_package_contracts.py) to also recognize `.scratch/archive/research/NN-*.md` (covering `36` historical out-of-bounds `#L` anchors).
- Bump release anchors from `2.2.0` to `2.2.1` in [plugin.json](../../../plugin.json), [README.md](../../../README.md), [README.zh-CN.md](../../../README.zh-CN.md), [hero-banner.svg](../../../docs/assets/hero-banner.svg), and prepend `## [2.2.1] - 2027-01-01` in [CHANGELOG.md](../../../CHANGELOG.md).
- Keep `skills/orchestrator/**`, `docs/adr/0000`, `docs/adr/0001`, `docs/adr/0003`, `GLOSSARY.md`, `docs/agents/*`, `tests/test_sync_memory.py`, and `docs/assets/architecture-vs-official.svg` strictly `0-diff`.
- Sync the exact 8-file runtime allowlist to the local plugin mirror, validate strictly, build and verify `orchestrator-v2.2.1.zip`, commit cleanly on `main`, tag `v2.2.1`, push `main` and `v2.2.1`, and publish GitHub Release `v2.2.1`.

---

## Acceptance Criteria

- [x] `AGENTS.md` synced byte-for-byte with `engineering-kit` `v1.0.2` template (`17` lines, LF).
- [x] All 16 frozen research notes moved via `git mv` to `.scratch/archive/research/`, empty `docs/research/` removed, and all internal/external relative links rewritten with `0` line shift.
- [x] `_is_historical_snapshot()` in `tests/test_package_contracts.py` recognizes `.scratch/archive/research/NN-*.md`.
- [x] Release anchors bumped from `2.2.0` to `2.2.1` across `plugin.json`, `README.md`, `README.zh-CN.md`, `docs/assets/hero-banner.svg`, and `CHANGELOG.md`.
- [x] Full `unittest` suite passes (`30/30 OK`) after final edits.
- [x] `4/4` template SHA-256 parity (`AGENTS.md`, `docs/agents/*`), `8/8` local mirror SHA-256 parity, `8/8` zip-root SHA-256 parity, and `agy plugin validate --strict` PASS on both mirror and extracted zip.
- [x] Zero unintended diffs on untouched files (`skills/orchestrator/**`, `docs/adr/0000`, `0001`, `0003`, `GLOSSARY.md`, `docs/agents/*`, `tests/test_sync_memory.py`, `architecture-vs-official.svg`).
- [x] Single clean commit on `main`, annotated tag `v2.2.1`, pushed to `origin`, GitHub Release `v2.2.1` published with `orchestrator-v2.2.1.zip` verified, and temporary scratch directory cleaned up.

---

## Comments

- **2027-01-01:** Opened Ticket 33 to track `engineering-kit` `v1.0.2` alignment, archival of frozen research snapshots `01`–`16`, and the `v2.2.1` release.
- **2027-01-01 (Closure):** Synced `AGENTS.md` byte-for-byte with `engineering-kit` `v1.0.2`, moved all 16 frozen historical research snapshots (`01`–`16`, `317.8 KB` / `50.8%` of active non-`.scratch/` footprint) via `git mv` into `.scratch/archive/research/` (removing empty `docs/research/`), rewrote `384` outbound and `86` inbound relative markdown links (`45` sibling links preserved, `0` line shift), extended `_is_historical_snapshot()` in `tests/test_package_contracts.py`, bumped release anchors to `2.2.1`, synced local plugin mirror, and built `orchestrator-v2.2.1.zip`. Verified: `py -3 -B -X utf8 -m unittest discover -s tests -t . -v` (`30/30 OK`, `10.252s`), `4/4` template SHA-256 parity, `8/8` mirror SHA-256 parity (`0` extra/missing, `0` `__pycache__`), `8/8` zip-root SHA-256 parity (`59,905` bytes, SHA-256 `06369659bfae1b9ba4837ad84cc6d391cf18e9a0d2a18500bd1786ed4e20cf94`), `agy plugin validate --strict` PASS (exit `0` on both mirror and extracted zip), `.out-of-scope/` exact `20` lines, and `0-diff` on all protected paths (`skills/orchestrator/**`, `ADR-0000`, `ADR-0001`, `ADR-0003`, `GLOSSARY.md`, `docs/agents/*`, `tests/test_sync_memory.py`, `architecture-vs-official.svg`). Re-verified `unittest` after this closure edit prior to commit, tag `v2.2.1`, push, and GitHub Release publication. Resolved.
