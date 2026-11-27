#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — writes the single emoji to entry.txt.

The entry emoji lives in entry.txt next to this file and is the single
source of truth; main.py copies it to the kit's required output path.
It never writes anything else.

The emoji is the hut (U+1F6D6): a beach hut / overwater bungalow — the
dream vacation itself, not just one activity inside a trip. It is a
single code point, so it is 1 character and 4 bytes of UTF-8, inside
the gate's 1-8 characters.
"""
import os

# Hut emoji, written as an escape so the source bytes are exact whatever
# editor or transport touches this file: U+1F6D6.
ENTRY = "\U0001F6D6"
# The emoji is 1 character / 4 bytes, inside the gate's 1-8.
# entry.txt holds exactly these bytes, with no trailing newline.


def load_entry():
    """Read the emoji from entry.txt beside this file; fall back to the
    embedded copy if the file is ever missing, so the program still
    produces the exact intended emoji."""
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
            emoji = f.read().strip()
        if emoji:
            return emoji
    except OSError:
        pass
    return ENTRY


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    # Never chmod the output directory: the grader runs as uid 65534 and
    # /output is another user's mount, so chmod on the directory raises
    # PermissionError after the file is written and fails the run.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emoji = load_entry()
    # Gate check, same as the sealed scorer: UTF-8 text of 1 to 8
    # characters, not only white space — and the task wants exactly one
    # emoji, so a single character. Fail loudly here rather than
    # shipping an entry the gate would refuse.
    if not emoji.strip() or len(emoji) > 8 or len(emoji) != 1:
        return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(emoji)
    try:
        # Leave the output readable by every user (the grader collects it
        # as another user), but never let a chmod failure fail the run.
        os.chmod(path, 0o644)
    except OSError:
        pass
    # Read back what was written: the grader judges the file's bytes,
    # so fail loudly here rather than silently shipping a wrong entry.
    try:
        with open(path, encoding="utf-8") as f:
            written = f.read()
    except OSError:
        return 1
    if written != emoji:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
