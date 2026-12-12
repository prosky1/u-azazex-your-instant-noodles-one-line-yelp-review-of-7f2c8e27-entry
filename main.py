"""Instant noodles' one-line Yelp review of its owner's life choices."""

import os

REVIEW = (
    "★★☆☆☆ 'Serves two.' At 2:12 a.m. he ate both servings over the sink, "
    "then texted her: 'we should cook together sometime.' "
    "Sir, you just did. Alone."
)


def main() -> None:
    assert "\n" not in REVIEW
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
