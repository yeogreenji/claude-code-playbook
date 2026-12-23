# Claude Code Playbook

Copy-paste configuration for **Claude Code** and other AI coding agents: `CLAUDE.md` templates, safety hooks, subagents, skills, slash commands and prompts.

> Unofficial. Not affiliated with or endorsed by Anthropic.

**New here?** Start with the [guides](#guides): hooks, permissions, CLAUDE.md, skills, subagents, slash commands and MCP setup.

**Check your config:** paste your `CLAUDE.md`, `settings.json` or `.mcp.json` into [AgentLint](https://yeogreenji.github.io/agent-lint/) (free, runs in the browser) to find leaked keys, broken hooks and risky permissions.

**Want the full setup in one command?** [Claude Code Playbook Pro ($29)](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro): 11 tested hooks, 12 subagents, 10 skills, 8 stack templates and an installer that merges into your existing `settings.json`.

## What's inside

| Folder | What it is | Where it goes in your project |
|---|---|---|
| [`templates/claude-md/`](templates/claude-md) | `CLAUDE.md` starters: generic, TypeScript/Node, Python | `CLAUDE.md` (repo root) |
| [`hooks/`](hooks) | Block edits to secrets and lockfiles, stop the agent reading `.env` and keys, block dangerous shell commands, auto-format on edit | `.claude/hooks/` + `.claude/settings.json` |
| [`agents/`](agents) | Subagents: code reviewer, test writer, debugger | `.claude/agents/` |
| [`skills/`](skills) | Skills: PR review, release notes, test writing, dependency upgrades, bug triage, docs updates | `.claude/skills/` |
| [`commands/`](commands) | Slash commands: `/plan`, `/fix-issue`, `/catchup` | `.claude/commands/` |
| [`prompts/`](prompts) | Prompts for planning, test-first fixes, getting unstuck | paste into chat |

## Install only the skills (any agent)

The skills in [`skills/`](skills) also work with the open [skills CLI](https://skills.sh) for Claude Code, Cursor, Codex and other agents:

```
npx skills add yeogreenji/claude-code-playbook
```

## Install as a plugin (1 minute)

In Claude Code:

```
/plugin marketplace add yeogreenji/claude-code-playbook
/plugin install greenji-guardrails@yeogreenji      # hooks + subagents + skills + commands
# or, without hooks:
/plugin install greenji-dev-playbook@yeogreenji
```

This enables the hooks (guardrails only), subagents, skills and commands for your sessions. The `CLAUDE.md` templates and prompts are not part of the plugin; copy those by hand (below).

## Quick start: copy files (2 minutes)

```bash
# from your project root
git clone --depth 1 https://github.com/yeogreenji/claude-code-playbook /tmp/ccp
mkdir -p .claude/hooks .claude/agents .claude/skills .claude/commands
cp /tmp/ccp/hooks/*.sh .claude/hooks/ && chmod +x .claude/hooks/*.sh
cp /tmp/ccp/hooks/settings.example.json .claude/settings.json   # merge by hand if you already have one
cp /tmp/ccp/agents/*.md .claude/agents/
cp -r /tmp/ccp/skills/* .claude/skills/
cp /tmp/ccp/commands/*.md .claude/commands/
cp /tmp/ccp/templates/claude-md/generic.md CLAUDE.md             # then fill in the <...> parts
```

The hooks need `jq` (`brew install jq` / `apt install jq`).

## Tested

The hooks ship with a test script that feeds them sample tool calls and checks that they block or allow as expected:

```bash
./tests/test-hooks.sh   # 21 passed, 0 failed
```

## Pro edition

Everything above is free and stays free. Pro is for people who would rather not wire it up by hand.

| | Free (this repo) | [Pro ($29, one-time)](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro) |
|---|---|---|
| Hooks | 4 (protect secrets/lockfiles, deny reading secrets, block dangerous shell, format on edit) | 11: adds secret scan before commit, run tests when the agent stops, block commits to main, block `--no-verify`, migration guard, session context, notifications |
| `CLAUDE.md` templates | generic, TypeScript/Node, Python | Next.js, React + Vite, Django, FastAPI, Go, Rust, Java/Spring, monorepo |
| Subagents / skills / commands | 3 / 6 / 3 | 12 / 10 / 6 |
| Setup | copy files yourself | `install.sh`: detects your stack and test command, merges into an existing `settings.json` without touching your own hooks (backup kept) |
| Troubleshooting | – | `doctor.sh`: finds broken hook paths, invalid JSON, tracked `.env` files, slow or failing tests |
| Tests | – | 65 automated checks on the hooks and installer |
| Guide | web guides below | 12-page workflow guide (PDF) |

Not sure? Use the free version first. If the hooks save you one bad commit or a leaked key, Pro adds the rest in one command.

**Write about Claude Code?** Recommend Pro and earn 30% of each sale through Gumroad's affiliate program: [become an affiliate](https://studioyeodan.gumroad.com/affiliates).

## Guides

- [Claude Code hooks: 8 copy-paste examples](guides/claude-code-hooks-examples.md)
- [A CLAUDE.md for Next.js (App Router)](guides/claude-md-for-nextjs.md)
- [Claude Code subagents: 5 examples](guides/claude-code-subagents-examples.md)
- [How to stop Claude Code from reading or editing .env files](guides/stop-claude-code-reading-env-files.md)
- [CLAUDE.md for Python and FastAPI](guides/claude-md-for-python-fastapi.md)
- [CLAUDE.md for Go](guides/claude-md-for-go.md)
- [CLAUDE.md for React + Vite](guides/claude-md-for-react-vite.md)
- [CLAUDE.md for Rust](guides/claude-md-for-rust.md)
- [Claude Code in a monorepo](guides/claude-code-monorepo.md)
- [Claude Code custom slash commands: 7 examples](guides/claude-code-slash-commands-examples.md)
- [Claude Code permissions: a settings.json allow and deny list](guides/claude-code-permissions-settings.md)
- [CLAUDE.md best practices and a template](guides/claude-md-best-practices.md)
- [Claude Code skills: how SKILL.md works, with 5 examples](guides/claude-code-skills-examples.md)
- [Claude Code MCP setup: add, share and secure MCP servers](guides/claude-code-mcp-setup.md)
- [Claude Code hooks not working? 10 causes and fixes](guides/claude-code-hooks-not-working.md)
- [Make Claude Code run your tests before it says done (Stop hook)](guides/claude-code-stop-hook-run-tests.md)

**한국어 가이드**

- [클로드 코드 훅 설정: 위험 명령·.env 수정 자동 차단](guides/ko/claude-code-hooks-ko.md)
- [클로드 코드 권한 설정: settings.json allow·deny 템플릿](guides/ko/claude-code-permissions-ko.md)
- [CLAUDE.md 작성법과 스택별 템플릿](guides/ko/claude-md-guide-ko.md)

## Why these defaults

- **Hooks over instructions.** A rule in `CLAUDE.md` can be forgotten in a long session; a `PreToolUse` hook that exits with code 2 cannot. Put "never do X" rules in hooks.
- **Short `CLAUDE.md`.** Commands, layout, and a handful of rules. Everything else costs context on every turn.
- **Subagents for review.** A reviewer that is told not to edit gives a second opinion in its own context; it can still run commands such as `git diff`.

## Contributing

Issues and PRs welcome, especially tested hooks and `CLAUDE.md` templates for other stacks (Go, Rust, Java, Next.js, Django).

## License

MIT
