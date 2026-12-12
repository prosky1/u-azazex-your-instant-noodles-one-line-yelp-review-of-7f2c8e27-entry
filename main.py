"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

A single pack of instant noodles, boiled once too often at 2am,
leaves its one-line Yelp review of the person who keeps eating it.
The program writes that line to /output/entry.txt for the judge.
"""

import os

# The review, spoken from inside the packet. One line, star rating
# folded into the complaint, detail from that particular night:
# the third packet this week, the unwashed mug, the assignment
# due at nine. It lands on a turn, not a whine.
REVIEW = (
    "1 star. Third packet this week, boiled at 2:07 a.m. in the mug "
    "you still haven't washed, for an assignment due at 9 you "
    "haven't opened. I was dinner; now I'm evidence."
)

OUTPUT_PATH = "/output/entry.txt"

# The gate: UTF-8 text of 1 to 199 characters, not only white space.
# The brief asks for one line, so no newline may sneak in either.
MAX_CHARACTERS = 199


def check_review(text: str) -> str:
    """Return the review unchanged, or fail loudly before writing.

    A silent bad write would score Valid 0 and never reach the
    judge; an assertion here keeps any future edit honest.
    """
    assert text.strip(), "review must not be blank"
    assert "\n" not in text and "\r" not in text, "review is one line"
    assert len(text) <= MAX_CHARACTERS, (
        f"review is {len(text)} characters, cap is {MAX_CHARACTERS}"
    )
    return text


def main() -> None:
    review = check_review(REVIEW)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(review)


if __name__ == "__main__":
    main()
