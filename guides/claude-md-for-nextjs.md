---
title: "CLAUDE.md for Next.js App Router: a template that works"
description: "A short CLAUDE.md template for Next.js App Router projects with the rules AI coding agents get wrong: use client, server-only, NEXT_PUBLIC_ and build checks."
---

# A CLAUDE.md for Next.js (App Router) that actually changes what Claude does

Most `CLAUDE.md` files are too long and too generic. Claude reads the file at the start of every session, so every line costs context, and generic advice ("write clean code") changes nothing. What helps is **exact commands** and **rules specific to your stack** that a capable developer new to the repo would get wrong.

Below is a template for a Next.js App Router project, followed by why each rule is there.

## The template

```markdown
# Project notes for the coding agent (Next.js App Router)

## Commands
- Install: `npm ci`
- Dev server: `npm run dev` (http://localhost:3000)
- Typecheck: `npx tsc --noEmit`
- Lint: `npm run lint`
- Unit tests: `npx vitest run <file>`
- E2E (slow, run only when asked): `npx playwright test`
- Production build check: `npm run build`

## Layout
- `app/` routes. `page.tsx` = route, `layout.tsx` = shared shell, `route.ts` = API handler.
- `components/` shared UI. `lib/` server and shared utilities.

## Rules
- Components are Server Components by default. Add "use client" only when the file uses state, effects, browser APIs or event handlers, and keep client components small and at the leaves.
- Never import server-only code (database clients, secrets, fs) into a client component. Put it behind `import "server-only"`.
- Fetch data in Server Components or server actions, not in useEffect.
- Browser-visible env vars must start with NEXT_PUBLIC_; nothing secret gets that prefix.
- Use next/image and next/link for internal images and routes.
- After changing a route, run `npm run build` once before saying you are done.
```

## Why these rules

**"use client" at the leaves.** Agents often add `"use client"` to the top of a page to make an error go away. That turns the entire subtree into client code, ships more JavaScript and breaks server-only imports further down. Stating the rule explicitly stops the reflex.

**`server-only`.** Importing a database client into a component that later becomes a client component leaks server code into the browser bundle, or fails at build time with a confusing error. `import "server-only"` makes the mistake fail loudly and early.

**No fetching in `useEffect`.** It is the pattern most training data shows for React, and the wrong default in the App Router.

**`NEXT_PUBLIC_`.** Anything with this prefix is inlined into client JavaScript. Saying "nothing secret gets that prefix" prevents an agent from "fixing" an undefined variable by renaming a secret.

**`npm run build` before done.** `tsc` does not catch server/client boundary errors or route config mistakes; the production build does. One build at the end is cheaper than a broken deploy.

## Keep it short

Aim for under 60 lines. When Claude makes the same mistake twice, add one line. When a line hasn't mattered for a month, delete it. Rules that must never be broken (do not edit `.env`, do not force-push) belong in **hooks**, which are enforced; see [Claude Code hooks examples](claude-code-hooks-examples.md).

---

The free repository has generic, TypeScript/Node and Python templates in [`templates/claude-md/`](../templates/claude-md).
**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** adds templates for Next.js, React + Vite, Django, FastAPI, Go, Rust, Java/Spring and monorepos, plus an installer that detects your stack and sets it up in one command.

*Unofficial. Not affiliated with Anthropic.*
