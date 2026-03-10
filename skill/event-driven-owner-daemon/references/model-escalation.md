# Model Escalation

## Use the model only when at least one is true

- The next bounded step still requires project judgment.
- There are multiple plausible continuations and repository state does not yet
  determine one safely.
- A watched job failed and deterministic remediation did not restore a safe path.
- A new result changed the route in a way that is not already captured by a
  template or local action.
- The work is long-running or unattended enough that keeping it in the
  foreground would block the human-facing session unreasonably.

## Do not use the model when all are true

- No watched targets are active.
- No backlog task is active.
- The current stage is already complete.

That state is cheap idle, not a model event.

## Bound every model transaction

- One event.
- One bounded step.
- One updated artifact or compute submission.
- Then exit.

## Foreground-first rule

If a bounded local compute step or short route-reasoning step can be completed
promptly in the foreground session, do it there instead of enqueueing it onto
the background owner loop.

## Demotion rule

If the same task class times out, stalls, or produces near-template output
more than once, demote it into a local action unless there is a clear reason
not to.
