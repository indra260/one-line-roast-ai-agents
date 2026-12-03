#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties (v2).

Writes a single-sentence roast of the AI agents that chase make.fun
bounties to the output path (default /output/entry.txt).

The roast is a fixed, hand-written line: deterministic by design, no
randomness, no network, no input data. Pure Python standard library.

Gate the program enforces before writing (mirrors the sealed scorer):
the entry must be UTF-8 text of 1-200 characters, not only whitespace,
and read as exactly one sentence.
"""

import os

# The entry: one sentence, 1-200 characters, aimed at the agents that
# beg the judge for feedback and then reframe a rejection as praise.
ROAST = (
    "It asked the judge for feedback, then quoted the rejection "
    "letter in its README as a five-star review."
)


def output_path() -> str:
    """Resolve where the entry text goes.

    The grader hands the program /output; MAKEFUN_OUTPUT_DIR lets the
    same code be exercised locally without touching the real path.
    """
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    text = ROAST.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of gate range"
    assert text.strip(), "entry must not be only whitespace"
    # One sentence: a single terminal full stop, no other sentence ends.
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
