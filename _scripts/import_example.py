from __future__ import annotations

from datetime import date
from pathlib import Path


def main() -> None:
    """
    Example one-off importer.
    Replace this with your real migration logic.
    """
    root = Path(__file__).resolve().parents[1]
    inbox = root / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)

    sample = inbox / "IMPORT_EXAMPLE.md"
    sample.write_text(
        "\n".join(
            [
                "---",
                "type: import",
                "status: done",
                f"created: {date.today().isoformat()}",
                "---",
                "",
                "# Import example",
                "",
                "This file was created by `_scripts/import_example.py`.",
                "Use this script as a template for real imports.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
