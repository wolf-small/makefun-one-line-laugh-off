#!/usr/bin/env python3
"""The One-Line Laugh-Off entry: writes one funny line to entry.txt."""
import os
import sys

ENTRY = "I don't need therapy; I need someone to stand behind me whispering 'don't say that' half a second before I say it."
MAX_CHARS = 200


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write atomically via a temp file in the same directory, then rename.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
