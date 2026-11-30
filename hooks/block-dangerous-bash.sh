#!/usr/bin/env bash
# PreToolUse hook for Bash.
# Blocks a short list of commands that are hard to undo.
set -euo pipefail
input="$(cat)"
cmd="$(printf '%s' "$input" | jq -r '.tool_input.command // empty')"
[ -z "$cmd" ] && exit 0

deny() { echo "Blocked: $1. If this is really needed, ask the user to run it." >&2; exit 2; }

grep -Eq 'rm[[:space:]]+-[a-zA-Z]*r[a-zA-Z]*f?[[:space:]]+(/|~|\$HOME)([[:space:]]|$)' <<<"$cmd" && deny "recursive delete of / or home"
grep -Eq 'git[[:space:]]+push.*(--force|-f)([[:space:]]|$)' <<<"$cmd" && grep -Eq '(main|master)' <<<"$cmd" && deny "force push to main/master"
grep -Eq 'git[[:space:]]+reset[[:space:]]+--hard' <<<"$cmd" && deny "git reset --hard discards work"
grep -Eq '(curl|wget)[^|]*\|[[:space:]]*(sudo[[:space:]]+)?(ba)?sh' <<<"$cmd" && deny "piping a download into a shell"
grep -Eiq 'drop[[:space:]]+(table|database)' <<<"$cmd" && deny "DROP TABLE/DATABASE"
exit 0
