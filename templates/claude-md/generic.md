# Project notes for the coding agent

## What this project is
<One paragraph: what it does, who uses it, what must never break.>

## Commands
- Install: `<npm ci | uv sync | ...>`
- Test (fast, run after every change): `<npm test -- --run>`
- Test (single file): `<npm test -- path/to/file.test.ts>`
- Lint and types: `<npm run lint && npm run typecheck>`
- Run locally: `<npm run dev>`

## Layout
- `src/` application code
- `tests/` tests mirror `src/` paths
- Generated files (do not edit by hand): `<dist/, *.gen.ts>`

## Rules
- Make the smallest change that solves the task. Do not refactor unrelated code.
- Run the single-file test for anything you touch before saying you are done.
- Never commit secrets. `.env*` files are off limits.
- Ask before adding a new dependency.
- If a test fails and you cannot fix it in two attempts, stop and report what you tried.

## Style
- <Formatter> decides formatting; do not hand-format.
- Prefer <named exports / dataclasses / ...>.
