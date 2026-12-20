# SPDX-License-Identifier: MIT
"""One line from a houseplant that has given up."""

from pathlib import Path

LINE = (
    "Three vacations, a radiator, and your 'weekly' watering later, I am not "
    "wilting anymore; I am resigning, effective immediately."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        local = Path("output/entry.txt")
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
