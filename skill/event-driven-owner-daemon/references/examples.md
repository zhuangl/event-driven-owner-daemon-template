# Examples

## Example 1: Active watched targets

- event: `jobs-active`
- action: deterministic monitor only
- model: no

## Example 2: Completed remote comparison with fixed artifact shape

- event: `jobs-completed`
- result file exists and summary format is already templated
- action: local absorption script
- model: no

## Example 3: New weak-signal route decision after a novel result

- event: `task-backlog-pending`
- no local action exists yet
- action: one bounded `codex exec resume`
- model: yes

## Example 4: Repeated slow closure task

- event: `task-backlog-pending`
- output is structurally deterministic
- action: promote to local action and remove from model path
- model: no

## Example 5: New repository bootstrap

- new repository has:
  - one durable handoff
  - one latest-summary surface
  - one owner-session file
  - one loop-state file
- action:
  - seed the owner session from the durable handoff
  - start one loop
  - verify idle ticks do not dispatch the model
- model: no
