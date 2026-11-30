# Project notes for the coding agent (TypeScript / Node)

## Commands
- Install: `npm ci`
- Typecheck: `npx tsc --noEmit`
- Test all: `npm test -- --run`
- Test one file: `npx vitest run src/foo.test.ts`
- Lint: `npx eslint . --max-warnings=0`

## Rules
- `strict` mode stays on. Never add `any` or `// @ts-ignore` to silence an error; fix the type.
- Use `import type` for type-only imports.
- Keep functions pure where possible; side effects live in `src/io/`.
- After editing a `.ts` file, run the typecheck and the nearest test file.
- Do not edit `package-lock.json` by hand. Ask before adding a dependency.
