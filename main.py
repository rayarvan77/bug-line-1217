"""Write one self-incriminating bug-report subject line."""

import os

LINE = (
    "Navigation took me to my ex's house after I typed her address "
    "to prove I'd finally forgotten it"
)


def main() -> None:
    # Keep the artifact exactly one breath long and inside the gate.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
