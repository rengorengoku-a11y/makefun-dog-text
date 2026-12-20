#!/usr/bin/env python3
"""Write one dog-to-owner text message to the make.fun output file.

The entry is a single line: the dog secretly swallowed the spare house
key "to keep it safe", and the named locksmith, Pete, is now following
the dog around the yard with a poop bag. One secret action by the
narrator, one named third party whose day irreversibly changes in the
final clause.
"""

import os
from pathlib import Path

LINE = (
    "please come home. i swallowed your spare house key to keep it safe, "
    "and now Pete the locksmith is following me around the yard with a poop bag"
)

MAX_CHARS = 160


def main() -> None:
    # Gate checks, asserted before anything is written: UTF-8 text of
    # 1 to 160 characters, not only white space, exactly one line.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    assert LINE.strip(), "line must not be only white space"
    assert LINE == LINE.strip(), "line must not carry padding white space"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    encoded = (LINE + "\n").encode("utf-8")  # raises if not encodable

    # An empty MAKEFUN_OUTPUT_DIR falls back to the sealed default rather
    # than silently writing into the current working directory.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(encoded)

    # Read back and assert the exact bytes the sealed scorer will see.
    written = entry_path.read_bytes()
    assert written == encoded, "entry.txt does not match the intended line"
    text = written.decode("utf-8")
    assert text == LINE + "\n"
    assert 1 <= len(text.rstrip("\n")) <= MAX_CHARS
    assert text.strip()


if __name__ == "__main__":
    main()
