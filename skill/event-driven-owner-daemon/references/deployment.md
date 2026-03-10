# Deployment

## Preferred Shape

Use one foreground or background local owner-loop process.

Avoid:

- periodic `launchd` tasks that spawn a fresh full Codex session every minute
- parallel daemons for the same repository
- hidden polling wrappers that burn tokens while nothing changed

Acceptable:

- one `launchd KeepAlive` that only restarts the same owner loop after crash or
  reboot

## Tick Design

Each tick should:

1. refresh deterministic monitor state
2. derive one live event
3. refresh the compressed owner-context artifact
4. if the active bounded step is covered by a local deterministic action, run
   that action and update live state immediately
5. otherwise decide whether the event needs model reasoning
6. if the event still needs project judgment, run one bounded
   `codex exec resume` transaction against the persistent owner session
7. sleep for the fixed interval

Optimization order is strict:

1. deterministic monitor
2. deterministic local action
3. persistent-session `resume`

Foreground and background have different jobs:

- foreground session:
  - short bounded local compute
  - short bounded route reasoning
  - monitoring and next-stage discussion with the user
- background owner loop:
  - unattended monitoring
  - long-running local or remote execution
  - long-running reasoning that must outlive the current foreground turn

Do not let a repository settle into a steady state where routine briefs,
closures, cheap audits, or route text still consume model calls.

## Failure Handling

- retry transient SSH failures inside the deterministic layer first
- if model dispatch fails, record the failure in loop state and continue the
  next tick
- if a deterministic reopen action claims compute was opened but no live watch
  entry exists afterward, treat that as an unfinished recovery path and rerun a
  repair action rather than dropping to idle
- if a foreground reliability watch was interrupted, mark its state as stale or
  interrupted instead of leaving a fake running status behind
- do not mark a failed dispatch as a completed project action
- do not introduce a second reasoning gate if the owner loop already owns
  project execution

## Scope Control

When dispatching Codex through the owner loop:

- pass only the repository and the current event summary
- tell Codex to read the compressed owner-context artifact first
- reopen authoritative files only if the compressed context is insufficient
- if unattended work depends on continuity, resume a dedicated owner
  session instead of creating a fresh session every cycle
- if there is no active task backlog item and no watched target to
  absorb, stay in deterministic idle and do not dispatch Codex
- bound the task to one operational step
- require Codex to update the watch list when compute state changes
- require Codex to exit immediately after updating authoritative state and
  watch state for that one step

If continuity is required, also keep a small session-state file with:

- current thread id
- handoff/brief hash
- last launch mode
- continuity reset count
