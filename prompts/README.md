# Prompts that work

Copy, replace the `<...>` parts, paste into the agent.

## Start of a task
> Read `<files>` and explain how `<feature>` works today, in under 10 lines. Do not change anything yet.

## Plan before code
> I want `<outcome>`. List the files you would change and the steps in order, each with the test you'd run. Wait for my OK.

## Test-first bug fix
> `<bug description>`. First write a test that fails because of this bug and show me the failure. Then fix it with the smallest change.

## Keep the change small
> Only change what is needed for `<task>`. No renames, no reformatting, no unrelated refactors. Show me the diff when done.

## When it is going in circles
> Stop. List what you have tried, what each attempt showed, and your current best hypothesis. Don't change any code in this reply.

## Review your own work
> Review the diff you just made as a strict senior reviewer. List real bugs only, with the input that triggers each.

## Hand-off
> Write a hand-off note for the next session: goal, what's done, what's left, commands to run tests, open questions. Under 20 lines.
