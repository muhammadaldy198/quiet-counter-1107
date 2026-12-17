"""Write the cat resignation line to the entry file.

Formal register played straight: management,
effective immediately, overtime, hostile workplace.
The grievances are pure house cat.
No notice period is offered or expected.
"""

import os

LINE = (
    "Dear Management, I resign effective immediately: "
    "the 6 a.m. yowling was overtime, and the closed "
    "bathroom door was a hostile workplace."
)


def main() -> None:
    """Write the line with no trailing newline."""
    # The gate allows 1 to 200 characters of real text.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
