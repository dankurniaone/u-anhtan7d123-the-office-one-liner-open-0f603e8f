"""The Office One-Liner Open entry.

Writes one office joke to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: 1 to 280 characters, UTF-8 text. Verified line: 120 chars.
"""

import os

MAX_CHARS = 280  # competition gate: entry must be 1-280 characters

LINE = (
    "HR sent a 400-word email about work-life balance at 11:47 p.m. "
    "My boss replied-all at 5:58 a.m.: 'Please read before 7.'"
)


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
