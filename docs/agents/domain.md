# Domain Docs

How the engineering skills should consume this repo's domain documentation when exploring the codebase.

## Before exploring, read these

- **`GLOSSARY.md`** at the repo root, or
- **`GLOSSARY-MAP.md`** at the repo root if it exists: it points at one `GLOSSARY.md` per context. Read each one relevant to the topic.
- **`docs/adr/`**: read ADRs that touch the area you're about to work in. In multi-context repos, also check `src/<context>/docs/adr/` for context-scoped decisions.

If any of these files don't exist, **proceed silently**. Don't flag their absence; don't suggest creating them upfront. The `/domain-modeling` skill (reached via `/grill-with-docs` and `/improve-codebase-architecture`) creates them lazily when terms or decisions actually get resolved.

## File structure

Single-context repo (most repos):

```
/
├── GLOSSARY.md
├── docs/adr/
│   ├── 0001-event-sourced-orders.md
│   └── 0002-postgres-for-write-model.md
└── src/
```

Multi-context repo (presence of `GLOSSARY-MAP.md` at the root):

```
/
├── GLOSSARY-MAP.md
├── docs/adr/                          ← system-wide decisions
└── src/
    ├── ordering/
    │   ├── GLOSSARY.md
    │   └── docs/adr/                  ← context-specific decisions
    └── billing/
        ├── GLOSSARY.md
        └── docs/adr/
```

## Use the glossary's vocabulary

When your output names a domain concept (in an issue title, a refactor proposal, a hypothesis, a test name), use the term as defined in `GLOSSARY.md`. Don't drift to synonyms the glossary explicitly avoids.

If the concept you need isn't in the glossary yet, that's a signal: either you're inventing language the project doesn't use (reconsider) or there's a real gap (note it for `/domain-modeling`).

## Flag ADR conflicts

If your output contradicts an existing ADR, surface it explicitly rather than silently overriding:

> _Contradicts ADR-0007 (event-sourced orders), but worth reopening because…_

## Research & empirical records (`docs/research/`, lazy on-demand)

- **Not upfront reading**: `docs/research/` is intentionally **excluded** from `## Before exploring, read these` (`0 B` routine context tax). Read specific files only on demand when calibrating thresholds, comparing approaches, or checking prior negative results.
- **What goes here (recorded in real time, tracked in Git)**: primary-source research notes, live empirical runs, threshold calibrations, and falsified / rejected experiments (`docs/research/NN-<slug>.md`, created lazily only when needed).
- **What does not go here**: automated test assertions and pass counts belong in `tests/`, not duplicated in prose.

## Single-source boundaries (anti-bloat)

Record each fact once in its owning location — never copy the same tables, metrics, or histories across multiple files:

- **`GLOSSARY.md`**: pure domain vocabulary (`1–2` sentences on *what it is* + `_Avoid_`). No code parameters, formulas, implementation details, or version numbers.
- **`docs/adr/`**: create sparingly only when Matt's criteria apply (`1–3` paragraphs on the decision and trade-off). Link to `docs/research/NN-<slug>.md` for raw benchmark tables instead of pasting them; for partial replacement of an existing ADR, add a header note (`Partially superseded by ADR-NNNN (§X)`) rather than chaining updates at the bottom.
- **`docs/research/NN-<slug>.md`**: long-term empirical evidence, calibrations, and negative results (recorded in real time; lazy on-demand).
- **`.scratch/<feature>/`**: lightweight local tickets and pointers (see `docs/agents/issue-tracker.md`).
- **`README.md`**: current-version overview and usage only. Do not accumulate multi-version historical changelogs or hand-copied test pass counts.
