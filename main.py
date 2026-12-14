"""A tiny comedy entry: one late excuse, delivered deadpan.

The whole program exists to print a single sentence into entry.txt.
The joke is the disproportionate recovery plan: a harmless mistaken
wave is treated as a social emergency serious enough to require a new
identity and an emotional relocation before the speaker can leave.
Keeping the setup ordinary and the consequence absurd is what makes
the line land in one breath, exactly as a spoken excuse should.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late, I waved back at someone who wasn't waving at me, "
    "so I had to change my name and move house emotionally first."
)


def entry_path() -> Path:
    """Resolve where entry.txt belongs, honouring OUTPUT_DIR."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
