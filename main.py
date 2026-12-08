"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to the grader output location.
Entry text: 1-1000 chars (gate), UTF-8, no trailing newline.
"""

import os
import sys


ROLE_LINE = (
    "You are a senior TypeScript engineer. "
    "Build [APP] with [STACK]: no stubs, no TODOs."
)

HARD_RULES = [
    "HARD RULES - never break these:",
    "1. strict mode; every function typed; no any, unknown, as-casts, "
    "@ts-ignore, @ts-expect-error, or ! assertions.",
    "2. Errors are values: return Result<T, AppError>; throw only typed "
    "errors, caught at one boundary; never swallow errors, never silent null.",
    "3. Validate all external input at the boundary (zod); pure functions, "
    "no globals, no input mutation.",
    "4. Tests first: a unit test per public function, plus one happy-path "
    "and one failure test per feature.",
    "5. Gates before done: npm run build && npm run lint && npm test - "
    "zero errors, zero warnings.",
]


VERIFY_BLOCK = (
    "VERIFY: run the gates, fix each failure, re-run until green. "
    "Then paste PROOF: each command, its exit code, tests passed/failed, "
    "and anything you could not verify. "
    "Never say shipped until every gate is green."
)

VARIANTS_BLOCK = (
    "VARIANTS: API -> contract tests; UI -> empty/error/loading states + a11y; "
    "CLI -> --help and exit codes."
)


def check_formula_length(text, limit=1000):
    """Gate: entry must be 1..1000 chars of non-whitespace text."""
    if not (1 <= len(text) <= limit) or not text.strip():
        raise ValueError("formula length %d outside 1..%d" % (len(text), limit))
    return text


def resolve_output_path():
    """ENTRY_OUT (file or dir) -> MAKEFUN_OUTPUT_DIR -> /output/entry.txt -> cwd."""
    explicit = os.environ.get("ENTRY_OUT")
    if explicit:
        if os.path.isdir(explicit) or explicit.endswith(os.sep):
            return os.path.join(explicit, "entry.txt")
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def build_formula():
    sections = [ROLE_LINE, "", "\n".join(HARD_RULES), VERIFY_BLOCK, VARIANTS_BLOCK]
    return check_formula_length("\n\n".join(sections))


def main():
    text = build_formula()
    target = resolve_output_path()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
