# greenji-dev-playbook

A small, focused workflow plugin for Claude Code: plan first, fix with a failing test, review before you commit, and hand off cleanly between sessions.

## What it adds

| Type | Name | What it does |
|---|---|---|
| Subagent | code-reviewer | Reviews the current diff for bugs, missing tests and risky changes. Read-only tools. |
| Subagent | test-writer | Writes focused tests for a file or function, runs them, and checks that they can fail. |
| Subagent | debugger | Finds the root cause of a failure one hypothesis at a time. Read-only tools. |
| Skill | pr-review | Reviews a branch against main and returns a ranked table of findings and a verdict. |
| Skill | release-notes | Drafts user-facing release notes from git history since the last tag. |
| Command | /plan | Produces a step-by-step plan with a test per step, then waits for approval. |
| Command | /fix-issue | Reproduces an issue with a failing test, fixes it, and summarizes the root cause. |
| Command | /catchup | Summarizes the current branch so a new session can continue. |

Everything is plain Markdown instructions. The plugin runs no scripts and makes no network calls of its own.

## More

Tested safety hooks, CLAUDE.md templates and prompts live in the main repository: https://github.com/yeogreenji/claude-code-playbook

Unofficial. Not affiliated with or endorsed by Anthropic. MIT licensed.
