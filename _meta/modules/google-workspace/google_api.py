#!/usr/bin/env python3
"""Google Sheets / Drive / Docs via a service account key (macOS and Windows)."""

import json
import os
import re
import sys
from pathlib import Path

from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/documents",
]
DEFAULT_KEY = Path.home() / ".config" / "feelfreeos" / "google-service-account.json"


def key_path() -> Path:
    return Path(os.environ.get("GOOGLE_SERVICE_ACCOUNT_FILE") or DEFAULT_KEY)


def creds():
    path = key_path()
    if not path.exists():
        sys.exit(f"Key not found: {path}. See _meta/modules/google-workspace/README.md")
    return service_account.Credentials.from_service_account_file(str(path), scopes=SCOPES)


def file_id(ref: str) -> str:
    """Accept a full Google URL or a bare id."""
    m = re.search(r"/d/([a-zA-Z0-9_-]+)", ref) or re.search(r"/folders/([a-zA-Z0-9_-]+)", ref)
    if m:
        return m.group(1)
    m = re.search(r"[?&]id=([a-zA-Z0-9_-]+)", ref)
    return m.group(1) if m else ref


def out(data) -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(data, ensure_ascii=False, indent=2))


def sheets():
    return build("sheets", "v4", credentials=creds(), cache_discovery=False).spreadsheets()


def cmd_whoami(_args):
    data = json.loads(key_path().read_text(encoding="utf-8"))
    out({"client_email": data.get("client_email"), "project_id": data.get("project_id"), "key_file": str(key_path())})


def cmd_sheet_info(args):
    meta = sheets().get(spreadsheetId=file_id(args[0]), fields="properties.title,sheets.properties").execute()
    out({
        "title": meta["properties"]["title"],
        "sheets": [
            {"title": s["properties"]["title"], "rows": s["properties"]["gridProperties"].get("rowCount"),
             "cols": s["properties"]["gridProperties"].get("columnCount")}
            for s in meta.get("sheets", [])
        ],
    })


def cmd_sheet_read(args):
    sid = file_id(args[0])
    rng = args[1] if len(args) > 1 else None
    if not rng:
        first = sheets().get(spreadsheetId=sid, fields="sheets.properties.title").execute()
        rng = f"'{first['sheets'][0]['properties']['title']}'"
    res = sheets().values().get(spreadsheetId=sid, range=rng).execute()
    out({"range": res.get("range"), "values": res.get("values", [])})


def cmd_sheet_write(args):
    res = sheets().values().update(
        spreadsheetId=file_id(args[0]), range=args[1], valueInputOption="USER_ENTERED",
        body={"values": json.loads(args[2])},
    ).execute()
    out({"updatedRange": res.get("updatedRange"), "updatedCells": res.get("updatedCells")})


def cmd_sheet_append(args):
    res = sheets().values().append(
        spreadsheetId=file_id(args[0]), range=args[1], valueInputOption="USER_ENTERED",
        insertDataOption="INSERT_ROWS", body={"values": json.loads(args[2])},
    ).execute()
    out({"updatedRange": res.get("updates", {}).get("updatedRange")})


def cmd_drive_ls(args):
    drive = build("drive", "v3", credentials=creds(), cache_discovery=False)
    q = f"'{file_id(args[0])}' in parents and trashed = false" if args else "trashed = false"
    res = drive.files().list(
        q=q, pageSize=200, fields="files(id,name,mimeType,modifiedTime,webViewLink)",
        supportsAllDrives=True, includeItemsFromAllDrives=True,
    ).execute()
    out(res.get("files", []))


def cmd_doc_read(args):
    docs = build("docs", "v1", credentials=creds(), cache_discovery=False)
    doc = docs.documents().get(documentId=file_id(args[0])).execute()
    text = []
    for block in doc.get("body", {}).get("content", []):
        for el in block.get("paragraph", {}).get("elements", []):
            text.append(el.get("textRun", {}).get("content", ""))
    out({"title": doc.get("title"), "text": "".join(text)})


COMMANDS = {
    "whoami": (cmd_whoami, 0),
    "sheet-info": (cmd_sheet_info, 1),
    "sheet-read": (cmd_sheet_read, 1),
    "sheet-write": (cmd_sheet_write, 3),
    "sheet-append": (cmd_sheet_append, 3),
    "drive-ls": (cmd_drive_ls, 0),
    "doc-read": (cmd_doc_read, 1),
}


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        sys.exit("Usage: google_api.py " + " | ".join(COMMANDS))
    fn, min_args = COMMANDS[sys.argv[1]]
    args = sys.argv[2:]
    if len(args) < min_args:
        sys.exit(f"{sys.argv[1]}: expected at least {min_args} argument(s)")
    fn(args)


if __name__ == "__main__":
    main()
