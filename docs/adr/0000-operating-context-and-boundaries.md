---
status: accepted
---

# Operating context, boundaries, and explicit non-goals

## 1. Operating Context
- **Users & tenancy**: Single operator per interactive coding-agent session; no shared multi-tenant access.
- **Usage mode & environment**: In-session dual-phase orchestration for single-model coding-agent sessions, separating user-facing planning and review from delegated execution inside the host runtime, with no standalone background or network service.
- **Scale & resource envelope**: Interactive multi-wave engineering conversations; always-on opt-in declarations incur per-turn context cost across sessions and must remain minimal, orchestration overhead must stay lightweight relative to turn latency, and transferred session context must remain bounded as conversations grow.

## 2. Trust, Isolation & Data Boundaries
- **Trusted domain**: The operator and operator-controlled global and workspace rules; host-managed session storage is assumed non-adversarial.
- **Fallible benign dependencies**: The host coding-agent platform—including its model availability, rule loading, session lifecycle, context management, and tool execution environment—along with externally installed skills or plugins and the underlying operating system evolve independently and may fail, lag, or drift without notice.
- **Untrusted surfaces**: Delegated execution outputs and reports; arbitrary workspace contents, tool outputs, and quoted or conversational text that could spoof control boundaries or attempt to override static configuration and host safety rules.
- **Execution & side-effect boundary**: Planning never modifies target workspaces or causes external task side effects; workspace edits and task side effects occur only inside delegated execution under host permissions; no started command or background service may outlive its owning turn or execution; user-requested plan approvals and blocking recovery or policy decisions remain human-gated.
- **Secret, privacy & data hygiene**: No secrets, credentials, or machine-specific paths in published repository or package content; session state and transferred context remain confined to host-managed session storage with no independent external telemetry or direct network transmission.

## 3. State & Concurrency Model
- **Authoritative state & lifecycle**: Authoritative orchestration state is scoped strictly to a single conversation within host-managed session storage for that conversation's lifecycle; the system maintains no global, cross-session, or cross-environment mutable state.
- **Concurrency boundary**: Serialized single-execution ownership per conversation, with at most one active bound execution at a time; concurrent multi-writer access to the same conversation's orchestration state or across separate conversations sharing a workspace is outside scope. Orthogonal host subagents operate independently outside orchestration state.

## 4. Failure & Accuracy Contract
- **Fault model**: In scope are ambiguous session origin, ambiguous or conflicting adoption or model-selection declarations, missing required host capabilities or unavailable models, session compaction or history rewind, unreadable, truncated, or malformed session history, corrupt orchestration state, and aborted, stalled, or stale executions. Out of scope are adversarial multi-tenant filesystem tampering, host-runtime compromise, and compensating for upstream model-provider outages or quota exhaustion beyond clean abort, state recovery, and explicit reporting.
- **Failure direction & accuracy**: Ambiguous session origin, invalid or conflicting static model declarations, missing required host capabilities, corrupt state, or unreadable, truncated, or malformed session history fail closed by safely yielding or halting explicitly rather than silently guessing, falling back, or proceeding with unverified state. Pure read-only Q&A, host-native orchestration or multi-agent coordination modes, and read-only orthogonal subagent replies pass through without spawning delegated execution or mutating orchestration state. Completion claims require independent verification of workspace impact, distinguishing reported verification outputs from direct checks without inventing evidence.

## 5. External Contracts & Compatibility
- **External commitments**: Published installation interfaces, opt-in global, workspace, and manual session activation, static execution-model override declarations, unconditional deference to host-native orchestration and multi-agent coordination modes, orthogonality with other host subagents, and published user documentation entry points carry compatibility commitments; everything outside this boundary carries no compatibility commitment unless explicitly noted.

## 6. Explicit Non-Goals
- Does not replace or interfere with host-native orchestration or multi-agent coordination modes, and does not emulate unavailable first-party host UI or runtime capabilities.
- Not a general workflow engine, persistent background service supervisor, or multi-tenant orchestration server.
- Does not bypass unified review governance for trivial edits.
- Does not activate involuntarily without explicit opt-in or retroactively alter repository configurations on its own.
