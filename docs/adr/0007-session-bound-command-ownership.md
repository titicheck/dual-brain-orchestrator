# Session-Bound Command Ownership Across the Dual-Session Split

## Context

Production session `L0-3` showed that host background processes belong exclusively to the invoking session: leaving long read-only commands running when `Trunk Session` yields repeatedly woke the high-context `Trunk Session` past the `~300s` KV-cache cliff (`~$11.18` wasted), while an `Execution Subagent` returning `<report>` with a command still running triggers an empty report followed by a second wakeup.

## Decision

Enforce one symmetric invariant: **no session yields control (`Trunk Session` ending a turn, `Execution Subagent` sending `<report>`) while a command it started is still running.** `Trunk Session` keeps Official Part 2.1 (`Direct Answer Gate`), Part 2.4, and Part 7 observational checks intact—subject to finishing synchronously before yielding or immediately terminating any unexpectedly backgrounded command (delegating via `<plan>` on non-Q&A turns, or falling back directly to targeted `read_file` slices, narrower read-only queries, or an honest limit report with zero `<plan>` dispatch on read-only Q&A turns)—paired with the three-tier `[plan review]` verification ladder and Antigravity's `10,000 ms` wait cap isolated in [harnesses.md](../../skills/orchestrator/references/harnesses.md).

Symmetrically, `Execution Subagent` awaits all started commands reactively without polling or timers and terminates any still-running or persistent service before delivering `<report>`.

## Consequences

Eliminates `Trunk Session` background wakeups and child double-reports while keeping `Direct Answer Gate`, `README` adoption snippets, and `ADR-0006` zero-hook boundaries intact; persistent services cannot outlive a dispatch on either side. Exact protocol mechanics and empirical telemetry live in [SKILL.md](../../skills/orchestrator/SKILL.md), [harnesses.md](../../skills/orchestrator/references/harnesses.md), [05-production-telemetry-ttl-and-lifecycle-audit.md](../../.scratch/archive/research/05-production-telemetry-ttl-and-lifecycle-audit.md), [07-v2-live-production-telemetry-and-l0-5-validation.md](../../.scratch/archive/research/07-v2-live-production-telemetry-and-l0-5-validation.md), [10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md](../../.scratch/archive/research/10-v203-cogprism-m1-audit-and-v204-cold-start-verification.md), and [11-v1-to-v205-archived-telemetry-and-negative-results.md](../../.scratch/archive/research/11-v1-to-v205-archived-telemetry-and-negative-results.md).
