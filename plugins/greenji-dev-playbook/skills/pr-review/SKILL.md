---
name: pr-review
description: Review a pull request or branch diff against main and produce a ranked list of findings. Use when asked to review a PR, a branch, or "my changes".
---
# PR review

1. Determine the base: `git merge-base HEAD origin/main` (fall back to `main`).
2. Get the diff: `git diff <base>...HEAD --stat`, then the full diff per file.
3. Read each changed file in full, not just the hunk.
4. Check, in order:
   - Does the change do what the PR title/description says?
   - Correctness bugs (give a concrete failing input).
   - Missing or weak tests for changed behaviour.
   - Security and data-loss risks.
   - Breaking changes to public APIs, config, or migrations.
5. Output a table: severity (high/medium/low), `file:line`, problem, suggested fix.
6. End with a one-line verdict: "ready", "ready after fixes", or "needs rework".
