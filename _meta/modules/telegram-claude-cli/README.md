# Telegram → n8n → Claude Code CLI

Optional client module that turns a Telegram bot into a role-separated interface to an
Obsidian vault. Telegram is the transport, n8n validates and routes events, and two
Claude Code sidecars provide owner read/write and guest read-only execution.

## Architecture

```text
Telegram Trigger
  → allowlists + tenant/session normalization
  → text | voice→Whisper | single file/photo→temporary storage
    | media group→four-second album collection
  → owner sidecar (vault rw) or guest sidecar (vault ro)
  → asynchronous job polling
  → Markdown→Telegram HTML + optional result documents
```

The memory key is `tenant:mode:chat_id:message_thread_id`. Direct chats use thread `0`;
Forum topics retain separate memory even when their display names change. Owner and guest
Claude sessions are separate, while short conversational history and reset markers are
shared.

## Prerequisites

- Docker Engine with Compose v2.
- n8n with Telegram Trigger, Telegram, OpenAI, Code, HTTP Request, Wait, and file nodes.
- A Telegram bot token from BotFather.
- An OpenAI API key for Whisper.
- An Anthropic API key and a host vault owned by uid/gid `1000:1000` (or adjust compose).
- A private bot chat or private Forum supergroup. Privacy mode settings must match the
  messages the bot is expected to receive.

## Install

1. Copy `.env.example` to a secret file outside the vault and replace every placeholder.
2. Create `mcp-read.json` and `mcp-full.json` outside the vault:

   ```json
   {"mcpServers": {}}
   ```

   `mcp-read.json` must contain only read-only servers or filtered read-only proxies.
   `mcp-full.json` contains only owner-only additions. The guest container cannot see it.
3. Create an empty host directory for manually reviewed skills.
4. Create `${TELEGRAM_FILES_PATH}` with mode `0700` and mount the same host directory
   into the n8n container as `/files/telegram-cli`. n8n and both sidecars must see
   identical attachment paths.
5. Start the sidecars:

   ```bash
   docker compose --env-file /secure/path/telegram-cli.env \
     -f docker-compose.example.yml up -d --build
   ```

6. Import `n8n/feelfreeos-cli-telegram.workflow.json` in n8n.
7. Reconnect `RECONNECT: Telegram Bot` everywhere it appears and reconnect
   `RECONNECT: OpenAI Whisper`.
8. Make the `.env.example` routing variables available to the n8n process. The workflow
   intentionally contains no bot token, user ID, chat ID, credential ID, webhook ID, or
   production URL.
9. Execute the workflow manually once, then activate it.

## Telegram credentials and Forum migration

Create a Telegram API credential in n8n with the BotFather token. Create a normal OpenAI
credential for audio transcription. Imported placeholder names are hints only; n8n may
show each affected node as disconnected until credentials are selected.

When a group is migrated to a supergroup, Telegram changes its numeric ID to the
`-100…` form. Update `TELEGRAM_GROUP_CHAT_ALLOWLIST` with the `migrate_to_chat_id` from
the service message or an observed update, then restart n8n. Topic identity uses
`message_thread_id`; do not use the topic name as a key.

Telegram permits one webhook per bot token. Activating another Telegram Trigger with the
same bot replaces the existing webhook. Use one ingress workflow per bot, or route all
updates from a single trigger.

## Health and smoke tests

Run health checks from another container on the same Docker network; no host ports are
published:

```bash
python3 -c 'import urllib.request; print(urllib.request.urlopen("http://claude_cli_owner:8110/health").read().decode())'
python3 -c 'import urllib.request; print(urllib.request.urlopen("http://claude_cli_guest:8110/health").read().decode())'
```

Expected: owner reports `workspace_writable: true`; guest reports `false`.

Suggested Telegram smoke sequence:

- owner: `/help`, `/status`, then a read-only question; `/status` must report `none`
  before the first Claude request and must not create a session mapping;
- guest: read a known note, then ask to edit it and verify no diff is produced;
- owner: `не создавай заметку, только предложи текст` and verify read-only routing;
- owner: an explicit Unicode command such as `создай заметку` and verify registry/frontmatter;
- quote somebody else's write request and answer `да`; verify it stays read-only;
- repeat with `[Quoted message]`, `[Ответ на сообщение]`, and forwarded-message blocks;
- send a voice note, one document, a photo album, and request a generated file;
- run `/new` as guest and owner; only owner may reset shared history.

## MCP profiles

The entrypoint accepts standard Claude Code JSON through either a file or an inline env:

- `MCP_READ_CONFIG_FILE` / `MCP_READ_CONFIG_JSON`
- `MCP_FULL_CONFIG_FILE` / `MCP_FULL_CONFIG_JSON`

Do not configure broad write-capable servers in the read profile. If a remote MCP server
mixes read and write tools, put a filtering proxy in front of it; hiding tool names only
in the prompt is not an access boundary. Asana and n8n examples in `.env.example` are
disabled, endpoint-free examples.

## Verified skills delivery

Skills are not downloaded by the agent. Review them on a trusted workstation and copy
only approved directories into `${VERIFIED_SKILLS_PATH}`:

```bash
rsync -a --delete /trusted/reviewed-skills/ user@host:/secure/verified-skills/
```

The directory is mounted read-only into both workers. Recreate the containers after
delivery. Never sync an unreviewed marketplace/cache directory wholesale.

## Upgrade and recovery

1. Stop or deactivate the n8n workflow to prevent new jobs.
2. Back up the three named volumes (shared history and owner/guest state) and, when
   needed, the temporary `${TELEGRAM_FILES_PATH}` directory.
3. Pin `CLAUDE_CODE_VERSION` before a controlled upgrade; rebuild both workers.
4. Run health and smoke checks, then reactivate the workflow.

If Claude reports a missing prior conversation, the sidecar automatically drops only that
stale Claude session and retries once with shared history. If vault validation fails,
changed text files are restored from the pre-job snapshot. Binary attachments are outside
the snapshot and should remain temporary inputs, not authoritative vault state.

`/new` and the reset endpoint cancel/reap a running child before clearing the Claude
mapping and shared history. A timed-out or cancelled Claude process is terminated,
escalated to kill after a short grace period, and reaped so it cannot continue as an
orphan.

If an imported workflow appears active but never receives updates, deactivate/reactivate
the Telegram Trigger. Some n8n versions preserve a sticky-note or canvas selection state
that makes activation look successful while the trigger webhook was not registered;
opening the trigger node, saving, and activating again usually forces registration.

## Security boundaries

- Owner and guest have separate state and filesystem mounts.
- Guest receives only the read MCP profile and a read-only vault.
- Full MCP is selected only for an owner message with a current, non-negated write verb.
- Quoted/forwarded requests and conversation history cannot grant write permission;
  explicit quote markers fail closed for everything after the marker.
- `Bash` is always passed through `--disallowedTools`; network research tools remain
  available.
- Service endpoints are internal and bearer-authenticated; no ports, Docker socket,
  host network, or SSH material are mounted.
- Temporary files are path-confined and cleaned after 24 hours.
- Skills are manually delivered and mounted read-only.

These controls reduce risk; they are not a formal sandbox guarantee. Read
`THREAT_MODEL.md` before exposing the bot to additional users.

## Tenant rule

Deploy one tenant, one owner, one vault, one bot ingress, and one pair of sidecars per
stack. Do not multiplex unrelated clients through the same shared-history volume,
service token, MCP credentials, or writable vault mount.
