---
description: Fix a GitHub issue end to end (reproduce, fix, test, summarize)
---
Issue: $ARGUMENTS

1. Read the issue (`gh issue view $ARGUMENTS` if it is a number).
2. Reproduce it with a failing test first. Show the failure.
3. Make the smallest fix that makes the test pass.
4. Run the related test files and the linter.
5. Summarize: root cause, fix, test added. Do not commit unless asked.
