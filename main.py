#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line joke about office life to
/output/entry.txt. The joke is the whole entry: it must be one line,
1-200 characters, and land on first read.

The joke turns on a double standard every office worker recognises:
the same act is judged by who does it, not by what it is.
"""

import os
import sys

# The entry: one line, manager at its centre, no recycled printer /
# Monday / meeting-recap punchline. The twist is the relabelling:
# logging off at five is "quiet quitting" for staff, but "executive
# presence" for the boss leaving at three.
JOKE = (
    "My manager calls logging off at 5 'quiet quitting', "
    "but when he leaves at 3 it's 'executive presence'."
)

MAX_CHARS = 200


def output_dir() -> str:
    """Where the entry text goes; overridable for local testing."""
    return os.environ.get("OUTPUT_DIR", "/output")


def clear_contents(directory: str) -> None:
    """Remove only the contents of the directory, never the dir itself.

    The grader creates /output and cannot recreate it if it is deleted,
    so this clears files inside it and leaves the directory in place.
    Nested directories are removed recursively.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            clear_contents(path)
            os.rmdir(path)
        else:
            os.remove(path)


def validate(joke: str) -> None:
    """Enforce the gate: 1-200 characters, one line, not only whitespace."""
    if not joke.strip():
        raise ValueError("joke is empty or only whitespace")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if len(joke) > MAX_CHARS:
        raise ValueError(f"joke is {len(joke)} chars, over the 200 limit")


def main() -> int:
    validate(JOKE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    clear_contents(out)
    target = os.path.join(out, "entry.txt")
    # Write exactly the joke: no trailing newline, so the file's
    # character count is the joke's character count.
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    # Re-read and confirm the file on disk is exactly the joke.
    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != JOKE:
        raise RuntimeError("entry.txt on disk does not match the joke")
    print(f"wrote {target} ({len(JOKE)} chars)")
    print(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
