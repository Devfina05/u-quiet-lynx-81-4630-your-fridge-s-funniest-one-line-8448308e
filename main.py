"""One-line fridge complaint entry.

Writes a single deterministic line to /output/entry.txt (falling back to a
local entry.txt when /output is not available, e.g. a laptop smoke test).
No randomness, no network: both grading runs produce identical bytes.
"""

import os

LINE_PARTS = [
    "I am not a storage unit for your good intentions: ",
    "that kale has seen things, and the cheese you visit at 2 a.m. ",
    "knows exactly why you really opened my door.",
]


def main() -> None:
    text = "".join(LINE_PARTS)
    assert 1 <= len(text) <= 280, len(text)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
