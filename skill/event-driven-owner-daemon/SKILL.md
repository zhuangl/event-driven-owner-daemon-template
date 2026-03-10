---
name: event-driven-owner-daemon
description: Run a repository as one long-lived local owner loop with deterministic monitoring, deterministic local actions, and sparse `codex exec resume` only when bounded work still needs model reasoning. Use for unattended progress on long-running compute or research workflows where token spend must stay low.
---

# Event-Driven Owner Daemon

Use this skill when a repo should keep moving under one persistent owner loop.

## Default Path

1. deterministic monitor
2. deterministic local action
3. persistent-session `resume`

Model dispatch is the exception, not the default.

## MUST

- Keep exactly one live owner loop per repository.
- Use one persistent owner session when model reasoning is still needed.
- Read the compressed owner context first.
- Let the foreground session handle short bounded local compute and short bounded route reasoning directly.
- Execute any safely scriptable bounded step locally before considering model dispatch.
- Rewrite live watch state in the same transaction whenever compute state changes.
- Keep authoritative project state separate from live watch state and archived coordination state.
- When a stage reaches a terminal outcome, promote it into durable summary artifacts and archive it with a git commit before opening the next stage.

## MUST NOT

- Do not poll by repeatedly spawning fresh Codex sessions.
- Do not enqueue short bounded foreground work onto the owner loop just because the loop exists.
- Do not spend model calls on routine briefs, closures, cheap audits, or other bounded steps that can be scripted safely.
- Do not let empty idle trigger model work.
- Do not let stale tmp logs or archived state drive live decisions.
- Do not keep retrying a route/planning task on the model path once it is structurally deterministic.

## Trigger Rules

- `jobs-active`: deterministic only
- `jobs-failed`: local remediation first; model only if remediation still needs judgment
- `jobs-completed`: local absorption first if scripted; otherwise one bounded `resume`
- `task-backlog-pending`: local deterministic action first; otherwise one bounded `resume`
- `idle-no-active-jobs`: no model dispatch

## Persistent Memory

- Keep a durable foreground handoff such as `results/current/OWNER_BRIEF.md`.
- Keep a compressed per-tick owner context.
- Resume the same owner session for continuity.
- Reseed only when `resume` itself fails or the session is explicitly invalidated.

## What To Read

- Read [references/protocol.md](references/protocol.md) for the state contract.
- Read [references/deployment.md](references/deployment.md) for process shape and tick design.
- Read [references/onboarding.md](references/onboarding.md) when setting this pattern up in a new repository or recovering it after interruption.
- Read [references/local-actions.md](references/local-actions.md) when deciding whether a bounded step belongs on the local-script path.
- Read [references/model-escalation.md](references/model-escalation.md) when deciding whether model dispatch is still justified.
- Read [references/examples.md](references/examples.md) for minimal routing examples.
