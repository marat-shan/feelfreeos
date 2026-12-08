# Threat model

## Assets and trust zones

Protected assets include vault contents, entity registry integrity, Anthropic/OpenAI and
MCP credentials, Telegram identities, shared history, and external systems reachable
through MCP. Telegram updates, attachments, quoted messages, web pages, and model output
are untrusted.

The n8n workflow is the ingress policy layer. The owner sidecar is privileged; the guest
sidecar is intentionally read-only. Docker host, n8n administrators, host root, and
configured MCP servers remain trusted infrastructure.

## Threats and controls

### Web prompt injection

Fetched pages can ask the agent to disclose secrets or execute instructions. The prompt
marks web content untrusted, `Bash` is always disallowed, skills cannot be downloaded, and
MCP scope is profile-based. WebSearch/WebFetch can still return malicious content; users
should not treat model interpretation of arbitrary pages as a security proof.

### False success claims

The sidecar records file snapshots/diffs and observed tool calls. A mutation claim without
either triggers one corrective retry and then a truthful failure. Tool-name matching does
not prove that a remote service committed a transaction; important external writes still
need service-side audit logs.

### Role escalation

Telegram sender and chat allowlists are checked before routing. Guest requests go to a
container with a read-only vault and no full MCP file. Write permission requires owner
role plus an explicit write expression in the current message. History, quoted text,
forwarded text, and short confirmations do not grant it. Lines beginning with `>` are
removed from write-intent evaluation; explicit `[Quoted message]`,
`[Ответ на сообщение]`, and forwarded-message markers fail closed by excluding the marker
and everything after it.

Compromise of the bot token, n8n credential store, workflow editor, or host can bypass
these checks. Rotate credentials and redeploy after any suspected compromise.

### Unicode and negation confusion

Write-intent matching is Unicode-aware and accepts common inflections while rejecting
nearby negation such as `не создавай` and `do not create`. Natural language is ambiguous:
unrecognized wording can fail closed, while adversarial phrasing may still be
misclassified. Keep consequential MCP actions confirmation-based at the MCP service too.

### Stale Claude sessions

Owner and guest Claude session stores are separate. Shared history is keyed by tenant,
mode, chat, and thread. Missing stale sessions are replaced and retried once; owner-only
reset markers invalidate both workers' local session references. Reset cancels and reaps
the active child before deleting the local mapping and shared history. Timeout and task
cancellation paths terminate, then kill after a grace period if needed. Shared history is
not encrypted by this module.

### Skills supply chain

The agent is instructed not to obtain or create skills, skill paths in the vault are
rejected by post-run validation, and the verified skill directory is mounted read-only.
An operator can still place malicious code in that directory. Review provenance and
content manually; do not auto-sync public skill registries.

### Secrets

Secrets live in Docker/n8n environment or credential stores, never workflow JSON or vault
notes. Sidecar endpoints require a bearer token and publish no ports. Container
environment, process inspection, backups, and n8n execution data can expose secrets to
host administrators; protect those systems and avoid logging request headers.

### Files and attachments

Attachment paths must resolve beneath the temporary file root. Office/PDF parsers operate
on untrusted files and may contain library vulnerabilities or decompression bombs. Apply
upstream size limits, patch images regularly, and consider malware scanning for
multi-user deployments. Text snapshots exclude binary media and are not a complete
rollback system.

### MCP allowlist

Guest receives only the read profile. Owner receives full additions only for current
explicit write intent. A server advertised as read-only may itself be buggy or malicious.
Prefer physically read-only credentials and filtering proxies; deny-by-prompt is not an
authorization boundary.

## Explicit non-guarantees

This module is defense in depth, not a hardened multi-tenant sandbox. It does not protect
against Docker daemon/root compromise, malicious n8n administrators, vulnerable parsers,
malicious preinstalled Claude Code/skills, compromised MCP servers, Anthropic service
behavior, or data leakage that occurs through a legitimately allowed read response.
Deploy one client tenant per isolated stack and vault.
