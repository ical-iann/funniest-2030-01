"""Write a one-line prediction for 2030 to /output/entry.txt."""

import os

ENTRY = (
    "By 2030, every family group chat will have one member nobody "
    "recognizes but everyone politely assumes is an aunt, and she'll "
    "still get birthday wishes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
