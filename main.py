#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line: the text a cheerful, faintly smug alarm clock
would send its owner at 5 A.M.
"""

from pathlib import Path

# The joke: the clock has already gossiped with the coffee maker, so
# crawling back into bed is no longer a private choice.
LINE = (
    "Good morning! It's 5 A.M. I told the coffee maker you're up, "
    "so going back to sleep makes you a liar to two appliances."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".")
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
