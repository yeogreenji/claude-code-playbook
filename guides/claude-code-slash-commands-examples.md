---
title: "Claude Code custom slash commands: 7 copy-paste examples"
description: "How to write custom slash commands for Claude Code: where the files go, $ARGUMENTS and positional arguments, frontmatter, and seven ready-to-use commands for planning, commits, reviews and debugging."
---

# Claude Code custom slash commands: 7 copy-paste examples

A custom slash command is a Markdown file whose body becomes the prompt when you type `/name`. Use one whenever you catch yourself pasting the same instructions into Claude Code more than twice.

## Where the files go

| Location | Scope | Typed as |
|---|---|---|
| `.claude/commands/plan.md` | This project (commit it so the team shares it) | `/plan` |
| `~/.claude/commands/plan.md` | You, in every project | `/plan` |
| `.claude/commands/git/commit.md` | Project, grouped in a folder | `/commit` (the folder shows in the description) |

The file name is the command name. Restart or open a new session if a new command does not show up in the `/` menu.

## The parts of a command file

```markdown
---
description: One line shown in the / menu
argument-hint: [issue-number]
allowed-tools: Bash(git diff:*), Bash(git status:*)
---
Prompt text. $ARGUMENTS is replaced with everything typed after the command.
```

- `$ARGUMENTS` is the whole argument string. `$1`, `$2` and so on are the individual positional arguments.
- `@path/to/file` in the body pulls that file's contents into the prompt.
- A line starting with `` !`command` `` runs the shell command first and inserts its output. This needs a matching `Bash(...)` entry in `allowed-tools`.
- All frontmatter keys are optional. Without `description`, the menu shows the first line of the body.

## 1. /plan: think before editing

```markdown
---
description: Produce a step-by-step plan before writing any code
argument-hint: [task]
---
Do not edit any files yet.

Task: $ARGUMENTS

1. Read the files you would need to change and list them with one line each on why.
2. List the steps in order. Each step should be small enough to test on its own.
3. Name the test you will run after each step.
4. List risks and open questions.
Stop and wait for approval.
```

## 2. /commit: a commit message from the staged diff

```markdown
---
description: Write a commit message for the staged changes
allowed-tools: Bash(git diff:*), Bash(git status:*), Bash(git commit:*)
---
## Context
- Status: !`git status --short`
- Staged diff: !`git diff --cached`

Write a commit message for the staged diff only: a subject under 72 characters in the imperative mood, a blank line, then a short body explaining why. Show it to me, then run git commit with it.
```

## 3. /fix-issue: from issue number to tested fix

```markdown
---
description: Reproduce, fix and test a GitHub issue
argument-hint: [issue-number]
allowed-tools: Bash(gh issue view:*)
---
Issue: !`gh issue view $1`

1. Write a failing test that reproduces the issue.
2. Make the smallest change that makes it pass.
3. Run the full test file and report the result.
Do not refactor unrelated code.
```

## 4. /review: a second pair of eyes on your branch

```markdown
---
description: Review the current branch against main
allowed-tools: Bash(git diff:*), Bash(git log:*)
---
Commits: !`git log --oneline main..HEAD`
Diff: !`git diff main...HEAD`

Review this diff for bugs, missing tests and unclear names. List findings by severity with file:line. Do not rewrite the code; only report.
```

## 5. /catchup: resume after a break

```markdown
---
description: Summarize uncommitted work so a new session can continue
allowed-tools: Bash(git status:*), Bash(git diff:*)
---
Status: !`git status --short`
Diff: !`git diff`

Summarize what is in progress, what looks finished, and the next step. Keep it under 10 lines.
```

## 6. /explain: onboarding to an unfamiliar file

```markdown
---
description: Explain a file to someone new to the codebase
argument-hint: [path]
---
Explain @$1 to a developer who is new to this repo: what it is for, the main functions, what calls it, and one thing that is easy to break. Do not change anything.
```

## 7. /test-for: tests for a single function

```markdown
---
description: Write tests for one function
argument-hint: [file] [function]
---
Write tests for `$2` in @$1. Cover the normal case, edge cases and one failure case. Follow the existing test style in this repo, run the tests, and report the result.
```

## Commands, skills or subagents?

- **Command**: you trigger it by typing `/name`. Best for repeatable prompts you start yourself.
- **Skill** (`.claude/skills/<name>/SKILL.md`): Claude can load it on its own when the task matches its description. Best for procedures Claude should follow without being asked.
- **Subagent** (`.claude/agents/<name>.md`): runs in its own context window with its own tool list. Best for long side tasks such as a code review that would otherwise fill your main conversation. See [Claude Code subagents: 5 examples](claude-code-subagents-examples.md).

## Get these as a plugin

All of the commands above, plus review and test-writing subagents and guardrail hooks, install in one step:

```
/plugin marketplace add yeogreenji/claude-code-playbook
/plugin install greenji-dev-playbook@yeogreenji
```

---

**[Claude Code Playbook Pro](https://studioyeodan.gumroad.com/l/claude-code-playbook-pro)** includes six commands, ten skills, twelve subagents, ten tested hooks and eight stack templates, with an installer that sets everything up in one command.

*Unofficial. Not affiliated with Anthropic.*
