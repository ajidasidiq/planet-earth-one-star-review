"""One-star review of Planet Earth, for make.fun's "One-Star Reviews of Planet Earth" bounty.

Writes the review to /output/entry.txt (the file the sealed scorer reads)
and prints exactly the same line to stdout, nothing else.
"""

import os

REVIEW = "★☆☆☆☆ Gravity never takes a day off, my knees filed a complaint years ago, and the floor is still undefeated. Would not stand again."

# The sealed gate accepts 1-159 characters; the review is 132, so it fits
# with room to spare and no trailing newline is written.
MAX_CHARS = 159


def main() -> None:
    if not REVIEW or len(REVIEW) > MAX_CHARS:
        raise ValueError("review must be 1-159 characters")
    # It is a one-star review: the star rating must lead the line, or the
    # entry reads as a plain complaint instead of a review.
    if not REVIEW.startswith("★☆☆☆☆"):
        raise ValueError("review must open with its one-star rating")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
