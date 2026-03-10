# Protocol

## Objective

Keep a project moving with:

- a cheap deterministic owner loop
- explicit live state
- local deterministic action handlers for bounded scriptable steps
- sparse `resume` dispatch

Local deterministic execution is the default path for any bounded step that can
be encoded safely. Model dispatch is reserved for the remainder.

## Live Coordination Objects

The owner loop should maintain these live files:

1. watch list
   - which jobs or external targets are currently active
2. monitor snapshot
   - latest deterministic observation of those targets
3. daemon state
   - latest event key
   - latest dispatched event key
   - last dispatch result
5. owner session state
   - dedicated persistent Codex thread id
   - session metadata such as last launch mode and handoff/brief hash
6. owner context
   - compressed per-tick context for the persistent owner session
   - current event, active task backlog item, watch summary, and latest durable tail

## Event Rules

- `jobs-active`
  - deterministic only
  - no model dispatch
- `jobs-failed`
  - model dispatch allowed
- `jobs-completed`
  - model dispatch allowed
- `task-backlog-pending`
  - local deterministic action preferred if available
  - otherwise model dispatch allowed
- `idle-no-active-jobs`
  - deterministic only
  - no model dispatch when there is no active task backlog item

## Dedupe Rule

Dispatch or run a local action only when:

- `event.needs_model` is true
- and `event.key != daemon_state.last_dispatched_event_key`

Exception:

- if the last dispatch for the same key failed or never reached a terminal
  receipt, the daemon may retry according to the runtime backoff / cooldown
  policy

Do not dedupe by timestamps alone.

## Closure Rule

When Codex submits new jobs, it must rewrite the watch list.

When a local deterministic reopen action submits new jobs, it must also rewrite
the watch list in the same transaction.

When Codex fully absorbs completed or failed jobs, it must clear or replace the
watch list. Otherwise the owner loop will keep treating those jobs as live.

Each Codex invocation is one bounded transaction. It should be triggered by the
owner loop itself, not by a separate decision gate. After it:

- writes the next durable decision, and optionally
- submits the next watched compute set or clears the watch list,

it must exit. Continuous monitoring stays with the owner loop.

If a bounded step can be made deterministic after a few failed model attempts,
the repository should demote that step into a local action instead of keeping
it on the model path.

If a bounded step is already deterministic enough to be scripted safely, the
repository should implement that script immediately instead of allowing routine
model traffic for the same class of work.

## Foreground Handoff Rule

If unattended long-lived work must preserve one continuous working thread, the
repository should maintain an explicit foreground handoff artifact, for example
`results/current/OWNER_BRIEF.md`.

The owner loop should:

- read that brief on every invocation
- refresh a compressed owner-context artifact on every tick
- seed a dedicated owner session from it when no session exists
- resume the same session on later runs
- reseed only when `resume` fails or the session is explicitly invalidated
- make resumed transactions read the compressed owner-context first and reopen
  larger files only when exact wording is needed

## Stage-Closeout Rule

If a stage reaches a terminal outcome, the repository should close it as a
durable state transition, not only as a live-loop fact.

Before opening the next stage:

- update the durable handoff and summary artifacts
- promote any accepted route-level claim changes into top-level project files
- archive the stage with a git commit containing durable code and artifacts
- keep incidental runtime churn out of that archival commit when it is only
  live monitoring noise

## Empty-Backlog Rule

If both of these are true:

- no watched targets are active
- no task backlog item is `pending` or `in_progress`

then the loop must remain in cheap deterministic idle mode and must not wake
Codex. Empty idle is not a work event.

If the stage goal itself is explicitly marked complete and both backlog and
watch are empty, the loop should advertise `stage-complete` immediately in the
same tick rather than waiting for a later refresh.

## Watch-Recovery Rule

If all of these are true:

- the watch list is empty
- a recent backlog item says remote compute was opened
- no later absorption task or live watch entry exists

then the loop must treat that as a recovery condition. It should reconstruct a
pending repair task and rerun the deterministic reopen/watch restoration path
instead of silently accepting idle.
