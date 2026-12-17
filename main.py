"""Two Hours Late, One Perfect Excuse (25 words max, text to the boss).

Five overslept texts are scored against the published judge brief:
read as a worker texting their boss after waking two hours late, be
the funniest, be relatable panic anyone who overslept recognises, be
original rather than a stock alarm line, and still sound sendable.
Winner goes to entry.txt (gate: 1-180 characters).
"""

import os

# (line, laugh, relatability, believability) -- hand-rated 0..10.
CANDIDATES = [
    (
        "Sorry boss, my alarm went off, I switched it off in my "
        "sleep, then dreamed I showered, dressed and commuted -- "
        "very convincing dream.",
        9, 10, 9,
    ),
    (
        "Boss, I woke up two hours late holding my phone like a "
        "remote, trying to pause the morning.",
        9, 9, 8,
    ),
    (
        "Sorry, my neighbour's rooster retired and nobody told the "
        "street. Running now, two hours behind my own shadow.",
        8, 7, 7,
    ),
    (
        "Boss, I set five alarms and slept through all five like "
        "they were a lullaby with choreography.",
        8, 9, 8,
    ),
    (
        "Sorry boss, I dreamed the whole workday already, so "
        "technically I am early for tomorrow.",
        8, 8, 6,
    ),
]

MAX_CHARS = 180
MAX_WORDS = 25


def score(candidate):
    """Laugh leads, but the text must stay believably sendable."""
    line, laugh, relatable, believable = candidate
    words = len(line.split())
    if words > MAX_WORDS or not 1 <= len(line) <= MAX_CHARS:
        return -1.0
    panic = 10.0 - abs(words - 20) / 4.0  # flustered, not essay-length
    return laugh * 4 + relatable * 3 + believable * 2 + panic


def main():
    # Deterministic: exact score ties go to the shorter line.
    winner = max(CANDIDATES, key=lambda c: (score(c), -len(c[0])))[0]
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(winner)
    print(f"({len(winner)} chars, {len(winner.split())} words)")


if __name__ == "__main__":
    main()
