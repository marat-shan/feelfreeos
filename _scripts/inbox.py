"""
Inbox helper for Personal OS.

Single channel "agent -> human": agents drop records into 00_Inbox.
See: 06_Notes/N005 Inbox & Notifications.md

CLI:
  python3 _scripts/inbox.py --kind question --title "Approve budget?" \
      --requires-response --priority high --agent "[[AG010 ...]]" --body "Details..."

As a library:
  from inbox import create_inbox_item
  path = create_inbox_item(title="...", kind="digest", body="...")

Responsibilities:
  - allocate next IN{NNN} id from _meta/entity-registry.json
  - write frontmatter (kind, status, requires_response, priority, agent, source, deeplink)
  - build an Obsidian deeplink to open the record

Stdlib only.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

KINDS = {"digest", "question", "alert", "review", "note"}
PRIORITIES = {"high", "medium", "low"}


def vault_root() -> Path:
    return Path(__file__).resolve().parents[1]


def registry_path() -> Path:
    return vault_root() / "_meta" / "entity-registry.json"


def next_inbox_id() -> str:
    reg = json.loads(registry_path().read_text(encoding="utf-8"))
    prefix = reg["prefixes"].get("inbox", "IN")
    n = reg["next"].get("inbox", 1)
    reg["next"]["inbox"] = n + 1
    registry_path().write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return f"{prefix}{n:03d}"


def obsidian_deeplink(rel_path: str) -> str:
    vault_name = vault_root().name
    return (
        "obsidian://open?vault="
        + urllib.parse.quote(vault_name)
        + "&file="
        + urllib.parse.quote(rel_path)
    )


def create_inbox_item(
    title: str,
    kind: str = "note",
    body: str = "",
    requires_response: bool = False,
    priority: str = "medium",
    agent: str = "",
    source: str = "",
) -> Path:
    if kind not in KINDS:
        raise ValueError(f"kind must be one of {sorted(KINDS)}")
    if priority not in PRIORITIES:
        raise ValueError(f"priority must be one of {sorted(PRIORITIES)}")

    inbox = vault_root() / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)

    entity_id = next_inbox_id()
    safe_title = title.strip().replace("/", "-")
    filename = f"{entity_id} {safe_title}.md"
    path = inbox / filename
    rel_path = f"00_Inbox/{filename}"
    deeplink = obsidian_deeplink(rel_path)

    frontmatter = [
        "---",
        "type: inbox",
        f"id: {entity_id}",
        f"kind: {kind}",
        "status: open",
        f"requires_response: {'true' if requires_response else 'false'}",
        f"priority: {priority}",
        f"agent: {agent}",
        f"source: {source}",
        "delivered: false",
        f"deeplink: {deeplink}",
        f"created: {date.today().isoformat()}",
        "---",
    ]
    sections = [
        "",
        f"# {safe_title}",
        "",
        "## Суть",
        body.strip(),
        "",
        "## Контекст",
        "",
        "## Варианты ответа",
        "- ",
        "",
        "## Ответ",
        "",
    ]
    path.write_text("\n".join(frontmatter + sections), encoding="utf-8")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description="Create an inbox record")
    parser.add_argument("--title", required=True)
    parser.add_argument("--kind", default="note", choices=sorted(KINDS))
    parser.add_argument("--body", default="")
    parser.add_argument("--requires-response", action="store_true")
    parser.add_argument("--priority", default="medium", choices=sorted(PRIORITIES))
    parser.add_argument("--agent", default="")
    parser.add_argument("--source", default="")
    parser.add_argument(
        "--no-notify", action="store_true", help="Do not push to Telegram"
    )
    args = parser.parse_args()

    path = create_inbox_item(
        title=args.title,
        kind=args.kind,
        body=args.body,
        requires_response=args.requires_response,
        priority=args.priority,
        agent=args.agent,
        source=args.source,
    )
    print(f"created {path.relative_to(vault_root())}")

    if not args.no_notify:
        try:
            import notify_telegram as nt

            nt.load_env()
            nt.deliver_inbox_file(path)
            print("telegram=ok")
        except Exception as exc:  # best-effort
            sys.stderr.write(f"[inbox] telegram delivery skipped: {exc}\n")
            print("telegram=skipped")


if __name__ == "__main__":
    main()
