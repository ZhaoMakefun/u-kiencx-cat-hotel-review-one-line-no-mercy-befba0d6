"""Cat Hotel Review: One Line, No Mercy.

Writes a single original one-line hotel review in a cat's voice, rating
its human as the hotel, to entry.txt. Standard library only, no network
access, fully deterministic: the same bytes every run.
"""

import os
from pathlib import Path

MAX_CHARS = 159

LINE = (
    "One star: the minibar is just my own kibble in a fancier bowl, "
    "the turndown service is a human foot, and checkout is whenever "
    "the staff feels like waking up."
)


def main() -> None:
    # The review is fixed text: no randomness, no clock, no I/O besides
    # the single output file, so repeated runs are byte-identical.
    text = LINE.strip()
    if not text:
        raise SystemExit("entry line must not be empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
