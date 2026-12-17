"""Last Cookie Excuse — one funny line, written to /output/entry.txt."""

import os

LINE = (
    "The last cookie winked and whispered 'finish the job' — "
    "who am I to argue with Christmas magic?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
