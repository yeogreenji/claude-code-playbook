# Security Policy

## Supported versions

Only the latest commit on `main` is supported.

## Reporting a vulnerability

Please open a [private security advisory](https://github.com/yeogreenji/claude-code-playbook/security/advisories/new) instead of a public issue. Include the hook or file affected, the input that bypasses it, and what you expected to happen.

We aim to reply within 7 days.

## Scope

This repository ships shell hooks that run on your machine when Claude Code calls tools. They only read the JSON Claude Code passes on stdin and exit with a status code. They make no network calls and write no files except through the optional formatter hook. Review any hook before you enable it.
