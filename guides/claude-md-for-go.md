---
title: "CLAUDE.md for Go: a template AI coding agents follow"
description: "A short CLAUDE.md template for Go projects: exact go build, go test -run, -race and golangci-lint commands, plus the Go rules agents get wrong (error wrapping, context.Context, table-driven tests, internal packages)."
---

# CLAUDE.md for Go: a template AI coding agents follow

Claude Code reads `CLAUDE.md` at the start of every session. In a Go project, agents rarely struggle with syntax. They struggle with **which tests to run** (running `go test ./...` on a large module after every edit) and **project conventions** such as how errors are wrapped or where `context.Context` goes.

## The template

```markdown
# Project

One sentence on what this service does.

## Commands
- Build: `go build ./...`
- Test one package: `go test ./internal/store/...`
- Test one function: `go test ./internal/store -run TestGetUser -v`
- Race detector before finishing: `go test -race ./...`
- Lint: `go vet ./... && golangci-lint run`
- Format: `gofmt -w` on changed files (never hand-format)

## Layout
- `cmd/<name>/` entry points only; no business logic.
- `internal/` everything not meant to be imported by other modules.
- `internal/store/` database access; nothing else talks to the database.

## Rules
- Handle every error. Wrap with context: `fmt.Errorf("load user %d: %w", id, err)`.
- Use `errors.Is` / `errors.As`, never string comparison on error messages.
- `context.Context` is the first parameter of anything that does I/O. Never store it in a struct.
- Tests are table-driven with `t.Run` subtests. Use `t.Helper()` in helpers.
- No package-level mutable state. No `init()` with side effects.
- Do not add a dependency without asking. Prefer the standard library.

## Before saying you are done
Run gofmt, `go vet ./...`, and the tests for the packages you changed, and report the result.
```

## Why each rule is there

- **Test one function, then one package.** `go test -run` keeps the edit-test loop fast. The full race run happens once, at the end.
- **Error wrapping with `%w`.** Without it, agents return bare `err` and you lose the call path, or use `%v` and break `errors.Is`.
- **Context first, never in a struct.** This is a standard Go convention, and agents mix the two styles when the codebase does not state one.
- **No new dependencies without asking.** Agents often reach for a library where a few lines of standard library would do.
- **The "done" section.** It turns "should work now" into a reported test result.

## Make the checks automatic

A rule in CLAUDE.md is a reminder. A hook enforces it:

- Format every edited `.go` file: see the format-on-edit example in [Claude Code hooks: 8 copy-paste examples](claude-code-hooks-examples.md).
- Run `go test` before Claude finishes: [Stop hook guide](claude-code-stop-hook-run-tests.md) (replace `npm test` with `go test ./...`).

## More templates

- [CLAUDE.md best practices](claude-md-best-practices.md)
- [CLAUDE.md for Next.js](claude-md-for-nextjs.md)
- [CLAUDE.md for Python and FastAPI](claude-md-for-python-fastapi.md)

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** includes Go, Rust, Java/Spring, Django, FastAPI, Next.js, React + Vite and monorepo templates, ten tested guardrail hooks, and an installer that detects your stack and sets everything up in one command.

*Unofficial. Not affiliated with Anthropic.*
