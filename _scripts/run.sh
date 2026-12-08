#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON_BIN="${PYTHON_BIN:-python3}"

usage() {
  cat <<'EOF'
Usage:
  ./_scripts/run.sh doctor
  ./_scripts/run.sh cron-example
  ./_scripts/run.sh import-example
  ./_scripts/run.sh notify "message text"   # send a one-off Telegram message
  ./_scripts/run.sh inbox-flush             # deliver undelivered 00_Inbox notes
  ./_scripts/run.sh inbox-new "Title"       # create a new 00_Inbox record
  ./_scripts/run.sh inbox-archive           # archive closed/stale inbox records
EOF
}

cmd="${1:-}"
if [[ -z "${cmd}" ]]; then
  usage
  exit 1
fi

case "${cmd}" in
  doctor)
    echo "OK: ROOT_DIR=${ROOT_DIR}"
    echo "OK: PYTHON_BIN=${PYTHON_BIN}"
    [[ -f "${ROOT_DIR}/_meta/entity-registry.json" ]] || {
      echo "ERROR: missing _meta/entity-registry.json"
      exit 1
    }
    echo "OK: registry found"
    ;;
  cron-example)
    "${PYTHON_BIN}" "${ROOT_DIR}/_scripts/cron_example.py"
    ;;
  import-example)
    "${PYTHON_BIN}" "${ROOT_DIR}/_scripts/import_example.py"
    ;;
  notify)
    shift || true
    "${PYTHON_BIN}" "${ROOT_DIR}/_scripts/notify_telegram.py" --text "${*:-}"
    ;;
  inbox-flush)
    "${PYTHON_BIN}" "${ROOT_DIR}/_scripts/notify_telegram.py" --inbox
    ;;
  inbox-new)
    shift || true
    "${PYTHON_BIN}" "${ROOT_DIR}/_scripts/inbox.py" --title "${*:-Untitled}"
    ;;
  inbox-archive)
    "${PYTHON_BIN}" "${ROOT_DIR}/_scripts/cron_inbox_archive.py"
    ;;
  *)
    echo "Unknown command: ${cmd}"
    usage
    exit 1
    ;;
esac
