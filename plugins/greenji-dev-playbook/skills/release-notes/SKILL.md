---
name: release-notes
description: Draft user-facing release notes from git history between two tags or since the last tag. Use when asked for a changelog, release notes, or "what changed".
---
# Release notes

1. Find the range: `git describe --tags --abbrev=0` for the last tag; the range is `<tag>..HEAD` unless the user gives one.
2. Collect: `git log <range> --no-merges --pretty='%h %s'`.
3. Group into: Added, Changed, Fixed, Removed, Security. Drop chores, CI, and refactors with no user-visible effect.
4. Rewrite each line for users: what they can now do or what no longer breaks. No commit hashes in the text.
5. Put breaking changes first under "Breaking", with the migration step.
6. Output Markdown ready to paste into a GitHub release.
