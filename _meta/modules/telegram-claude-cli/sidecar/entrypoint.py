#!/usr/bin/env python3
"""Build strict MCP profiles from JSON configuration and start the sidecar."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import uvicorn

CONFIG_DIR = Path(os.getenv("MCP_GENERATED_CONFIG_DIR", "/state/config"))
ROLE = os.getenv("CLI_ROLE", "guest").lower()


def load_json(name: str) -> dict[str, Any]:
    """Load JSON from NAME_JSON or NAME_FILE; an absent value means an empty object."""
    inline = os.getenv(f"{name}_JSON", "").strip()
    file_name = os.getenv(f"{name}_FILE", "").strip()
    if inline and file_name:
        raise RuntimeError(f"set only one of {name}_JSON and {name}_FILE")
    if inline:
        value = json.loads(inline)
    elif file_name:
        value = json.loads(Path(file_name).read_text(encoding="utf-8"))
    else:
        value = {}
    if not isinstance(value, dict):
        raise RuntimeError(f"{name} must contain a JSON object")
    return value


def servers(value: dict[str, Any], name: str) -> dict[str, Any]:
    candidate = value.get("mcpServers", value)
    if not isinstance(candidate, dict):
        raise RuntimeError(f"{name}.mcpServers must be an object")
    return candidate


read_servers = servers(load_json("MCP_READ_CONFIG"), "MCP_READ_CONFIG")
full_servers = dict(read_servers)
if ROLE == "owner":
    full_extra = servers(load_json("MCP_FULL_CONFIG"), "MCP_FULL_CONFIG")
    full_servers.update(full_extra)

CONFIG_DIR.mkdir(parents=True, exist_ok=True)
(CONFIG_DIR / "mcp-read.json").write_text(
    json.dumps({"mcpServers": read_servers}, ensure_ascii=False, indent=2),
    encoding="utf-8",
)
(CONFIG_DIR / "mcp-full.json").write_text(
    json.dumps(
        {"mcpServers": full_servers if ROLE == "owner" else read_servers},
        ensure_ascii=False,
        indent=2,
    ),
    encoding="utf-8",
)

uvicorn.run(
    "server:app",
    host=os.getenv("CLI_LISTEN_HOST", "0.0.0.0"),
    port=int(os.getenv("CLI_LISTEN_PORT", "8110")),
    log_level=os.getenv("CLI_LOG_LEVEL", "info"),
)
