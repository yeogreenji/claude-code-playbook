---
title: "Claude Code MCP setup: add, share and secure MCP servers"
description: "How to connect MCP servers to Claude Code: claude mcp add for stdio and HTTP servers, local vs project vs user scope, a shared .mcp.json with environment variables, permissions for MCP tools, and fixes for common problems."
---

# Claude Code MCP setup: add, share and secure MCP servers

MCP (Model Context Protocol) servers give Claude Code new tools: a browser, your issue tracker, a database, internal APIs. This guide covers how to add them, how to share them with your team without leaking keys, and how to keep them from doing more than you want.

## Add a server

There are two kinds of server.

**Local (stdio)**: a program Claude Code starts on your machine.

```bash
claude mcp add playwright -- npx @playwright/mcp@latest
```

Everything after `--` is the command and its arguments.

**Remote (HTTP)**: a hosted server you connect to by URL.

```bash
claude mcp add --transport http github https://api.githubcopilot.com/mcp/
```

If the server needs a sign-in, run `/mcp` inside Claude Code and follow the prompt.

Pass environment variables with `-e`:

```bash
claude mcp add my-api -e API_BASE=https://api.example.com -- node ./tools/mcp-server.js
```

## Manage servers

```bash
claude mcp list          # all servers and their status
claude mcp get github    # details for one server
claude mcp remove github # remove it
```

Inside a session, `/mcp` shows each server's connection status and tools.

## Choose a scope

| Scope | Flag | Stored in | Use for |
|---|---|---|---|
| Local (default) | `--scope local` | Your user config, for this project only | Personal or experimental servers |
| Project | `--scope project` | `.mcp.json` in the repo | Servers the whole team should have |
| User | `--scope user` | Your user config, all projects | Tools you want everywhere |

Claude Code asks each person to approve project-scoped servers from `.mcp.json` before it uses them the first time.

## Share servers with .mcp.json (without sharing keys)

A project-scoped server is saved to `.mcp.json`, which you commit:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    },
    "internal-api": {
      "type": "http",
      "url": "${INTERNAL_MCP_URL}",
      "headers": {
        "Authorization": "Bearer ${INTERNAL_MCP_TOKEN}"
      }
    }
  }
}
```

`${VAR}` is read from each developer's environment, so the token stays out of git. You can give a default with `${VAR:-default}`.

## Control what MCP tools can do

MCP tools follow the same permission rules as built-in tools. Their names are `mcp__<server>__<tool>`:

```json
{
  "permissions": {
    "allow": ["mcp__playwright"],
    "deny": ["mcp__internal-api__delete_record"]
  }
}
```

- `mcp__playwright` allows every tool from that server.
- `mcp__internal-api__delete_record` targets one tool.

Hooks can match MCP tools too. A `PreToolUse` hook with the matcher `mcp__.*` sees every MCP call before it runs, which is useful for logging or blocking writes. See [Claude Code hooks: 8 copy-paste examples](claude-code-hooks-examples.md) and [Claude Code permissions](claude-code-permissions-settings.md).

## Only add servers you trust

An MCP server runs with your user's access (stdio) or receives what Claude sends it (HTTP). Before adding one:

- Prefer servers published by the vendor of the service.
- Read what tools it exposes in `/mcp` and deny the ones you do not need.
- Be careful with servers that fetch web pages or read untrusted content: that text reaches the model and can contain instructions.

## Common problems

| Symptom | Fix |
|---|---|
| Server shows as failed in `/mcp` | Run its command by hand in a terminal to see the error (missing Node, wrong path, missing env var). |
| Works for you, not for a teammate | It is probably local scope. Re-add it with `--scope project` and commit `.mcp.json`. |
| Server starts slowly and times out | Set `MCP_TIMEOUT` (milliseconds) before starting Claude Code, e.g. `MCP_TIMEOUT=20000 claude`. |
| Too many tools clutter the context | Remove servers you are not using in this project, or keep them at local scope only where needed. |

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** includes ten tested guardrail hooks (dangerous-command blocking, secret scanning, protected files), twelve subagents, ten skills and eight stack templates, with an installer that merges everything into your existing settings.

*Unofficial. Not affiliated with Anthropic. Written December 2026; check the official MCP documentation for your Claude Code version.*
