from __future__ import annotations

from pathlib import Path
from typing import Callable


LocalAction = Callable[[Path], None]


def _no_op(repo_root: Path) -> None:
    """Template placeholder action."""
    (repo_root / "state" / "live" / "progress_dashboard.md").write_text(
        "# Progress Dashboard\n\n"
        "- state: idle\n"
        "- watched targets: 0\n"
        "- active task: none\n"
        "- note: no local action has been implemented for this template yet\n",
        encoding="utf-8",
    )


LOCAL_ACTIONS: dict[str, LocalAction] = {
    "template-no-op": _no_op,
}


def run_local_action(repo_root: Path, task_id: str) -> bool:
    action = LOCAL_ACTIONS.get(task_id)
    if action is None:
        return False
    action(repo_root)
    return True
