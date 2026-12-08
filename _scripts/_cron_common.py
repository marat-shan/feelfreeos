from __future__ import annotations

import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

# Make sibling scripts importable regardless of the current working directory.
sys.path.insert(0, str(Path(__file__).resolve().parent))


@dataclass
class RunResult:
    status: str
    summary: str
    started: datetime
    finished: datetime

    @property
    def duration_sec(self) -> int:
        return max(0, int((self.finished - self.started).total_seconds()))


def vault_root() -> Path:
    return Path(__file__).resolve().parents[1]


def runs_dir() -> Path:
    d = vault_root() / "98_Runs"
    d.mkdir(parents=True, exist_ok=True)
    return d


def iso_now() -> str:
    return datetime.now().isoformat(timespec="seconds")


def write_inbox_item(
    title: str,
    kind: str = "note",
    body: str = "",
    requires_response: bool = False,
    priority: str = "medium",
    agent: str = "",
    source: str = "",
    notify_telegram: bool = True,
) -> Path:
    """Create an inbox record and (best-effort) push it to Telegram.

    This is the single entry point every agent should use to talk to the
    human: it allocates the IN{NNN} id, writes the frontmatter + deeplink,
    and immediately mirrors the record to the Telegram bot. No per-agent
    Telegram code is needed.

    Telegram delivery is best-effort: a delivery failure (network, missing
    credentials, etc.) is logged to stderr but never breaks the vault write.
    Pass ``notify_telegram=False`` to create a record silently.
    """
    from inbox import create_inbox_item

    path = create_inbox_item(
        title=title,
        kind=kind,
        body=body,
        requires_response=requires_response,
        priority=priority,
        agent=agent,
        source=source,
    )

    if notify_telegram:
        try:
            import notify_telegram as nt

            nt.load_env()
            nt.deliver_inbox_file(path)
        except Exception as exc:  # best-effort: never break the vault write
            sys.stderr.write(f"[inbox] telegram delivery skipped: {exc}\n")

    return path

