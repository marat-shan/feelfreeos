from __future__ import annotations

from datetime import datetime
from pathlib import Path

from _cron_common import RunResult, runs_dir


def main() -> None:
    started = datetime.now()

    # Example job: append a heartbeat line to _meta/cron_logs.
    root = Path(__file__).resolve().parents[1]
    logs = root / "_meta" / "cron_logs"
    logs.mkdir(parents=True, exist_ok=True)
    heartbeat = logs / "cron-example.log"
    heartbeat.write_text(
        heartbeat.read_text(encoding="utf-8") + f"{started.isoformat()}\n"
        if heartbeat.exists()
        else f"{started.isoformat()}\n",
        encoding="utf-8",
    )

    finished = datetime.now()
    result = RunResult(
        status="ok",
        summary="heartbeat=1",
        started=started,
        finished=finished,
    )

    run_path = runs_dir() / (
        f"RUN900_{started.strftime('%Y-%m-%d_%H-%M')}_cron-example_{result.status}.md"
    )
    run_path.write_text(
        "\n".join(
            [
                "---",
                "id: RUN900",
                "type: run",
                'agent: "[[AG900 Example Automation]]"',
                f"status: {result.status}",
                f"started: {result.started.isoformat(timespec='seconds')}",
                f"finished: {result.finished.isoformat(timespec='seconds')}",
                f"duration_sec: {result.duration_sec}",
                f"summary: {result.summary}",
                f"created: {started.strftime('%Y-%m-%d')}",
                "tags: [run, example]",
                "---",
                "",
                "# Run summary",
                "",
                "- This is an example generated run file.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
