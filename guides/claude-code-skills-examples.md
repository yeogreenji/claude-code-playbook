---
title: "Claude Code skills: how SKILL.md works, with 5 examples you can copy"
description: "What Claude Code skills are, where SKILL.md files go, how to write a description Claude actually picks up, how to bundle reference files and scripts, and five ready-to-use skills."
---

# Claude Code skills: how SKILL.md works, with 5 examples you can copy

A skill is a folder with a `SKILL.md` file that teaches Claude Code how to do one kind of task. Unlike a slash command, you do not have to trigger it: Claude reads every skill's short description at the start of a session and loads the full instructions only when a task matches.

## Where skills live

| Location | Scope |
|---|---|
| `.claude/skills/<name>/SKILL.md` | This project (commit it to share with the team) |
| `~/.claude/skills/<name>/SKILL.md` | You, in every project |
| `skills/<name>/SKILL.md` inside a plugin | Everyone who installs the plugin |

## Anatomy of a SKILL.md

```markdown
---
name: release-notes
description: Write release notes from git history since the last tag. Use when asked for release notes, a changelog entry, or "what changed since vX".
---
# Release notes

1. Find the last tag: `git describe --tags --abbrev=0`.
2. List commits since then: `git log <tag>..HEAD --oneline`.
3. Group them under Features, Fixes and Internal.
4. Write one line per user-visible change, in plain language.
```

- **name**: lowercase letters, numbers and hyphens.
- **description**: the only part Claude sees before it decides to use the skill. Say **what it does and when to use it**, including the words people actually type ("changelog", "what changed").
- **body**: the steps. Write them as you would for a capable colleague who has never seen this repo.

## Why descriptions matter most

Because only the description is in context up front, a vague one means the skill never fires.

| Weak | Strong |
|---|---|
| Helps with tests | Write unit tests for a function or file following this repo's test style. Use when asked to add, write or fix tests. |
| Database stuff | Create and review Alembic migrations. Use when changing SQLAlchemy models or when asked for a migration. |

## Bundle files the skill needs

A skill folder can hold more than `SKILL.md`:

```
.claude/skills/api-client/
├── SKILL.md
├── reference.md        # long API details, read only when needed
└── scripts/
    └── validate.py     # a script the skill tells Claude to run
```

Point to them from `SKILL.md` ("For error codes see reference.md", "Run `python scripts/validate.py <file>` and fix every error it reports"). Claude reads them only when the step needs them, so long reference material costs nothing until it is used.

## 5 skills to copy

### 1. PR review

```markdown
---
name: pr-review
description: Review a pull request or branch diff against main and produce a ranked list of findings. Use when asked to review a PR, a branch, or "my changes".
---
1. Find the base with `git merge-base HEAD origin/main` (fall back to `main`).
2. Read the diff, then read each changed file in full.
3. Check: does it do what the title says, correctness bugs (with a failing input), missing tests, security and data-loss risks, breaking changes.
4. Output a table: severity, file:line, problem, suggested fix.
5. End with one verdict: ready, ready after fixes, or needs rework.
```

### 2. Test writer

```markdown
---
name: write-tests
description: Write unit tests for a function or file following this repo's existing test style. Use when asked to add, write or improve tests.
---
1. Find two existing test files near the target and copy their structure, imports and naming.
2. Cover the normal case, edge cases (empty, null, boundaries) and one failure case.
3. Run only the new test file and fix failures caused by the test, not by changing the code under test.
4. Report what is covered and anything you could not test.
```

### 3. Dependency upgrade

```markdown
---
name: upgrade-dependency
description: Upgrade one package to a newer version safely. Use when asked to bump, update or upgrade a dependency.
---
1. Read the package's changelog between the current and target versions and list breaking changes.
2. Upgrade only that package with the project's package manager. Do not edit the lockfile by hand.
3. Fix code affected by each breaking change.
4. Run the type checker and full test suite and report the result.
```

### 4. Bug triage

```markdown
---
name: triage-bug
description: Reproduce and locate the cause of a bug report before fixing it. Use when given an error message, stack trace or bug report.
---
1. Restate the expected and actual behaviour in one line each.
2. Reproduce it with the smallest command or test you can. If you cannot, say what is missing.
3. Trace the cause to a specific file and line, and explain why it happens.
4. Propose a fix and a test that would have caught it. Do not apply the fix until asked.
```

### 5. Project documentation update

```markdown
---
name: update-docs
description: Update README and docs after a code change. Use when asked to document a change or when a public API, CLI flag or config option changed.
---
1. List what changed for users from the diff: new options, renamed commands, changed defaults.
2. Update the README and any file in docs/ that mentions them. Keep the existing tone and headings.
3. Update code examples so they run as written.
4. Do not document internal refactors.
```

## Skills, commands or subagents?

- **Skill**: Claude decides when to use it, based on the description. Best for "how we do X here".
- **Slash command**: you type `/name` to start it. See [Claude Code custom slash commands: 7 examples](claude-code-slash-commands-examples.md).
- **Subagent**: a separate context window with its own tools, for long side tasks. See [Claude Code subagents: 5 examples](claude-code-subagents-examples.md).

## Install skills as a plugin

The PR review and release notes skills, plus review and test subagents and planning commands, install in one step:

```
/plugin marketplace add yeogreenji/claude-code-playbook
/plugin install greenji-dev-playbook@yeogreenji
```

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** includes ten skills, twelve subagents, six commands, ten tested guardrail hooks and eight stack templates, with an installer that sets everything up in one command.

*Unofficial. Not affiliated with Anthropic.*
