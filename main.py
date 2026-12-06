"""Entry program for the make.fun Hot Take bounty.

Writes one controversial-but-true line about AI coding agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

# One unhedged sentence, 146 characters: a specific, defensible claim —
# code review, not code writing, is the engineering skill agents leave us.
ENTRY_TEXT = (
    "AI coding agents have made code review the only real engineering "
    "skill left, because writing code is now the cheap part and reading "
    "it is the job."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(out_dir, "entry.txt")

    # The entry text is defined below.
    text = ENTRY_TEXT

    os.makedirs(out_dir, exist_ok=True)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(text)

    try:
        os.chmod(entry_path, 0o644)
    except OSError:
        pass

    return 0


if __name__ == "__main__":
    sys.exit(main())
