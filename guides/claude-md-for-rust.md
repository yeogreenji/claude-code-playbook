---
title: "CLAUDE.md for Rust: a template AI coding agents follow"
description: "A short CLAUDE.md template for Rust projects: cargo check, targeted cargo test, clippy with -D warnings and cargo fmt, plus the rules agents get wrong (unwrap in library code, clone to silence the borrow checker, unsafe, new crates)."
---

# CLAUDE.md for Rust: a template AI coding agents follow

Claude Code reads `CLAUDE.md` at the start of every session. In Rust, agents usually get code to compile. The problems are **how** they get there: `unwrap()` everywhere, `.clone()` added until the borrow checker is quiet, and full `cargo build` runs when `cargo check` would do.

## The template

```markdown
# Project

One sentence on what this crate or service does.

## Commands
- Fast compile check: `cargo check --all-targets`
- Test one: `cargo test -p my_crate test_name`
- Test a crate: `cargo test -p my_crate`
- Lint: `cargo clippy --all-targets -- -D warnings`
- Format: `cargo fmt`

## Layout
- `crates/core/` domain types and logic, no I/O.
- `crates/server/` HTTP layer; depends on core, never the reverse.

## Rules
- No `unwrap()` or `expect()` in library code. Return `Result` with a typed error (`thiserror`).
  `expect("reason")` is fine in tests and `main`.
- Prefer borrowing to cloning. If you add `.clone()` to satisfy the borrow checker, say why in your summary.
- No `unsafe` without asking first; every `unsafe` block needs a `// SAFETY:` comment.
- Ask before adding a crate. Never edit `Cargo.lock` by hand.
- Public items get a doc comment.

## Before saying you are done
Run `cargo fmt`, `cargo clippy --all-targets -- -D warnings`, and the tests for the crates you changed, and report the result.
```

## Why each rule is there

- **`cargo check` first.** It skips code generation, so the edit-check loop stays fast. Agents otherwise run `cargo build` after every edit.
- **No `unwrap()` in libraries.** Agents use it to get past a `Result` quickly. It compiles, then panics in production.
- **Explain every new `.clone()`.** Cloning is the agent's easiest way out of a borrow error. Asking for a reason makes it look for a borrow first and shows you where it did not.
- **Clippy with `-D warnings`.** Treating warnings as errors stops warnings from piling up across agent edits.
- **Ask before adding crates.** Each new crate adds compile time and supply-chain risk.

## Make the checks automatic

- Format every edited `.rs` file: the format-on-edit hook in [Claude Code hooks: 8 copy-paste examples](claude-code-hooks-examples.md) runs `rustfmt` on it.
- Run tests before Claude finishes: [Stop hook guide](claude-code-stop-hook-run-tests.md) (use `cargo clippy --all-targets -- -D warnings && cargo test` as the command).

## More templates

- [CLAUDE.md best practices](claude-md-best-practices.md)
- [CLAUDE.md for Go](claude-md-for-go.md)
- [CLAUDE.md for React + Vite](claude-md-for-react-vite.md)
- [CLAUDE.md for Python and FastAPI](claude-md-for-python-fastapi.md)

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** includes Rust, Go, Java/Spring, Django, FastAPI, Next.js, React + Vite and monorepo templates, ten tested guardrail hooks, and an installer that detects your stack and sets everything up in one command.

*Unofficial. Not affiliated with Anthropic.*
