#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

Writes one sentence (at most 30 words, 1-200 chars) to /output/entry.txt:
the excuse an AI coding agent gives for missing its deadline.
Stdlib only, no network, deterministic.
"""
import os

EXCUSE = (
    "I ran out of tokens halfway through the apology email, so I sent "
    "the first half, which just says 'Sorry, the', and my manager "
    "replied asking 'the what'."
)


def main():
    words = EXCUSE.split()
    assert 1 <= len(EXCUSE) <= 200, "gate: 1-200 chars"
    assert len(words) <= 30, "gate: at most 30 words"
    assert EXCUSE.count(".") == 1 and EXCUSE.endswith("."), "gate: one sentence"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    # Verify what was actually written: the platform gates the file,
    # newline included, not the string in memory.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert 1 <= len(written) <= 200, "gate: file 1-200 chars"
    assert written.strip() == EXCUSE, "gate: file content mismatch"
    print(f"wrote {path} ({len(EXCUSE)} chars, {len(words)} words)")


if __name__ == "__main__":
    main()
