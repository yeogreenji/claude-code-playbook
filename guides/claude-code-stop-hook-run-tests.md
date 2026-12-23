---
title: "Make Claude Code run your tests before it says \"done\": a Stop hook"
description: "A tested Claude Code Stop hook that runs your test suite when Claude tries to finish, sends failures back so it keeps fixing, skips when nothing changed, and avoids infinite loops with stop_hook_active."
---

# Make Claude Code run your tests before it says "done": a Stop hook

"All done, the tests should pass now." Then you run them and they don't. A `Stop` hook fixes this: it runs when Claude is about to finish its turn, and if your tests fail, it sends the failure back so Claude keeps working.

## The hook

Save as `.claude/hooks/run-tests-on-stop.sh` and make it executable (`chmod +x`):

```bash
#!/usr/bin/env bash
input="$(cat)"
# Let Claude stop if this hook already blocked once in this cycle.
if [ "$(printf '%s' "$input" | jq -r '.stop_hook_active // false')" = "true" ]; then
  exit 0
fi
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
# Skip when nothing changed.
if git rev-parse --git-dir >/dev/null 2>&1 && [ -z "$(git status --porcelain)" ]; then
  exit 0
fi
out="$(npm test 2>&1)"; code=$?
[ $code -eq 0 ] && exit 0
{ echo "Tests failed (exit $code). Fix them before finishing:"; printf '%s\n' "$out" | tail -n 40; } >&2
exit 2
```

Replace `npm test` with your fast test command: `pytest -x -q`, `go test ./...`, `cargo test`, `pnpm vitest run`.

## Register it

In `.claude/settings.json`:

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/run-tests-on-stop.sh",
            "timeout": 300
          }
        ]
      }
    ]
  }
}
```

`Stop` hooks take no matcher. The `timeout` is in seconds; raise it if your suite is slow.

## How it works

| Situation | What the hook does |
|---|---|
| Tests pass | Exit 0. Claude finishes normally. |
| Tests fail | Exit 2 with the last 40 lines on stderr. Claude reads them and keeps working. |
| No files changed | Exit 0 without running anything, so questions and explanations stay fast. |
| Hook already blocked once this cycle | `stop_hook_active` is `true`; exit 0 so Claude can stop instead of looping forever. |

The `stop_hook_active` check matters. Without it, a test that Claude cannot fix makes it try again and again until you interrupt it. With it, Claude gets one extra attempt and then stops and tells you what is still failing.

## Test the hook without Claude

```bash
echo '{}' | CLAUDE_PROJECT_DIR=$PWD .claude/hooks/run-tests-on-stop.sh; echo "exit $?"
echo '{"stop_hook_active":true}' | .claude/hooks/run-tests-on-stop.sh; echo "exit $?"   # always 0
```

With a failing test and uncommitted changes, the first line should print the failure and `exit 2`.

## Tips

- **Run the fast subset.** A hook that takes five minutes on every turn gets switched off. Use unit tests only, or tests related to changed files.
- **Lint and type-check too.** Chain them: `npm run lint && npm run typecheck && npm test`.
- **Keep it in the project settings** (`.claude/settings.json`) so everyone on the team gets it, and commit the script.
- **It needs `jq` and `git`.** Without `jq`, the loop guard cannot read the input. See [Claude Code hooks not working?](claude-code-hooks-not-working.md) for other common problems.

## Related

- [Claude Code hooks: 8 copy-paste examples](claude-code-hooks-examples.md)
- [CLAUDE.md best practices](claude-md-best-practices.md): add "run the checks before saying you are done" there too, so Claude does it before the hook has to.

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** includes a configurable version of this hook (test command and timeout set per project), nine more tested guardrail hooks, and an installer that merges them into your existing `settings.json`.

*Unofficial. Not affiliated with Anthropic. Written December 2026; check the official hooks documentation for your Claude Code version.*
