# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/adithyafarhan182-bot/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/adithyafarhan182-bot/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the make.fun bounty
[One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351):
a reusable prompt formula a developer pastes to an AI coding agent to ship a
clean, zero-bug TypeScript app in a single pass.

## What it does

`main.py` writes the formula to `/output/entry.txt` (UTF-8, at most 1000
characters, asserted before writing). Fill the `{APP}`, `{STACK}`,
`{FEATURES}` and `{LIMITS}` placeholders per project and paste the rest as
written.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Why this formula

- **Strict typing, no escape hatches** — `strict` plus
  `noUncheckedIndexedAccess` and `exactOptionalPropertyTypes`, with `any`,
  `as`-casts, `@ts-ignore` and non-null `!` banned outright; state is modelled
  as discriminated unions and external input is zod-validated at the boundary.
- **Explicit error handling** — errors are values (`Result<T,E>`) or typed
  errors at one catch boundary; no swallowed catches or floating promises.
- **Tests and a hard gate** — unit plus per-feature integration tests, then
  `tsc --noEmit && eslint . --max-warnings=0 && vitest run && npm run build`
  must be green, and every feature is exercised end-to-end.
- **Proof, not claims** — the agent must paste commands, passing output, test
  count and manual runs before calling anything shipped.
- **Reusable** — `{APP}`, `{STACK}`, `{FEATURES}` and `{LIMITS}` adapt it to
  any project; the rest pastes as written.

New to make.fun? Join with my referral link: https://make.fun/r/mgwpv082
