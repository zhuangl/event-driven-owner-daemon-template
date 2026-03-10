# Onboarding

## Use this when

- adopting the pattern in a new repository
- recovering after the loop died or the machine rebooted
- checking whether a repository is a good fit for one persistent owner loop

## Fit Check

This pattern fits when all are true:

1. The repository has repeated long-running or unattended work.
2. The same operational thread benefits from continuity.
3. Many bounded steps can be scripted deterministically.
4. The user wants the foreground session free for monitoring and route discussion.

If the work is mostly short interactive edits, do not force this pattern.

## Minimum Durable Surfaces

Create these first:

- one route or mission file
  - example: `ROADMAP.md`
- one decision log
  - example: `DECISIONS.md`
- one latest-summary surface
  - example: `results/current/LATEST.md`
- one durable handoff for the owner thread
  - example: `results/current/OWNER_BRIEF.md`

These files are what a new owner thread reads when continuity must be rebuilt.

## Minimum Live State

Keep these machine-written files:

- one owner-session file
  - example: `state/owner_session.json`
- one loop-state file
  - example: `state/live/owner_loop_state.json`
- one compressed owner-context file
  - example: `state/live/owner_context.json`
- one backlog file
  - example: `state/live/task_backlog.json`
- one stage-signal file
  - example: `state/live/stage_signal.json`
- one progress surface
  - example: `state/live/progress_dashboard.md`
- if remote work exists, one watch file plus one monitor snapshot
  - example: `state/active_watch.json`
  - example: `state/live/active_targets.json`

## Owner Session Contract

The owner-session file should at least record:

- continuity mode
- status
- persistent thread id
- last launch mode
- last event key
- handoff hash

This is enough to answer:

- are we resuming or reseeding
- which thread is the current long-lived owner
- did the durable handoff change materially

## Foreground vs Background Split

Foreground session keeps:

- short bounded local compute
- short bounded route reasoning
- reliability checks and user discussion
- cleanup and archival commits

Background owner loop keeps:

- unattended monitoring
- long local searches
- remote compute submission and absorption
- long-running bounded reasoning that should outlive the current foreground turn

Do not enqueue bounded foreground work onto the loop just because the loop exists.

## First Launch Checklist

1. Write the durable handoff and summary files.
2. Define the minimal live-state paths.
3. Implement at least one local-action path before any model dispatch.
4. Seed the owner session from the durable handoff.
5. Start exactly one owner loop.
6. Verify the loop writes live state without dispatching the model at idle.

## Local-Action Checklist

Promote a task class into a local action when all are true:

1. Inputs already live on disk.
2. Output shape is known.
3. Failure handling can be scripted.
4. The task repeats often enough to justify eliminating model traffic.

Typical first promotions:

- stage brief
- closure memo
- fixed summary absorption
- local gate
- watch repair

## Recovery Checklist

If the loop dies:

1. Check whether the persistent thread id still exists in the owner-session file.
2. Check whether the stage is actually active or already complete.
3. Restart one loop process only.
4. Resume the recorded thread if resume still works.
5. If resume fails, reseed from the durable handoff and continue.

The durable handoff preserves project memory even when true thread continuity is lost.

## Reset Rule

A reset is acceptable only when one is true:

- `resume` fails
- the session is explicitly invalidated
- the repository handoff was intentionally rewritten for a new mission

Reset should be treated as "new owner reads the handoff", not as routine control flow.

## Stage Closeout Checklist

After each terminal stage:

1. update durable summary files
2. update route-level decisions if the claim changed
3. archive the stage with a git commit
4. keep live runtime churn out of that commit

Without this step, a later reseed loses too much project memory.

## New-Project Adaptation Points

When reusing this pattern in another repository, change only:

- durable handoff file names and locations
- live-state file names and locations
- watch implementation for that repository's compute backend
- local-action dispatch table
- event kinds if the project needs extra triggers

The core pattern stays the same:

1. deterministic monitor
2. deterministic local action
3. persistent-session resume
