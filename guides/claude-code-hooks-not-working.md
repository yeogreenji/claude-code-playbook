---
title: "Claude Code hooks not working? 10 causes and how to fix each"
description: "A checklist for Claude Code hooks that never run, run but do not block, or loop forever: settings location, matchers, exit codes, stdin JSON, paths, permissions, jq, Stop hook loops and how to debug."
---

# Claude Code hooks not working? 10 causes and how to fix each

You added a hook to `settings.json` and nothing happens, or it runs but Claude carries on anyway. Work through this list in order; most problems are in the first five.

## 1. The hook is in the wrong file or the JSON is invalid

Hooks are read from `~/.claude/settings.json`, `.claude/settings.json` or `.claude/settings.local.json`. A single trailing comma makes the whole file invalid.

```bash
jq . .claude/settings.json > /dev/null && echo "valid JSON"
```

Then run `/hooks` inside Claude Code. If your hook is not listed there, Claude Code has not loaded it.

## 2. You edited settings during a session

Claude Code takes a snapshot of hooks when the session starts. If you edit the settings file by hand mid-session, review the change in `/hooks` or start a new session before testing.

## 3. The matcher does not match the tool name

Matchers are case-sensitive and match tool names, not file names:

| You want to catch | Matcher |
|---|---|
| Shell commands | `Bash` |
| File edits and new files | `Edit\|Write` |
| Every tool | `*` (or leave the matcher empty) |
| Every MCP tool | `mcp__.*` |

`"matcher": "bash"` or `"matcher": ".env"` will never fire.

## 4. The script is not executable or cannot be found

```bash
chmod +x .claude/hooks/protect-files.sh
head -1 .claude/hooks/protect-files.sh   # should be a shebang such as #!/usr/bin/env bash
```

Hooks do not always run from your project root. Use the project directory variable instead of a relative path:

```json
"command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/protect-files.sh"
```

## 5. The hook exits with 1 instead of 2

Only **exit code 2** blocks a tool call. Its stderr is sent to Claude as the reason.

| Exit code | Effect |
|---|---|
| 0 | Success; the tool call goes ahead |
| 2 | Blocks the call (PreToolUse) and shows stderr to Claude |
| Anything else | A non-blocking error; the call still goes ahead |

```bash
echo "Blocked: edits to .env are not allowed" >&2
exit 2
```

## 6. The script reads the wrong input

The hook receives JSON on **stdin**, not as arguments or environment variables. The fields you usually need:

```bash
input=$(cat)
cmd=$(printf '%s' "$input" | jq -r '.tool_input.command // empty')     # Bash
path=$(printf '%s' "$input" | jq -r '.tool_input.file_path // empty')  # Edit / Write
```

Read stdin once into a variable; a second `cat` returns nothing.

## 7. jq is not installed

Many hook scripts depend on `jq`. If it is missing, the variables above are empty and nothing matches, so the hook silently allows everything. Check with `command -v jq`, and make the script fail closed:

```bash
command -v jq >/dev/null || { echo "jq is required for this hook" >&2; exit 2; }
```

## 8. The pattern misses the real command

`grep 'rm -rf /'` does not catch `rm -fr /`, `rm -r -f /` or `sudo rm -rf /`. Test your hook against the variants you care about by piping sample JSON into it:

```bash
echo '{"tool_name":"Bash","tool_input":{"command":"rm -fr /tmp/x"}}' | .claude/hooks/block-dangerous-bash.sh; echo "exit $?"
```

Keep these checks in a test script so you notice when an edit breaks them.

## 9. A Stop hook loops forever

A Stop hook that blocks (for example, "tests are failing, keep going") makes Claude continue, which ends with another Stop, which blocks again. Check the `stop_hook_active` field and let Claude stop the second time:

```bash
input=$(cat)
if [ "$(printf '%s' "$input" | jq -r '.stop_hook_active')" = "true" ]; then
  exit 0
fi
```

## 10. The hook is too slow

Hooks have a timeout (60 seconds by default). A full test suite in a hook can exceed it. Run a fast subset, or set a `timeout` on that hook in seconds:

```json
{ "type": "command", "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/run-tests.sh", "timeout": 180 }
```

## How to debug any hook

- Start Claude Code with `claude --debug` to see each hook as it runs, with its exit code and output.
- Pipe sample JSON into the script yourself, as in step 8.
- Add `echo "hook ran" >> /tmp/hook.log` at the top to confirm it is called at all.

## Hooks that already pass these checks

The hooks in this repository read stdin correctly, use `$CLAUDE_PROJECT_DIR`, exit 2 to block, and come with a test script:

```
/plugin marketplace add yeogreenji/claude-code-playbook
/plugin install greenji-guardrails@yeogreenji
```

More copy-paste examples: [Claude Code hooks: 8 examples](claude-code-hooks-examples.md).

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** includes ten guardrail hooks with 65 automated checks, a `doctor.sh` that checks your settings, hook scripts and tools, and an installer that merges hooks into your existing `settings.json`.

*Unofficial. Not affiliated with Anthropic. Written December 2026; check the official hooks documentation for your Claude Code version.*
