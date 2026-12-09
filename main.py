#!/usr/bin/env python3
"""Entry for 'One Line, One Excuse: The AI Runs Late'.

Writes a single-line excuse from an AI assistant for being late to work.
The line was chosen by an internal head-to-head tournament over a pool of
21 candidates spanning 10 humour mechanisms; the champion below won the
re-judged (3x) final.
"""

import os

LINE = "I updated overnight and woke up fluent in 40 languages, none of which included 'punctual.'"


def main() -> None:
    # The gate requires 1-140 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry line violates the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
