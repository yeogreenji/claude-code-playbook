#!/usr/bin/env bash
# PreToolUse hook for Read|Grep.
# Stops the agent from reading secret files (.env, keys) into the conversation.
# Uses the JSON decision format instead of exit code 2: the reason is shown to
# Claude, so it can ask the user instead of retrying, and the output is easy to test.
set -euo pipefail
input="$(cat)"
path="$(printf '%s' "$input" | jq -r '.tool_input.file_path // .tool_input.path // empty')"
[ -z "$path" ] && exit 0

case "$path" in
  *.env.example|*.env.sample|*.env.template) exit 0 ;;
  *.env|*.env.*|*/.env|*/.env.*|*/secrets/*|*.pem|*.key|*/id_rsa|*/id_ed25519|*/.npmrc|*/.netrc)
    jq -n --arg p "$path" '{hookSpecificOutput:{hookEventName:"PreToolUse",permissionDecision:"deny",permissionDecisionReason:("Reading " + $p + " would put secrets into the conversation. Ask the user for the specific non-secret value you need instead.")}}'
    exit 0 ;;
esac
exit 0
