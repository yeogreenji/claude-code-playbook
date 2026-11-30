# Project notes for the coding agent (Python)

## Commands
- Environment: `uv sync` (or `pip install -e ".[dev]"`)
- Test all: `pytest -q`
- Test one: `pytest -q tests/test_foo.py::test_bar`
- Lint and format: `ruff check . && ruff format --check .`
- Types: `mypy src`

## Rules
- Python 3.11+. Type hints on every public function.
- No bare `except:`. Catch the narrowest exception.
- Tests use plain `assert` and fixtures in `tests/conftest.py`.
- Do not add a dependency without asking; put dev tools in the `dev` extra.
- Run the single test you touched before reporting done.
