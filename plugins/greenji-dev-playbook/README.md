# greenji-dev-playbook

A small, focused workflow plugin for Claude Code: plan first, fix with a failing test, review before you commit, and hand off cleanly between sessions.

## What it adds

| Type | Name | What it does |
|---|---|---|
| Subagent | code-reviewer | Reviews the current diff for bugs, missing tests and risky changes. Reads files and runs shell commands such as `git diff`; instructed not to edit files. |
| Subagent | test-writer | Creates and edits test files for a file or function, runs them with your test command, and checks that they can fail. |
| Subagent | debugger | Finds the root cause of a failure one hypothesis at a time. Reads files and runs shell commands (your tests, small repro commands); instructed not to edit files. |
| Skill | pr-review | Reviews a branch against main and returns a ranked table of findings and a verdict. |
| Skill | release-notes | Drafts user-facing release notes from git history since the last tag. |
| Command | /plan | Produces a step-by-step plan with a test per step, then waits for approval. |
| Command | /fix-issue | Reads an issue (via `gh issue view` when given a number), writes a failing test, edits the code to fix it, and summarizes the root cause. |
| Command | /catchup | Summarizes the current branch so a new session can continue. |

Everything is plain Markdown instructions; the plugin ships no scripts, hooks or MCP servers. The subagents and commands act through Claude Code's built-in tools, so they can read and edit files in your project and run shell commands (git, your test command, `gh`) under your normal Claude Code permission settings. Nothing in this plugin is read-only by itself: use your permission rules to limit what runs without asking.

## More

Tested safety hooks, CLAUDE.md templates and prompts live in the main repository: https://github.com/yeogreenji/claude-code-playbook

Unofficial. Not affiliated with or endorsed by Anthropic. MIT licensed.
