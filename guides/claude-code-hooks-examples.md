---
image: /assets/pins/hooks-pin.png
title: "Claude Code hooks: 8 copy-paste examples"
description: "Copy-paste Claude Code hooks that block edits to .env files and lockfiles, dangerous shell commands, commits on main and leaked API keys, with settings.json wiring and tests."
---

# Claude Code hooks: 8 copy-paste examples that block mistakes before they happen

Hooks are shell commands Claude Code runs at fixed points in a session. They are the one place where a rule is **enforced**, not just requested: a `PreToolUse` hook that exits with code `2` stops the tool call, and whatever the hook printed to stderr is shown to Claude so it can change course.

This page collects hooks that are worth having in almost every repository. Each one reads the event JSON from stdin with `jq`, so install `jq` first.

## How hooks are wired

Hooks live in `.claude/settings.json` (shared with your team) or `~/.claude/settings.json` (just you):

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [{ "type": "command", "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-dangerous-bash.sh" }]
      }
    ]
  }
}
```

- `matcher` is the tool name: `Bash`, `Edit|Write|MultiEdit`, `Read`, and so on.
- Exit `0` lets the call through. Exit `2` blocks it; stderr becomes feedback for Claude.
- `$CLAUDE_PROJECT_DIR` points at the project root, so paths work from any subfolder.

Test any hook by hand before trusting it:

```bash
echo '{"tool_input":{"command":"rm -rf /"}}' | .claude/hooks/block-dangerous-bash.sh; echo "exit $?"
```

## 1. Block edits to secrets and lockfiles

```bash
#!/usr/bin/env bash
path="$(jq -r '.tool_input.file_path // empty')"
case "$path" in
  *.env|*.env.*|*.pem|*.key) echo "Blocked: $path looks like a secret." >&2; exit 2 ;;
  */package-lock.json|*/pnpm-lock.yaml|*/yarn.lock|*/poetry.lock|*/uv.lock|*/Cargo.lock)
    echo "Blocked: change dependencies with the package manager, not by editing $path." >&2; exit 2 ;;
esac
exit 0
```
Matcher: `Edit|Write|MultiEdit`. Full version: [`hooks/protect-files.sh`](../hooks/protect-files.sh).

## 2. Block commands that are hard to undo

Recursive delete of `/` or `~`, force-push to `main`, `git reset --hard`, `curl … | sh`, `DROP TABLE`. Matcher: `Bash`. Full version with tests: [`hooks/block-dangerous-bash.sh`](../hooks/block-dangerous-bash.sh).

## 3. Format every file Claude edits

A `PostToolUse` hook on `Edit|Write|MultiEdit` that runs prettier, ruff, gofmt or rustfmt depending on the extension. It never blocks; formatting is not worth stopping the agent for. See [`hooks/format-on-edit.sh`](../hooks/format-on-edit.sh).

## 4. Run tests when Claude says it is done

A `Stop` hook can refuse to let the session end while tests fail. Two details matter:

```bash
#!/usr/bin/env bash
input="$(cat)"
# Without this check the hook can loop forever.
[ "$(printf '%s' "$input" | jq -r '.stop_hook_active')" = "true" ] && exit 0
out="$(npm test -- --run 2>&1)" || { printf 'Tests failed:\n%s\n' "$(printf '%s' "$out" | tail -40)" >&2; exit 2; }
exit 0
```
1. Check `stop_hook_active`, or a failing suite keeps the agent in a loop.
2. Send only the tail of the output, so the context isn't flooded.

## 5. Scan staged changes for API keys before a commit

Match `git commit` in a `PreToolUse` Bash hook, run `git diff --cached`, and grep the added lines for patterns such as `AKIA[0-9A-Z]{16}`, `ghp_…`, `sk-…` and `-----BEGIN … PRIVATE KEY-----`. Block with exit 2 and tell Claude to move the value into an environment variable.

## 6. Refuse commits on main

Read the current branch with `git symbolic-ref --short HEAD` and block `git commit` / `git push` when it is `main` or `master`. Claude then creates a branch on its own.

## 7. Never skip git hooks

Block `--no-verify`, `git commit -n` and `HUSKY=0`. If a pre-commit hook fails, the fix belongs in the code.

## 8. Protect applied database migrations

Block edits to migration files that are already committed (`git ls-files --error-unmatch <path>`), while still allowing new, uncommitted migrations to be edited.

## Common problems

| Symptom | Fix |
|---|---|
| Hook never runs | `chmod +x` the script; check the matcher matches the tool name exactly |
| `jq: command not found` | Install jq |
| Stop hook loops | Add the `stop_hook_active` check |
| Hook blocks everything | Run it by hand with a harmless input and check the exit code |

---

Hooks 1–3 are free in this repository, with a test script (`tests/test-hooks.sh`).
Hooks 4–8, an installer that merges them into an existing `settings.json`, and a `doctor.sh` that checks your setup are in **[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)**: 10 hooks, 65 automated checks, 8 stack templates, 12 subagents.

![8 Claude Code hooks to copy](../assets/pins/hooks-pin.png)

*Unofficial. Not affiliated with Anthropic. Written November 2026; check the official hooks documentation for your Claude Code version.*
