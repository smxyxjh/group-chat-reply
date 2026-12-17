"""Write the group-chat-ending reply to /output/entry.txt."""

import os

LINE = (
    "Ruling: we are all wrong, dinner is at seven, "
    "and whoever replies next does the dishes."
)


def main() -> None:
    assert 1 <= len(LINE.split()) <= 25, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
