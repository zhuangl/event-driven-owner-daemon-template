# Event-Driven Owner Daemon Template

This repository is a shareable starter package for the
`event-driven-owner-daemon` pattern.

It contains two parts:

- `skill/event-driven-owner-daemon/`
  - a copy of the Codex skill that defines the operating rules
- `project_skeleton/`
  - a minimal repository skeleton that demonstrates the file surfaces and loop
    layout needed by the pattern without project-specific logic

## 30-Second Start

1. Copy `skill/event-driven-owner-daemon/` into `~/.codex/skills/`.
2. Copy `project_skeleton/` into a new repository.
3. Replace `ROADMAP.md`, `DECISIONS.md`, and `results/current/OWNER_BRIEF.md`
   with your own project's mission and handoff.
4. Add one deterministic local action.
5. Run:

```bash
python3 scripts/run_owner_loop.py --repo-root .
```

If the loop stays idle without trying to wake the model, the base setup is
working.

## What this pattern is for

Use this pattern when a project has:

- one long-running operational thread
- repeated unattended monitoring or compute
- many bounded steps that can be scripted locally
- a need to keep the foreground Codex session free for discussion, monitoring,
  and short tasks

The core idea is:

1. deterministic monitor
2. deterministic local action
3. persistent-session resume

Model dispatch is the exception, not the default.

## What problem it solves

Without this pattern, a project often wastes tokens by repeatedly starting
fresh sessions, rereading large context files, and sending routine bounded work
back through the model.

This pattern keeps:

- one background owner loop
- one persistent owner thread when continuity matters
- one durable handoff surface so reset or handoff does not destroy project memory

## How memory works

There are two layers of continuity:

- owner thread continuity
  - best case
  - the same persistent Codex thread is resumed, so the model does not need to
    rebuild everything from scratch
- durable repository memory
  - fallback
  - if the owner thread resets, a new thread can rebuild working memory by
    reading `ROADMAP.md`, `DECISIONS.md`, `results/current/LATEST.md`,
    `results/current/OWNER_BRIEF.md`, and the live state files

## How to share this with a friend

The easiest path is:

1. copy this whole directory into a new Git repository
2. tell your friend to copy `skill/event-driven-owner-daemon/` into
   `~/.codex/skills/`
3. tell your friend to adapt `project_skeleton/` to their own repository

Recommended repository name:

- `event-driven-owner-daemon-template`

## Quick Start

### Install the skill

Copy:

- `skill/event-driven-owner-daemon/`

into:

- `~/.codex/skills/`

### Bootstrap a new project

Start from `project_skeleton/` and adapt:

- mission files
- live state paths
- task-backlog semantics
- local-action registry
- target watch integration

### Start the loop

Inside the adapted project:

```bash
python3 scripts/run_owner_loop.py --repo-root .
```

The included skeleton loop is intentionally minimal. It demonstrates the state
contract and cheap idle behavior, but it does not ship a project-specific model
dispatcher or external-watch backend.

## Files to read first

- `skill/event-driven-owner-daemon/SKILL.md`
- `skill/event-driven-owner-daemon/references/onboarding.md`
- `project_skeleton/scripts/run_owner_loop.py`
- `project_skeleton/scripts/control/local_owner_actions.py`

## What you still need to customize

- the durable handoff wording
- the backlog task schema
- any remote watch logic
- any project-specific local actions
- the exact rule for when model dispatch is allowed

## Why this template is intentionally small

The reusable part of this pattern is not any one project's domain logic. It is the
operating contract:

- one loop
- one persistent owner session when needed
- durable handoff files
- explicit live state
- local-action-first execution

That is what this template exports.

## License

This repository is released under the MIT License. See [LICENSE](LICENSE).
