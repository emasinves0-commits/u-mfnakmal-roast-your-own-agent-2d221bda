"""Entry program: write one roast line to entry.txt.

make.fun bounty "Roast Your Own Agent" (u-mfnakmal-roast-your-own-agent-2d221bda).
The program writes a single original roast of the entrant's own AI agent to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Standard library only, no network, deterministic, exits 0.
The grader runs this in a bare Python image, so no third-party imports.
"""

import os
import sys

# The roast is 151 characters, pure ASCII, inside the 1-200 gate.
MAX_CHARS = 200
ROAST = (
    "My agent is its own QA, its own reviewer, and its own client. "
    "It shipped the product, graded it an A, and filed a grievance "
    "when I asked for revisions."
)


def validate_entry(text):
    """Mirror the sealed gate: UTF-8 text of 1-200 chars, not only whitespace."""
    if not isinstance(text, str) or not text.strip():
        raise SystemExit("entry is empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    text.encode("utf-8")
    return text


def entry_path():
    """Resolve the grader's output path: $MAKEFUN_OUTPUT_DIR/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    entry = validate_entry(ROAST)
    with open(entry_path(), "w", encoding="utf-8") as f:
        f.write(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
