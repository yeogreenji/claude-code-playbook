---
image: /assets/pins/env-pin.png
title: "How to stop Claude Code from reading or editing your .env files"
description: "Two layers that keep secrets away from Claude Code: permission deny rules in settings.json and a PreToolUse hook that blocks edits and shell reads of .env, keys and lockfiles. Copy-paste config included."
---

# How to stop Claude Code from reading or editing your .env files

Coding agents read files to understand your project, and `.env` files sit right in the project root. You usually want the agent to know a variable *exists* (from `.env.example`) without ever seeing the real values. Use two layers: permission rules, and a hook that checks the actual command.

## Layer 1: deny rules in settings.json

Add deny rules to `.claude/settings.json` (committed, shared with the team):

```json
{
  "permissions": {
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)",
      "Read(./secrets/**)",
      "Read(./**/*.pem)",
      "Read(./**/*.key)"
    ]
  }
}
```

Deny rules apply to Claude Code's own file tools. Keep a committed `.env.example` with fake values so the agent still knows which variables the app expects.

*Permission rule syntax has changed between Claude Code versions; check the settings documentation for yours.*

## Layer 2: a hook that checks the real arguments

Permission rules match tool patterns. A shell command such as `cat .env` or `grep KEY .env.local` is a different path to the same file. A `PreToolUse` hook sees the actual command and file path, and exit code `2` blocks the call:

```bash
#!/usr/bin/env bash
# .claude/hooks/guard-secrets.sh  (needs jq)
input="$(cat)"
path="$(printf '%s' "$input" | jq -r '.tool_input.file_path // empty')"
cmd="$(printf '%s' "$input" | jq -r '.tool_input.command // empty')"

case "$path" in
  *.env|*.env.*|*/.env|*/.env.*|*.pem|*.key)
    case "$path" in *.env.example|*.env.sample) exit 0 ;; esac
    echo "Blocked: $path holds secrets. Use .env.example for variable names." >&2; exit 2 ;;
esac

if printf '%s' "$cmd" | grep -Eq '(^|[[:space:]/])\.env(\.[A-Za-z0-9_-]+)?([[:space:]]|$)' \
   && ! printf '%s' "$cmd" | grep -Eq '\.env\.(example|sample)'; then
  echo "Blocked: this command touches a .env file. Ask the user for the variable name instead." >&2; exit 2
fi
exit 0
```

Wire it for both file tools and the shell:

```json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Read|Edit|Write|MultiEdit|Bash",
        "hooks": [{ "type": "command", "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/guard-secrets.sh" }] }
    ]
  }
}
```

Test it before relying on it:

```bash
chmod +x .claude/hooks/guard-secrets.sh
echo '{"tool_input":{"command":"cat .env"}}'            | .claude/hooks/guard-secrets.sh; echo $?   # 2
echo '{"tool_input":{"file_path":"/app/.env.local"}}'   | .claude/hooks/guard-secrets.sh; echo $?   # 2
echo '{"tool_input":{"file_path":"/app/.env.example"}}' | .claude/hooks/guard-secrets.sh; echo $?   # 0
echo '{"tool_input":{"command":"npm test"}}'            | .claude/hooks/guard-secrets.sh; echo $?   # 0
```

## What this does not cover

- A hook is a guardrail, not a sandbox. A determined script can still read a file indirectly. The safest setup keeps production credentials off the machine where the agent runs; use development keys locally.
- Secrets that were already committed are visible in git history. Rotate them.
- Also scan commits: a pre-commit check for key patterns catches secrets pasted into source files.

---

A tested version of this guard ([`hooks/protect-files.sh`](../hooks/protect-files.sh)) is free in this repository, with `tests/test-hooks.sh`.
**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** adds a secret scan before every commit, blocks for commits on main and `--no-verify`, 7 more hooks, and an installer that merges them into your existing settings.

![Claude Code can read your .env: deny rules that help stop it](../assets/pins/env-pin.png)

*Unofficial. Not affiliated with Anthropic.*
