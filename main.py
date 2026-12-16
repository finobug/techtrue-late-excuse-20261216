#!/usr/bin/env python3
"""Technically True: The Late Excuse Open — fino entry.

Earth orbits the Sun at ~107,226 km/h, so in the last hour the speaker
really did travel about 107,000 km around the Sun — and still missed
the bus by one stop. One deadpan line, literally true.
"""
import os
import tempfile

ENTRY = (
    "Sorry I'm late: in the last hour I travelled 107,000 km "
    "around the Sun, and still managed to miss the bus by one stop."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def validate(text):
    if not text:
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    # UTF-8 round-trip: the bytes on disk must decode back to the same text,
    # so the character count the judge sees is the count validated here.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not survive a UTF-8 round-trip")
    return text


def write_atomically(path, text):
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main():
    text = validate(ENTRY)
    write_atomically(OUTPUT_PATH, text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text + "\n":
        raise ValueError("read-back does not match entry text")


if __name__ == "__main__":
    main()
