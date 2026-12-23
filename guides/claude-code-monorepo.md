---
title: "Claude Code in a monorepo: CLAUDE.md layout, scoped commands and guardrails"
description: "How to set up Claude Code for a pnpm, Turborepo or Nx-style monorepo: a root CLAUDE.md plus one per package, commands that test only what changed, rules that keep the agent inside one package, and hooks for shared code."
---

# Claude Code in a monorepo: CLAUDE.md layout, scoped commands and guardrails

In a monorepo, an AI coding agent makes two expensive mistakes: it runs the **whole** test suite or build after every edit, and it edits **other packages** to make its change work. A little structure fixes both.

## Use one CLAUDE.md per level

Claude Code loads the root `CLAUDE.md` at the start of a session and reads `CLAUDE.md` files in subfolders when it works with files there. Use that:

```
CLAUDE.md                  # repo-wide: layout, tooling, cross-package rules
apps/web/CLAUDE.md         # Next.js app: its commands and conventions
apps/api/CLAUDE.md         # API service: its commands and conventions
packages/ui/CLAUDE.md      # shared component library rules
```

Keep the root file short. Package details belong next to the package, where they load only when needed.

## Root CLAUDE.md template

```markdown
# Monorepo

## Layout
- `apps/<name>` deployable apps. `packages/<name>` shared libraries.
- Each package has its own CLAUDE.md with its commands. Read it before editing that package.

## Commands (run from the repo root)
- Install: `pnpm install --frozen-lockfile`
- Test one package: `pnpm --filter <package> test`
- Test a package and everything that depends on it: `pnpm --filter "...<package>" test`
- Build only what changed: `pnpm turbo run build --filter="...[origin/main]"`
- Type check all: `pnpm turbo run typecheck`

## Rules
- Stay inside the package the task is about. If the change needs another package, say so before editing it.
- A change in `packages/*` can break every app that uses it: run the dependents' tests.
- Only repo-wide dev tools go in the root package.json.
- Shared types live in `packages/types`. Do not copy them into apps.

## Before saying you are done
Run type check and tests for the changed package and its dependents, and report the result.
```

Adjust the commands for your tool: `nx affected -t test` in Nx, `yarn workspace <name> test` in Yarn workspaces.

## Package CLAUDE.md example

```markdown
# packages/ui

- Test: `pnpm --filter @acme/ui test`
- Storybook: `pnpm --filter @acme/ui storybook` (do not start it just to check your work)
- Every exported component needs a story and a test.
- Breaking prop changes need a changeset: `pnpm changeset`.
```

## Start Claude in the right place

- For work inside one package, start Claude Code from the repo root and name the package in your request ("in `apps/web`, ..."). It can still see shared packages when it needs to.
- For a large refactor across packages, ask for a plan first and approve the list of packages it will touch.

## Guardrails that help in monorepos

- **Protect the lockfile.** One `pnpm-lock.yaml` serves every package; a hand edit breaks installs for everyone. Block edits to it with a hook: see [Claude Code hooks: 8 copy-paste examples](claude-code-hooks-examples.md).
- **Allow the scoped commands, not everything.** Add `Bash(pnpm --filter:*)` and `Bash(pnpm turbo run:*)` to your allow list so filtered runs never prompt. See [Claude Code permissions](claude-code-permissions-settings.md).
- **Test before finishing.** A [Stop hook](claude-code-stop-hook-run-tests.md) with `pnpm turbo run test --filter="...[origin/main]"` tests only the packages changed on your branch and their dependents.

## More

- [CLAUDE.md best practices](claude-md-best-practices.md)
- [CLAUDE.md for Next.js](claude-md-for-nextjs.md)

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** includes a monorepo template plus seven stack templates (Next.js, React + Vite, FastAPI, Django, Go, Rust, Java/Spring), ten tested guardrail hooks, and an installer that detects your stack and sets everything up in one command.

*Unofficial. Not affiliated with Anthropic.*
