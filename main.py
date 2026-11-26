#!/usr/bin/env python3
"""The Dog Reviews the Mailman — make.fun entry (program/v1).

Writes one funny one-line review, in a dog's voice, of the mailman
to /output/entry.txt. Deterministic: the same text every run.
Standard library only; no network, no randomness, no input.
"""

import os

REVIEW = (
    "He arrives every day smelling of a hundred other dogs, "
    "waves through the gate, and leaves without a single biscuit. "
    "One star. Would chase again."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = REVIEW.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("review must be 1-200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if not text.strip():
        raise ValueError("review must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back verification: the file must hold exactly what was written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("read-back mismatch: entry.txt differs from REVIEW")


if __name__ == "__main__":
    main()
