#!/usr/bin/env bash
# PreToolUse hook for Edit|Write|MultiEdit.
# Blocks edits to secrets, lockfiles and .git internals.
# Exit code 2 blocks the tool call; stderr is shown to the agent.
set -euo pipefail
input="$(cat)"
path="$(printf '%s' "$input" | jq -r '.tool_input.file_path // empty')"
[ -z "$path" ] && exit 0

case "$path" in
  *.env|*.env.*|*/.env|*/.env.*|*/secrets/*|*.pem|*.key)
    echo "Blocked: $path looks like a secret. Ask the user to edit it." >&2; exit 2 ;;
  */package-lock.json|*/pnpm-lock.yaml|*/yarn.lock|*/poetry.lock|*/uv.lock|*/Cargo.lock)
    echo "Blocked: $path is a lockfile. Change dependencies with the package manager instead." >&2; exit 2 ;;
  */.git/*)
    echo "Blocked: do not edit .git internals." >&2; exit 2 ;;
esac
exit 0
