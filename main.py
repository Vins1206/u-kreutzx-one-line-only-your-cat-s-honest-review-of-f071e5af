#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to /output/entry.txt.
Pure stdlib and deterministic: two runs produce identical bytes.
"""

import os

REVIEW = (
    "One star: dinner was late and my door was shut, so the 3am zoomies "
    "weren't chaos — they were your performance review."
)


def main() -> None:
    # Gate self-check: one line of 1-120 characters, never just whitespace.
    assert 1 <= len(REVIEW) <= 120, "review must fit the 120-character gate"
    assert "\n" not in REVIEW and REVIEW.strip(), "review must be one real line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
