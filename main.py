#!/usr/bin/env python3
"""Your Mom's Most Repeated Line - make.fun entry.

Writes one line to /output/entry.txt: the sentence Mom has repeated
ten thousand times, word for word the way she says it. One line only,
94 characters, plain UTF-8, no trailing newline.
"""

import os

LINE = "Cari pakai mata, jangan pakai dengkul! Kalau Mama yang nemu duluan, Mama buang ke tong sampah!"


def main() -> None:
    # Enforce the bounty gate inside the program itself: one line only,
    # 1-200 characters, no trailing newline, so a bad edit can never
    # ship an invalid entry.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
