---
title: "CLAUDE.md for React + Vite: a template AI coding agents follow"
description: "A short CLAUDE.md template for React, TypeScript and Vite projects: exact Vitest, tsc and ESLint commands, plus the rules agents get wrong (where state lives, data fetching, Testing Library queries, accessibility, new dependencies)."
---

# CLAUDE.md for React + Vite: a template AI coding agents follow

Claude Code reads `CLAUDE.md` at the start of every session. In a React + Vite app, the most common agent mistakes are **running the wrong checks** (starting the dev server to "test", or skipping the type check) and **drifting from your patterns**: fetching inside components, adding a new state library, or writing tests that query by CSS class.

## The template

```markdown
# Project

One sentence on what this app does and who uses it.

## Commands
- Install: `npm ci`
- Dev server: `npm run dev` (do not start it just to check your work)
- Type check: `npx tsc --noEmit`
- Test one file: `npx vitest run src/components/Cart.test.tsx`
- Lint: `npx eslint src --max-warnings=0`
- Build: `npm run build`

## Layout
- `src/components/` presentational components, one per folder with its test.
- `src/features/<name>/` screens and their hooks.
- `src/api/` all data fetching, exposed as hooks. Components never call fetch directly.

## Rules
- Function components and hooks only.
- Keep state as low as possible; lift it only when two siblings need it.
- Tests use Testing Library and query by role or label text, not by class name.
- Every interactive element must be reachable by keyboard and have an accessible name.
- Do not add a state library, CSS framework or UI kit without asking.
- Types: no `any`. Prefer narrowing over type assertions.

## Before saying you are done
Run the type check, lint, and the tests for the files you changed, and report the result.
```

## Why each rule is there

- **"Do not start the dev server to check your work."** An agent that starts `npm run dev` can wait on a process that never exits. Type check, lint and tests are the real verification.
- **`vitest run` with a file path.** Plain `vitest` starts watch mode and never returns.
- **Fetching only through `src/api/`.** Without this, each new component gets its own `useEffect` + `fetch` with different loading and error handling.
- **Query by role or label.** Tests that use class names break on every styling change, and role queries also check accessibility.
- **No new libraries without asking.** Agents often add a package to solve something your codebase already handles.

## Make the checks automatic

- Run tests before Claude finishes: [Stop hook guide](claude-code-stop-hook-run-tests.md) (use `npx tsc --noEmit && npx vitest run` as the command).
- Format on every edit and block lockfile edits: [Claude Code hooks: 8 copy-paste examples](claude-code-hooks-examples.md).
- Approve the safe commands once: [Claude Code permissions](claude-code-permissions-settings.md).

## More templates

- [CLAUDE.md best practices](claude-md-best-practices.md)
- [CLAUDE.md for Next.js](claude-md-for-nextjs.md)
- [CLAUDE.md for Python and FastAPI](claude-md-for-python-fastapi.md)
- [CLAUDE.md for Go](claude-md-for-go.md)

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** includes React + Vite, Next.js, Django, FastAPI, Go, Rust, Java/Spring and monorepo templates, ten tested guardrail hooks, and an installer that detects your stack and sets everything up in one command.

*Unofficial. Not affiliated with Anthropic.*
