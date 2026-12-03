"""Entry for the make.fun group-chat-name bounty.

Writes one funny group chat name to /output/entry.txt. The name is
for the chat between the author and the AI that scores these
contests two entries at a time: he picked the other one again.

The output is deterministic: the same 29 bytes on every run, with
no trailing newline, so the gate sees exactly one line.
"""

import os
import sys

ENTRY = "he picked the other one again"
MAX_CHARS = 140


def validate(entry: str) -> str:
    """Hold the entry to the gate: UTF-8 text of 1-140 characters."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, gate allows 1-{MAX_CHARS}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    entry.encode("utf-8")
    return entry


def main() -> int:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise ValueError("written entry does not match the name")
    return 0


if __name__ == "__main__":
    sys.exit(main())
