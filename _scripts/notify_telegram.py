"""
Telegram delivery channel for Personal OS.

See: 04_Agents/AG001 Inbox Telegram Delivery.md

Two modes:
  1. Send an arbitrary message:
       python3 _scripts/notify_telegram.py --text "Hello"
       echo "Hello" | python3 _scripts/notify_telegram.py
  2. Flush 00_Inbox: send every inbox note that is not yet delivered,
     then stamp it with `delivered: true` in frontmatter:
       python3 _scripts/notify_telegram.py --inbox

Most records are delivered at creation time by
`_cron_common.write_inbox_item(...)`; the flush mode here is a fallback
for records created without auto-delivery (e.g. manual QuickAdd) or when
Telegram was unreachable.

Config (never committed):
  TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
  Loaded from environment, or from an env file pointed to by
  PERSONAL_OS_ENV (default: ~/.config/personal-os.env).

Stdlib only — no external dependencies.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

KIND_EMOJI = {
    "digest": "📋",
    "question": "❓",
    "alert": "🚨",
    "review": "🔍",
    "note": "📝",
}


class ConfigError(RuntimeError):
    """Raised when Telegram credentials are missing."""


def vault_root() -> Path:
    return Path(__file__).resolve().parents[1]


def load_env() -> None:
    """Load KEY=VALUE pairs from the env file into os.environ (without overriding)."""
    env_path = os.environ.get(
        "PERSONAL_OS_ENV", str(Path.home() / ".config" / "personal-os.env")
    )
    p = Path(env_path).expanduser()
    if not p.exists():
        return
    for raw in p.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key, value = key.strip(), value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


def get_config() -> tuple[str, str]:
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat_id:
        raise ConfigError(
            "TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID not set. "
            "Configure ~/.config/personal-os.env (see _scripts/personal-os.env.example)."
        )
    return token, chat_id


def _post(token: str, payload: dict) -> dict:
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = urllib.parse.urlencode(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def send_telegram(text: str, parse_mode: str | None = "Markdown") -> None:
    """Send a message; on a Markdown HTTP 400 retry once as plain text."""
    token, chat_id = get_config()
    payload = {"chat_id": chat_id, "text": text, "disable_web_page_preview": "true"}
    if parse_mode:
        payload["parse_mode"] = parse_mode
    try:
        result = _post(token, payload)
    except urllib.error.HTTPError as exc:
        if exc.code == 400 and parse_mode:
            payload.pop("parse_mode", None)
            result = _post(token, payload)
        else:
            raise
    if not result.get("ok") and parse_mode:
        payload.pop("parse_mode", None)
        result = _post(token, payload)
    if not result.get("ok"):
        raise RuntimeError(f"Telegram API error: {result}")


def send_message(text: str) -> None:
    """Plain-text send (no Markdown)."""
    send_telegram(text, parse_mode=None)


def split_frontmatter(content: str) -> tuple[list[str], str]:
    """Return (frontmatter_lines, body). frontmatter_lines excludes the --- fences."""
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        return [], content
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i], "\n".join(lines[i + 1 :])
    return [], content


def fm_value(fm_lines: list[str], key: str) -> str:
    for ln in fm_lines:
        if ln.strip().lower().startswith(f"{key}:"):
            return ln.split(":", 1)[1].strip().strip('"').strip("'")
    return ""


def fm_dict(fm_lines: list[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    for ln in fm_lines:
        if ":" in ln and not ln.startswith(" "):
            key, _, value = ln.partition(":")
            out[key.strip().lower()] = value.strip().strip('"').strip("'")
    return out


def is_truthy(value: str) -> bool:
    return str(value).strip().lower() in {"true", "yes", "1"}


def is_delivered(fm_lines: list[str]) -> bool:
    return is_truthy(fm_value(fm_lines, "delivered"))


def stamp_delivered(path: Path, content: str) -> None:
    fm_lines, body = split_frontmatter(content)
    if not fm_lines and not content.startswith("---"):
        new = "---\ndelivered: true\n---\n\n" + content
    else:
        replaced = False
        out = []
        for ln in fm_lines:
            if ln.strip().lower().startswith("delivered:"):
                out.append("delivered: true")
                replaced = True
            else:
                out.append(ln)
        if not replaced:
            out.append("delivered: true")
        new = "---\n" + "\n".join(out) + "\n---\n" + body
    path.write_text(new, encoding="utf-8")


def first_heading(body: str, fallback: str) -> str:
    for ln in body.splitlines():
        if ln.strip().startswith("#"):
            return ln.lstrip("#").strip() or fallback
    return fallback


def extract_section(body: str, heading: str) -> str:
    """Return the text under a `## heading` block (until the next heading)."""
    capturing = False
    out: list[str] = []
    for ln in body.splitlines():
        if ln.strip().startswith("#"):
            if capturing:
                break
            capturing = ln.lstrip("#").strip().lower() == heading.lower()
            continue
        if capturing:
            out.append(ln)
    return "\n".join(out).strip()


def format_inbox_telegram(fm: dict[str, str], body: str, fallback_title: str) -> str:
    """Plain-text Telegram message for an inbox record."""
    kind = fm.get("kind") or "note"
    emoji = KIND_EMOJI.get(kind, "📥")
    needs = is_truthy(fm.get("requires_response", ""))
    header = f"{emoji} Inbox · {kind}" + (" · требует ответа" if needs else "")

    ident = fm.get("id", "").strip()
    title = first_heading(body, fallback_title)
    title_line = f"{ident} {title}".strip()

    parts = [header, title_line]

    essence = extract_section(body, "Суть")
    if essence:
        parts.append(essence)

    options = extract_section(body, "Варианты ответа")
    options = "\n".join(
        ln for ln in options.splitlines() if ln.strip() not in {"-", "- ", "—", "- —", ""}
    ).strip()
    if options:
        parts.append("Варианты:\n" + options)

    meta = []
    agent = fm.get("agent", "").strip()
    priority = fm.get("priority", "").strip()
    if agent:
        meta.append(f"агент: {agent}")
    if priority:
        meta.append(f"приоритет: {priority}")
    if meta:
        parts.append(" · ".join(meta))

    deeplink = fm.get("deeplink", "").strip()
    if deeplink:
        parts.append(f"Открыть: {deeplink}")

    return "\n".join(parts)


def deliver_inbox_file(path: Path) -> None:
    """Format and send a single inbox file, then stamp delivered: true."""
    content = path.read_text(encoding="utf-8")
    fm_lines, body = split_frontmatter(content)
    fm = fm_dict(fm_lines)
    message = format_inbox_telegram(fm, body, path.stem)
    send_telegram(message, parse_mode=None)
    stamp_delivered(path, content)


def flush_inbox() -> int:
    inbox = vault_root() / "00_Inbox"
    if not inbox.exists():
        return 0
    sent = 0
    for md in sorted(inbox.glob("*.md")):
        if md.name.startswith("!"):
            continue
        fm_lines, _ = split_frontmatter(md.read_text(encoding="utf-8"))
        if fm_value(fm_lines, "type") != "inbox":
            continue
        status = fm_value(fm_lines, "status")
        if status and status != "open":
            continue
        if is_delivered(fm_lines):
            continue
        deliver_inbox_file(md)
        sent += 1
    return sent


def main() -> None:
    parser = argparse.ArgumentParser(description="Telegram delivery channel")
    parser.add_argument("--text", help="Send this text and exit")
    parser.add_argument(
        "--inbox", action="store_true", help="Flush undelivered notes from 00_Inbox"
    )
    args = parser.parse_args()

    load_env()

    try:
        if args.inbox:
            count = flush_inbox()
            print(f"inbox delivered={count}")
            return

        text = args.text if args.text else sys.stdin.read().strip()
        if not text:
            sys.stderr.write("Nothing to send (use --text, stdin, or --inbox).\n")
            sys.exit(1)
        send_message(text)
        print("sent=1")
    except ConfigError as exc:
        sys.stderr.write(f"ERROR: {exc}\n")
        sys.exit(2)


if __name__ == "__main__":
    main()
