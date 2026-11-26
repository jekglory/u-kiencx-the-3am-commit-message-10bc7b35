#!/usr/bin/env python3
"""The 3AM Commit Message entry.

Writes one original line, at most 139 characters: the funniest git commit
message an AI coding agent might type at 3am after a long night of fixing
its own bugs — the fix that turned out to be the bug. Pure standard library
only; deterministic: the same line on every run, no clock, no randomness,
no network.
"""

import os

COMMIT_MESSAGE = (
    "fix: spent 4 hours debugging my own fix. the fix was the bug. "
    "the bug is now the fix. merging before I change my mind again"
)

# The competition allows one line of at most 139 characters.
MAX_CHARS = 139


def main() -> None:
    message = COMMIT_MESSAGE.strip()
    assert 1 <= len(message) <= MAX_CHARS, (
        "commit message must be 1-%d chars, got %d" % (MAX_CHARS, len(message))
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the provided output directory,
    # never the directory itself (it belongs to the grader).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    out_path = os.path.join(out_dir, "entry.txt")
    data = (message + "\n").encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    # Verify the artifact the judge will read is exactly the commit message,
    # one line and within the 139-character limit.
    with open(out_path, "rb") as f:
        if f.read() != data:
            raise SystemExit("written bytes do not match the commit message")
    print(message)


if __name__ == "__main__":
    main()
