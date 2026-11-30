#!/usr/bin/env bash
# PostToolUse hook for Edit|Write|MultiEdit.
# Formats the file that was just changed, if a formatter for it is installed.
# Never blocks: formatting problems are not worth stopping the agent for.
input="$(cat)"
path="$(printf '%s' "$input" | jq -r '.tool_input.file_path // empty')"
[ -z "$path" ] || [ ! -f "$path" ] && exit 0

case "$path" in
  *.ts|*.tsx|*.js|*.jsx|*.json|*.css|*.md)
    command -v npx >/dev/null && npx --no-install prettier --write "$path" >/dev/null 2>&1 ;;
  *.py)
    command -v ruff >/dev/null && ruff format "$path" >/dev/null 2>&1 ;;
  *.go)
    command -v gofmt >/dev/null && gofmt -w "$path" ;;
  *.rs)
    command -v rustfmt >/dev/null && rustfmt "$path" >/dev/null 2>&1 ;;
esac
exit 0
