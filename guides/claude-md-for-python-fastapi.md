---
title: "CLAUDE.md for Python and FastAPI: a template AI coding agents follow"
description: "A short CLAUDE.md template for Python and FastAPI projects: exact uv, pytest, ruff and mypy commands, and the rules agents get wrong (Pydantic schemas, blocking calls in async routes, Alembic migrations)."
---

# CLAUDE.md for Python and FastAPI: a template AI coding agents follow

Claude Code reads `CLAUDE.md` at the start of every session. In a Python project the most useful content is **the exact commands** (agents guess between `pip`, `poetry` and `uv`, and between `pytest` and `unittest`) and **a few framework rules** that a capable developer new to the repo would miss.

## The template

```markdown
# Project notes for the coding agent (FastAPI)

## Commands
- Env: `uv sync`
- Run: `uv run fastapi dev app/main.py`
- Test one: `uv run pytest tests/test_users.py -q`
- Test all (fast): `uv run pytest -q -x`
- Lint/format: `uv run ruff check . && uv run ruff format --check .`
- Types: `uv run mypy app`

## Layout
- `app/routes/` thin route handlers
- `app/schemas/` Pydantic request/response models
- `app/repositories/` database access
- `tests/` mirrors `app/`

## Rules
- Request and response bodies are Pydantic models in app/schemas/. Never return ORM objects directly.
- Database access goes through app/repositories/; routes stay thin.
- Use Depends for the DB session and the current user.
- Every new endpoint gets tests for: success, validation error (422), and auth failure (401/403).
- Async routes must not call blocking libraries; use the async client or run_in_threadpool.
- Alembic: autogenerate, then read and fix the migration before applying it locally. Never edit an applied migration.
- Python 3.11+, type hints on public functions, no bare except.
- Ask before adding a dependency; dev tools go in the dev group.
```

## Why these rules

**Exact commands with `uv run`.** Without them, agents run `pip install` into the wrong environment or call a global `pytest` that cannot import your package. One line saves several failed attempts per session.

**Pydantic schemas, not ORM objects.** Returning an ORM object leaks internal fields (password hashes, internal ids) and couples the API to the table layout. Agents do it because it is shorter.

**Three tests per endpoint.** "Write tests" produces happy-path tests only. Naming 422 and 401/403 gets you the cases that catch real regressions.

**No blocking calls in `async def`.** A synchronous HTTP client or database driver inside an async route blocks the event loop and slows every request. It works in tests, so agents don't notice.

**Read the Alembic migration.** Autogenerate misses renames (it emits drop + add, which loses data) and server defaults. Telling the agent to read and fix the file catches this before it runs.

## Plain Python (no FastAPI)

Keep the Commands section and these rules: type hints on public functions, no bare `except:`, tests with plain `assert` and fixtures in `conftest.py`, and "run the single test you touched before reporting done". A ready file is in [`templates/claude-md/python.md`](../templates/claude-md/python.md).

## Keep it enforced

Rules like "never edit `.env`" or "never edit an applied migration" are better as hooks than as instructions, because hooks are enforced. See [how to keep Claude Code away from .env files](stop-claude-code-reading-env-files.md) and [hooks examples](claude-code-hooks-examples.md).

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** includes this FastAPI template plus Django, Next.js, React + Vite, Go, Rust, Java/Spring and monorepo templates, a migration guard hook, and an installer that detects your stack and sets everything up in one command.

*Unofficial. Not affiliated with Anthropic.*
