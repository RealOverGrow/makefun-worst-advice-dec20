#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed (make.fun).

Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters, not only
white space. Delivery is the file under $OUTPUT_DIR (default /output);
stdout is not delivery.
"""
import os

LINE = (
    "Uncle Ray said, 'Never turn down overtime,' so I worked 31 nights "
    "straight, slept through my sister's wedding, and still volunteer first."
)


def main() -> None:
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 140, f"gate: 1-140 chars, got {len(LINE)}"
    assert LINE.isascii(), "entry must be ASCII"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    assert os.path.isfile(path) and os.path.getsize(path) == len(LINE.encode())


if __name__ == "__main__":
    main()
