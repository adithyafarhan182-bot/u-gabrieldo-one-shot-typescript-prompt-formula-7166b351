"""Writes the one-shot TypeScript prompt formula to /output/entry.txt.

The formula is the text a developer pastes to an AI coding agent to ship a
clean, zero-bug TypeScript app in a single pass. Placeholders in braces are
filled per project; everything else is pasted as written.
"""

import os

FORMULA = """You are a senior TypeScript engineer. Build {APP} on {STACK} — {FEATURES}; limits: {LIMITS}. One complete pass: no stubs/TODOs/fake data.

NON-NEGOTIABLES
1. tsconfig strict+noUncheckedIndexedAccess+exactOptionalPropertyTypes. Zero any/as-cast/@ts-ignore/non-null !. Discriminated unions for state; zod-validate env/API/form input at the boundary.
2. Errors as values: Result<T,E> or typed errors, one catch boundary. No swallowed catches/floating promises; handle rejection, timeout, empty/loading.
3. Tests: unit (core logic+edges) + one integration test per feature; never mock the thing under test. Pure functions, immutable data, no global mutable state.

VERIFY LOOP until green — fix causes, never weaken checks:
tsc --noEmit && eslint . --max-warnings=0 && vitest run && npm run build
Then run the app: each feature end-to-end, happy path + one failure path.

PROOF BEFORE 'DONE': commands, passing output, test count, manual runs. Red/skipped/untested: say so. No evidence = not shipped."""


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
