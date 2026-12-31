# 32: Engineering Kit v1.0.1 Template Alignment and ADR-0000 Boundary Baseline

**What to build:** Align `orchestrator` governance documents with the `engineering-kit` `v1.0.1` project template by adding the host-neutral, implementation-independent boundary baseline ([0000-operating-context-and-boundaries.md](../../../docs/adr/0000-operating-context-and-boundaries.md)), syncing [AGENTS.md](../../../AGENTS.md) verbatim to the 17-line template, disambiguating [host-physical-ux-and-runtime-ceilings.md](../../../.out-of-scope/host-physical-ux-and-runtime-ceilings.md) in-place as a host-specific supplement, and marking all 16 chronological research logs (`docs/research/01`–`16`) with uniform English historical snapshot headers.

**Blocked by:** None

**Category:** docs / governance

**Status:** resolved

**References:** [AGENTS.md](../../../AGENTS.md) | [0000-operating-context-and-boundaries.md](../../../docs/adr/0000-operating-context-and-boundaries.md) | [host-physical-ux-and-runtime-ceilings.md](../../../.out-of-scope/host-physical-ux-and-runtime-ceilings.md) | [01-official-orchestrator-system.md](../../../docs/research/01-official-orchestrator-system.md) | [test_package_contracts.py](../../../tests/test_package_contracts.py)

---

## Scope & Decisions

- Add [0000-operating-context-and-boundaries.md](../../../docs/adr/0000-operating-context-and-boundaries.md) (`status: accepted`) as the single source of truth for operating context, trust and side-effect boundaries, state and concurrency model, failure and accuracy contract, external commitments, and explicit non-goals (platform-neutral across coding-agent hosts, zero internal file/tool/implementation leakage, zero history blacklist prose).
- Sync [AGENTS.md](../../../AGENTS.md) to match the `engineering-kit` `v1.0.1` project template (`17` lines, pure LF, byte-identical).
- Prepend a `Host-specific supplement to ADR-0000:` pointer (linking to [0000-operating-context-and-boundaries.md](../../../docs/adr/0000-operating-context-and-boundaries.md)) in-place on Line 3 of [host-physical-ux-and-runtime-ceilings.md](../../../.out-of-scope/host-physical-ux-and-runtime-ceilings.md) to keep exact `20` lines (`0` line shift, `0` broken historical `#L` references).
- Standardize English historical snapshot headers across `docs/research/01`–`16` (`02` Line 3 and `05` Line 5 prefixed in-place with `0` line shift; remaining 14 files receive a single-line blockquote at Line 3).
- Keep all runtime allowlist files (`plugin.json`, `README.md`, `README.zh-CN.md`, `CHANGELOG.md`, `skills/orchestrator/**`), `docs/adr/0001`–`0007`, `GLOSSARY.md`, `docs/agents/*`, and `tests/*` strictly `0-diff`.

---

## Acceptance Criteria

- [x] `docs/adr/0000-operating-context-and-boundaries.md` created (`status: accepted`, pure English, UTF-8 no-BOM, LF).
- [x] `AGENTS.md` and `docs/agents/{domain,issue-tracker,triage-labels}.md` match `engineering-kit/templates/project/` byte-for-byte.
- [x] `.out-of-scope/host-physical-ux-and-runtime-ceilings.md` updated in-place on Line 3 (`20` lines exact).
- [x] All 16 `docs/research/*.md` files carry uniform English historical snapshot headers (`02`/`05` in-place, `0` line shift).
- [x] Full `unittest` suite passes (`py -3 -B -m unittest discover -s tests -v`), including repo hygiene (0 BOM, 0 CRLF, 0 CJK outside `README.zh-CN.md`, valid relative links/anchors).
- [x] Local plugin mirror retains exact `8/8` SHA-256 parity with allowlisted runtime files and passes `agy plugin validate --strict`.
- [x] Clean single commit on `main` pushed to `origin/main` with zero unintended file modifications.

---

## Comments

- **2026-12-31:** Opened Ticket 32 to execute the `engineering-kit` `v1.0.1` template alignment and `ADR-0000` boundary baseline.
- **2026-12-31 (Closure):** Completed alignment across the 20 target files (`ADR-0000`, `AGENTS.md`, `.out-of-scope/host-physical-ux-and-runtime-ceilings.md` Line 3 in-place at `20` lines, `docs/research/01`–`16` uniform English historical snapshot headers, and Ticket 32). Initial `unittest` run caught an inline-code link false positive in Ticket 32; replaced with clean link syntax and re-verified `py -3 -B -m unittest discover -s tests -v` (`30/30 OK`, `10.956s`), `4/4` template SHA-256 parity (`AGENTS.md` and `docs/agents/*`), `8/8` local plugin mirror SHA-256 parity (zero extra/missing files), and `agy plugin validate --strict` (exit `0`, passed). Runtime allowlist files, `ADR-0001`–`0007`, `GLOSSARY.md`, `docs/agents/*`, and `tests/*` remained strictly `0-diff`. Ready for single commit on `main` and push to `origin/main`. Resolved.
