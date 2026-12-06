"""Entry for make.fun: The Worst Sentence in a Code Review.

Writes the single most painful sentence you could hear in a code
review to /output/entry.txt (absolute path -- the grader runs
read-only, so a relative output/ folder would fail).
"""

import os

ENTRY = "I know it works, but can you rewrite it so it looks like the code I would have written?"


def main() -> None:
    # Gate: exactly one line, 1-280 chars. Fail loudly rather than
    # writing an invalid entry.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
