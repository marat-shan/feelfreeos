"""
Inbox archiver for Personal OS.

See: 04_Agents/AG002 Inbox Archiver.md

Daily job that keeps 00_Inbox close to inbox-zero:
  - moves closed records (status in done/archived/cancelled/answered)
    into 00_Inbox/_archive/YYYY-MM/ based on their `created` month;
  - also archives stale open digests older than STALE_DIGEST_DAYS.

Wikilinks keep working because Obsidian resolves by filename.

Stdlib only.
"""

from __future__ import annotations

import shutil
from datetime import date, datetime
from pathlib import Path

CLOSED_STATUSES = {"done", "archived", "cancelled", "answered"}
STALE_DIGEST_DAYS = 7


def vault_root() -> Path:
    return Path(__file__).resolve().parents[1]


def parse_frontmatter(content: str) -> dict[str, str]:
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    fm: dict[str, str] = {}
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            break
        if ":" in lines[i]:
            key, _, value = lines[i].partition(":")
            fm[key.strip()] = value.strip()
    return fm


def created_month(fm: dict[str, str]) -> str:
    raw = fm.get("created", "")
    try:
        d = datetime.strptime(raw[:10], "%Y-%m-%d").date()
    except ValueError:
        d = date.today()
    return d.strftime("%Y-%m")


def is_stale_open_digest(fm: dict[str, str]) -> bool:
    if fm.get("status") != "open" or fm.get("kind") != "digest":
        return False
    raw = fm.get("created", "")
    try:
        d = datetime.strptime(raw[:10], "%Y-%m-%d").date()
    except ValueError:
        return False
    return (date.today() - d).days > STALE_DIGEST_DAYS


def should_archive(fm: dict[str, str]) -> bool:
    return fm.get("status") in CLOSED_STATUSES or is_stale_open_digest(fm)


def main() -> int:
    inbox = vault_root() / "00_Inbox"
    if not inbox.exists():
        print("archived=0")
        return 0

    moved = 0
    for md in sorted(inbox.glob("*.md")):
        if md.name.startswith("!"):
            continue
        content = md.read_text(encoding="utf-8")
        fm = parse_frontmatter(content)
        if fm.get("type") != "inbox":
            continue
        if not should_archive(fm):
            continue
        target_dir = inbox / "_archive" / created_month(fm)
        target_dir.mkdir(parents=True, exist_ok=True)
        shutil.move(str(md), str(target_dir / md.name))
        moved += 1

    print(f"archived={moved}")
    return moved


if __name__ == "__main__":
    main()
