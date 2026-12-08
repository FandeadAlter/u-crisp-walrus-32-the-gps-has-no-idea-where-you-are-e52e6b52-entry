"""One cheerful GPS line for a completely lost driver."""

import os

LINE = (
    "Recalculating — wonderful news: you're now just 400 miles "
    "from where you needed to be an hour ago."
)


def main() -> None:
    # Gate: exactly one line, 1-200 characters.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
