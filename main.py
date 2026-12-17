#!/usr/bin/env python3
"""Write one sentence explaining a modern job to grandma."""

import os

LINE = (
    "Grandma, I'm an influencer: companies pay me to hold their soap "
    "up to my phone and pretend I just discovered washing."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(line: str) -> None:
    if not line or line != line.strip():
        raise ValueError("line must be non-empty without surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # One sentence: exactly one terminal punctuation mark, at the end.
    if line[-1] not in ".!?" or sum(line.count(mark) for mark in ".!?") != 1:
        raise ValueError("line must be a single sentence")
    if len(line.split()) > 25:
        raise ValueError("line exceeds 25 words")
    if len(line) > 200:
        raise ValueError("line exceeds 200 characters")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass  # best effort only; never chmod the output directory


if __name__ == "__main__":
    main()
