# Claude Code Playbook

Copy-paste configuration for **Claude Code** and other AI coding agents: `CLAUDE.md` templates, safety hooks, subagents, skills, slash commands and prompts.

> Unofficial. Not affiliated with or endorsed by Anthropic.

## What's inside

| Folder | What it is | Where it goes in your project |
|---|---|---|
| [`templates/claude-md/`](templates/claude-md) | `CLAUDE.md` starters: generic, TypeScript/Node, Python | `CLAUDE.md` (repo root) |
| [`hooks/`](hooks) | Block edits to secrets and lockfiles, block dangerous shell commands, auto-format on edit | `.claude/hooks/` + `.claude/settings.json` |
| [`agents/`](agents) | Subagents: code reviewer, test writer, debugger | `.claude/agents/` |
| [`skills/`](skills) | Skills: PR review, release notes | `.claude/skills/` |
| [`commands/`](commands) | Slash commands: `/plan`, `/fix-issue`, `/catchup` | `.claude/commands/` |
| [`prompts/`](prompts) | Prompts for planning, test-first fixes, getting unstuck | paste into chat |

## Quick start (2 minutes)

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
./tests/test-hooks.sh   # 16 passed, 0 failed
```

## Why these defaults

- **Hooks over instructions.** A rule in `CLAUDE.md` can be forgotten in a long session; a `PreToolUse` hook that exits with code 2 cannot. Put "never do X" rules in hooks.
- **Short `CLAUDE.md`.** Commands, layout, and a handful of rules. Everything else costs context on every turn.
- **Subagents for review.** A reviewer with read-only tools gives a second opinion without touching your files.

## Contributing

Issues and PRs welcome, especially tested hooks and `CLAUDE.md` templates for other stacks (Go, Rust, Java, Next.js, Django).

## License

MIT
