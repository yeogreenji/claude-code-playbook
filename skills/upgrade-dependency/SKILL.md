---
name: upgrade-dependency
description: Upgrade one package to a newer version safely. Use when asked to bump, update or upgrade a dependency.
---
1. Read the package's changelog between the current and target versions and list breaking changes.
2. Upgrade only that package with the project's package manager. Do not edit the lockfile by hand.
3. Fix code affected by each breaking change.
4. Run the type checker and full test suite and report the result.
