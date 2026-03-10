# Local Actions

## Rule

If a bounded step can be executed safely as a deterministic script, move it to
the local-action path immediately.

This is the default path for:

- routine route text
- stage briefs
- closure decisions
- cheap local audits
- local gates
- deterministic reopen / watch repair
- result absorption that follows a fixed template

## MUST

- Prefer local actions over model dispatch for any repeatable bounded step.
- Update live backlog, watch state, and loop state in the same transaction.
- Emit a concrete artifact when the step changes durable project state, not just state changes.
- Refresh stage signal immediately after a local action changes active work.

## MUST NOT

- Do not leave a task on the model path just because it was originally created
  as `route_planning`.
- Do not keep spending tokens on a task class once its output format is stable.
- Do not delay live-state refresh until the next tick after a local action.

## Fast Test

Treat a bounded step as local-action eligible when all are true:

1. The inputs are already in repository state or deterministic artifacts.
2. The output structure is known in advance.
3. The step does not require open-ended synthesis across multiple
   competing hypotheses.
4. Failure handling can be expressed deterministically.

If all four are true, script it.

## Typical Promotions

- `route_planning -> local_action`
  - claim freeze
  - continuation brief
  - closure memo
- `result_absorption -> local_action`
  - fixed summary from one metrics file
- `remote_compute repair -> local_action`
  - restore missing watch entry
  - resubmit same bounded job after a deterministic sync fix
