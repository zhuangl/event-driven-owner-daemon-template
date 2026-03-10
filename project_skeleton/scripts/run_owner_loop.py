from __future__ import annotations

import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path

from scripts.control.local_owner_actions import run_local_action


def _now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def _read_json(path: Path, default: dict) -> dict:
    if not path.exists():
        return default.copy()
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _write_dashboard(path: Path, state: str, note: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "# Progress Dashboard\n\n"
        f"- updated_at: {_now_iso()}\n"
        f"- state: {state}\n"
        "- watched targets: 0\n"
        "- active task: none\n"
        f"- note: {note}\n",
        encoding="utf-8",
    )


def tick(repo_root: Path, iteration: int, interval_seconds: int) -> None:
    backlog_path = repo_root / "state" / "live" / "task_backlog.json"
    loop_state_path = repo_root / "state" / "live" / "owner_loop_state.json"
    stage_signal_path = repo_root / "state" / "live" / "stage_signal.json"
    dashboard_path = repo_root / "state" / "live" / "progress_dashboard.md"

    backlog = _read_json(backlog_path, {"version": 1, "tasks": []})
    tasks = backlog.get("tasks", [])
    active_task = next(
        (task for task in tasks if task.get("status") in {"pending", "in_progress"}),
        None,
    )

    if active_task and run_local_action(repo_root, active_task["id"]):
        active_task["status"] = "completed"
        _write_json(backlog_path, backlog)
        _write_json(
            stage_signal_path,
            {"kind": "stage-active", "status": "running", "title": active_task["id"]},
        )
        note = f"Executed local action for {active_task['id']}."
        state = "local-action"
    else:
        if not active_task:
            _write_json(
                stage_signal_path,
                {"kind": "stage-complete", "status": "completed", "title": "No active stage"},
            )
        note = "Idle tick. Add local actions and model-dispatch rules for your project."
        state = "idle"

    _write_json(
        loop_state_path,
        {
            "version": 1,
            "worker": "owner_loop",
            "updated_at": _now_iso(),
            "iteration": iteration,
            "interval_seconds": interval_seconds,
            "last_event_kind": "task-backlog-pending" if active_task else "idle-no-active-jobs",
            "last_event_key": f"{state}:{iteration}",
            "last_event_summary": note,
            "watch_job_count": 0,
            "active_task_id": active_task["id"] if active_task else None,
            "last_transaction_status": state,
            "last_transaction_summary": note,
            "owner_thread_id": None,
        },
    )
    _write_dashboard(dashboard_path, state, note)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--interval-seconds", type=int, default=60)
    args = parser.parse_args()

    repo_root = args.repo_root.resolve()
    iteration = 0
    while True:
        iteration += 1
        tick(repo_root, iteration, args.interval_seconds)
        time.sleep(args.interval_seconds)


if __name__ == "__main__":
    main()
