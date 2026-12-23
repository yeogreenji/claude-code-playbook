---
image: /assets/pins/claudemd-pin.png
title: "CLAUDE.md best practices: what to put in it, what to leave out, and a template"
description: "How to write a CLAUDE.md file that Claude Code actually follows: where the files live, what belongs in them, what wastes context, how to import other files, and a short template you can copy."
---

# CLAUDE.md best practices: what to put in it, what to leave out, and a template

`CLAUDE.md` is a Markdown file Claude Code loads into context at the start of every session. A good one saves you from repeating the same corrections every day. A bad one is a long wall of text that costs tokens and gets ignored.

## Where CLAUDE.md files live

| File | Applies to |
|---|---|
| `CLAUDE.md` in the project root | Everyone on the project (commit it) |
| `CLAUDE.md` in a subfolder | Loaded when Claude works with files in that folder |
| `~/.claude/CLAUDE.md` | You, in every project |
| `CLAUDE.local.md` in the project root | You, in this project only (keep it out of git) |

Run `/init` in a project to have Claude Code draft a first version from your codebase, then cut it down using the rules below. Run `/memory` to see which files are loaded and to edit them.

## What to put in

1. **Exact commands.** How to install, run, test one file, lint and type-check. Agents otherwise guess between `npm`, `pnpm` and `yarn`, or `pytest` and `unittest`.
2. **Project layout in a few lines.** Where the app code, tests and generated files are. Only the parts that are not obvious from folder names.
3. **Rules a capable newcomer would get wrong.** "All database access goes through `repositories/`", "never edit files in `generated/`", "use the `Result` type, not exceptions".
4. **How to verify work.** "Run `npm run typecheck` and the tests for the files you changed before saying you are done."
5. **Workflow preferences.** Branch naming, commit message style, whether to open a PR or stop.

## What to leave out

- **Things the code already says.** Claude can read your `package.json` and folder tree. Restating them costs context on every turn.
- **General advice.** "Write clean code" and "follow best practices" change nothing.
- **Long documentation.** Link to it or import it (below) only where it is needed.
- **Secrets.** CLAUDE.md is plain text in your repo and in the conversation.
- **Rules you never check.** If a rule matters, enforce it with a hook or a test, and keep a one-line reminder here.

## Write rules Claude can follow

| Vague | Specific |
|---|---|
| Be careful with the database | Never write raw SQL in route handlers; add a function in `db/queries.ts` |
| Keep tests up to date | Every bug fix adds a failing test first, in `tests/` next to the module |
| Format code properly | Run `npm run format` after editing; do not hand-format |

Use short imperative bullets. Put the most important rules first. If one rule is critical, say so plainly ("IMPORTANT: never commit to `main`"); do not mark everything important.

## Import other files

CLAUDE.md can pull in other files with `@path`:

```markdown
See @README.md for the project overview.
API conventions: @docs/api-conventions.md
```

Use this for content that already exists and stays current elsewhere, so you are not maintaining two copies.

## A template

```markdown
# Project

One sentence on what this app does and who uses it.

## Commands
- Install: `pnpm install`
- Dev server: `pnpm dev`
- Test one file: `pnpm vitest run path/to/file.test.ts`
- All checks before finishing: `pnpm lint && pnpm typecheck && pnpm test`

## Layout
- `src/server/` API routes; business logic lives in `src/server/services/`
- `src/db/` schema and queries; migrations in `src/db/migrations/`
- `src/generated/` is generated. Do not edit.

## Rules
- Validate all request bodies with the zod schemas in `src/schemas/`.
- Never change a migration that has been merged; add a new one.
- Use `logger` from `src/lib/logger.ts`, not `console.log`.

## Workflow
- Make a plan and wait for approval before changes that touch more than 3 files.
- Commit messages: imperative mood, under 72 characters.
- Before saying you are done, run the checks above and report the result.
```

That is about 25 lines. Most projects need no more than 60.

## Keep it current

- When you correct Claude on the same thing twice, add a line.
- When a rule stops being true, delete it the same day. A wrong rule is worse than a missing one.
- Review the file with each major dependency upgrade.

## Stack-specific templates

- [CLAUDE.md for Next.js (App Router)](claude-md-for-nextjs.md)
- [CLAUDE.md for Python and FastAPI](claude-md-for-python-fastapi.md)

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** includes eight stack templates (Next.js, React + Vite, FastAPI, Django, Go, Rust, Java/Spring, monorepo), ten tested guardrail hooks, and an installer that detects your stack and sets everything up in one command.

![What to put in CLAUDE.md](../assets/pins/claudemd-pin.png)

*Unofficial. Not affiliated with Anthropic.*
