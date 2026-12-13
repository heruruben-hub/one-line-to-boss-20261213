# SPDX-License-Identifier: MIT
"""One Line to Your Boss You'd Never Send.

Writes a single honest, funny line to /output/entry.txt
(falling back to /tmp/entry.txt when /output is unavailable).
"""

import os

ENTRY = (
    "Boss, your 2:13am 'are you awake?' text taught me my salary "
    "buys my hours, but apparently my dreams are in the free trial."
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Enforce the competition gate: 1-200 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to /tmp/entry.txt locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-test"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return "/tmp/entry.txt"


def main() -> None:
    line = validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
