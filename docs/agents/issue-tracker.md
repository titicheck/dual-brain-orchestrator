# Issue tracker: Local Markdown

Issues and specs for this repo live as markdown files in `.scratch/`.

## Conventions

- One feature per directory: `.scratch/<feature-slug>/`
- The spec is `.scratch/<feature-slug>/spec.md`
- Implementation issues are one file per ticket at `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01`, never a single combined tickets file
- Triage state is recorded as a `Status:` line near the top of each issue file (see `triage-labels.md` for the role strings)
- Comments and conversation history append to the bottom of the file under a `## Comments` heading

## When a skill says "publish to the issue tracker"

Create a new file under `.scratch/<feature-slug>/` (creating the directory if needed).

## When a skill says "fetch the relevant ticket"

Read the file at the referenced path. The user will normally pass the path or the issue number directly.

## Wayfinding operations

Used by `/wayfinder`. The **map** is a file with one **child** file per ticket.

- **Map**: `.scratch/<effort>/map.md` (the Notes / Decisions-so-far / Fog body).
- **Child ticket**: `.scratch/<effort>/issues/NN-<slug>.md`, numbered from `01`, with the question in the body. A `Type:` line records the ticket type (`research`/`prototype`/`grilling`/`task`); a `Status:` line records `claimed`/`resolved`.
- **Blocking**: a `Blocked by: NN, NN` line near the top. A ticket is unblocked when every file it lists is `resolved`.
- **Frontier**: scan `.scratch/<effort>/issues/` for files that are open, unblocked, and unclaimed; first by number wins.
- **Claim**: set `Status: claimed` and save before any work.
- **Resolve**: append the answer under an `## Answer` heading, set `Status: resolved`, then append a context pointer (gist + link) to the map's Decisions-so-far in `map.md`.

## Scope & real-time routing

- **Local ticket board, not a chronicle**: `.scratch/<feature-slug>/` is the repo's Git-tracked local issue tracker (do not add `.scratch/` to `.gitignore`). Keep `spec.md` and ticket files lightweight — tasks, blockers, open decisions, status, and short links. Do not turn `spec.md` into a sprawling chronological log or paste raw benchmark tables into tickets.
- **Route durable knowledge in real time**: as soon as a term, hard-to-reverse decision, or high-value empirical finding / negative result emerges, record it directly in `GLOSSARY.md`, `docs/adr/`, or `docs/research/NN-<slug>.md` (see `docs/agents/domain.md`) and link to it from the ticket.
- **Closed tickets**: because durable knowledge is routed in real time and tickets stay lean, mark finished tickets `done` / `resolved` and leave them archived in Git — no separate closure-migration ceremony is required (a completed `.scratch/<feature-slug>/` directory may still be pruned manually later if desired, since durable facts already live in `GLOSSARY.md` / `docs/adr/` / `docs/research/`).
