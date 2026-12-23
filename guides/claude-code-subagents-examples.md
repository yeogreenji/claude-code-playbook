---
title: "Claude Code subagents: 5 examples worth adding to every repo"
description: "Ready-to-use Claude Code subagent files (code reviewer, test writer, debugger, security reviewer, migration planner) with the frontmatter, tool limits and prompts that make them useful."
---

# Claude Code subagents: 5 examples worth adding to every repo

A subagent is a Markdown file in `.claude/agents/` that gives Claude a separate helper with its own instructions, its own tool list and its own context window. The main session hands it a task and gets back a short summary.

They pay off for two reasons:

- **Independence.** A reviewer that did not write the code, and is not allowed to edit it, gives a more honest second opinion.
- **Clean context.** Searching 40 files for callers fills the main conversation with noise. A subagent does the search and returns ten lines.

## Anatomy of a subagent file

```markdown
---
name: code-reviewer
description: Reviews the current diff for bugs, missing tests and risky changes. Use after finishing a change and before committing.
tools: Read, Grep, Glob, Bash
---
You review code changes. You do not edit files.
...
```

- **`description` is the trigger.** Claude decides when to delegate by reading it, so write it as "Use when ..." with words you actually type.
- **`tools` is the safety boundary.** Reviewers and planners should not get `Edit` or `Write`.
- Keep the body to numbered steps and a defined output. Vague agents return vague results.

## 1. code-reviewer (read-only)

Runs `git diff`, reads the surrounding code, and reports only real problems ranked by severity, each with `file:line` and the input that triggers it. The key instruction is *"If you find nothing serious, say so in one line. Do not pad with style nits."* Without it, reviews fill up with formatting comments.
File: [`agents/code-reviewer.md`](../agents/code-reviewer.md)

## 2. test-writer

Finds the project's test command, copies the conventions of an existing test, writes one test per behaviour, then **temporarily breaks the code to prove at least one test fails**. That last step catches tests that pass no matter what.
File: [`agents/test-writer.md`](../agents/test-writer.md)

## 3. debugger (read-only)

Reproduces the failure, states one hypothesis at a time, and tests it with a read or a log line rather than by changing behaviour. After three failed hypotheses it stops and reports what it ruled out, which prevents the fix-break-fix loop.
File: [`agents/debugger.md`](../agents/debugger.md)

## 4. security-reviewer (read-only)

Checks injection, missing authorization (including object-level checks), path traversal, SSRF, secrets in code or logs, password hashing and CSRF, and runs the ecosystem's audit command. Each finding must include a concrete exploit input. *Included in Pro.*

## 5. migration-planner (read-only)

Before a column rename or drop on a live table, it finds every reader and writer and produces an expand → backfill → switch → contract plan with rollback steps, and flags locking risks such as building an index without `CONCURRENTLY`. *Included in Pro.*

## When to use which

| Situation | Subagent |
|---|---|
| Finished a change | code-reviewer, plus security-reviewer if it touches auth or user input |
| Changed code has no tests | test-writer |
| Something fails and the cause is unclear | debugger |
| Renaming or dropping a column on a live table | migration-planner |

## Install

Copy the files into `.claude/agents/`, or install the plugin from Claude Code:

```
/plugin marketplace add yeogreenji/claude-code-playbook
/plugin install greenji-dev-playbook@yeogreenji
```

---

Agents 1–3 are free in this repository. **[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** has 12 subagents (security reviewer, migration planner, performance profiler, dependency upgrader, API designer, incident investigator, UI reviewer, refactorer, docs writer and more), 10 tested hooks and a one-command installer.

*Unofficial. Not affiliated with Anthropic.*
