---
image: /assets/pins/perm-pin.png
title: "Claude Code permissions: a settings.json allow and deny list that stops the prompts"
description: "How Claude Code permission rules work in settings.json (allow, ask, deny), which file to put them in, rule syntax for Bash, Read, Edit and WebFetch, and a copy-paste starter config for everyday development."
---

# Claude Code permissions: a settings.json allow and deny list that stops the prompts

Claude Code asks before it runs a shell command, edits a file or fetches a URL. That is safe, but answering "yes" to `npm test` fifty times a day is not. Permission rules in `settings.json` let you approve the safe things once and block the dangerous things for good.

## Which file

| File | Scope | Commit it? |
|---|---|---|
| `~/.claude/settings.json` | You, in every project | No |
| `.claude/settings.json` | Everyone working in this project | Yes |
| `.claude/settings.local.json` | You, in this project only | No (Claude Code git-ignores it) |

Run `/permissions` inside Claude Code to see the rules in effect and which file each came from.

## How the three lists work

```json
{
  "permissions": {
    "allow": [],
    "ask": [],
    "deny": []
  }
}
```

- **allow**: runs without asking.
- **ask**: always asks, even if an allow rule would match.
- **deny**: never runs. Claude is told it was blocked.

When several rules match, **deny wins over ask, and ask wins over allow**. That lets you allow a broad pattern and carve out exceptions.

## Rule syntax

| Rule | Matches |
|---|---|
| `Bash(npm run test)` | Exactly that command |
| `Bash(npm run test:*)` | That command with any arguments after it |
| `Bash(git diff:*)` | `git diff`, `git diff --cached`, `git diff main...HEAD` |
| `Read(./.env)` | Reading the `.env` file in the project root |
| `Read(./secrets/**)` | Anything under `secrets/` |
| `Edit(./src/**)` | Edits anywhere under `src/` |
| `WebFetch(domain:docs.python.org)` | Fetches from that domain |
| `mcp__github` | Every tool from the MCP server named `github` |

The `:*` suffix is a prefix match on the command. Claude Code understands shell operators, so `Bash(npm run test:*)` does not also approve `npm run test && rm -rf build`.

## A starter config

Put this in `.claude/settings.json` and adjust the commands to your stack:

```json
{
  "permissions": {
    "allow": [
      "Bash(npm run lint)",
      "Bash(npm run test:*)",
      "Bash(npm run build)",
      "Bash(git status)",
      "Bash(git diff:*)",
      "Bash(git log:*)",
      "Bash(ls:*)",
      "Edit(./src/**)",
      "Edit(./tests/**)"
    ],
    "ask": [
      "Bash(git push:*)",
      "Bash(npm install:*)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)",
      "Read(./secrets/**)",
      "Edit(./package-lock.json)",
      "Bash(curl:*)",
      "Bash(rm -rf:*)"
    ]
  }
}
```

Why these choices:

- **Read-only git and your test, lint and build scripts** are the commands Claude runs most and the least likely to hurt anything.
- **`git push` and `npm install`** change things outside your working tree, so they stay on ask.
- **`.env` and `secrets/`** are denied so keys never enter the conversation. See [How to stop Claude Code from reading or editing .env files](stop-claude-code-reading-env-files.md) for why a deny rule alone is not the whole answer.
- **Lockfiles** should change only through the package manager, never through a hand edit.

## Where permission rules stop

Permission rules match the tool call as written. They are a good first layer, not a sandbox:

- `Bash(rm -rf:*)` does not catch `find . -delete` or a script that deletes files.
- A deny on `Read(./.env)` does not stop `cat .env` through Bash unless you also deny that command.

For checks that look at what a command actually does, use a **PreToolUse hook**: a script that receives every tool call as JSON and can block it with exit code 2. [Claude Code hooks: 8 copy-paste examples](claude-code-hooks-examples.md) has ready-made ones for dangerous commands and protected files.

## Permission modes

Press Shift+Tab in Claude Code to cycle modes:

- **Default**: asks according to your rules.
- **Accept edits**: file edits run without asking for the session; shell commands still follow your rules.
- **Plan**: Claude can read and plan but not change anything.

Your deny rules apply in all three modes.

## Get the guardrails as a plugin

The hooks this guide refers to install in one step:

```
/plugin marketplace add yeogreenji/claude-code-playbook
/plugin install greenji-guardrails@yeogreenji
```

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** includes ten tested guardrail hooks, eight stack templates, and an installer that merges them into your existing `settings.json` without overwriting it.

![A Claude Code allow and deny list in settings.json](../assets/pins/perm-pin.png)

*Unofficial. Not affiliated with Anthropic.*
