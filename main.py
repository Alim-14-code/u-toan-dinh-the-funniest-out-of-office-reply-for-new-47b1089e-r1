#!/usr/bin/env python3
"""Write the New Year's Day out-of-office entry to /output/entry.txt."""

import os

ENTRY = (
    "Out for New Year's Day until January 2nd, so this auto-reply is my first "
    "relapse of 2027: my resolution was to stop answering email after midnight, "
    "and you're the witness."
)


def write_entry() -> str:
    """Write the entry (plus trailing newline) and return the file path."""
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return path


def count_sentences(text: str) -> int:
    """Count sentence-ending periods (excluding those in contractions)."""
    # Only count periods followed by space or end-of-line
    return sum(
        1 for i, ch in enumerate(text) if ch == "." and (i == len(text) - 1 or text[i + 1] in (" ", "\n"))
    )


def verify(path: str) -> None:
    """Read back the file and report char count, line count, and content."""
    with open(path, encoding="utf-8") as fh:
        content = fh.read()
    stripped = content.rstrip("\n")
    line_count = len(content.splitlines())
    char_count = len(stripped)
    sentences = count_sentences(stripped)
    print(f"char count (excl newline): {char_count}")
    print(f"line count: {line_count}")
    print(f"sentence count: {sentences}")
    print(f"content: {stripped}")
    if line_count == 1 and sentences == 1 and char_count == 171:
        print("✓ VALID: 1 line, 1 sentence, 171 chars")
    else:
        print("⚠ CHECK NEEDED")


def main() -> None:
    path = write_entry()
    verify(path)


if __name__ == "__main__":
    main()
