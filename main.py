"""Write the two-hours-late excuse text to the grader's output file."""

import os
from pathlib import Path

ENTRY = (
    "Sorry — alarm rang, sleep-me negotiated a two-hour extension "
    "without asking me. I'm heading in now and will make up the time."
)


def main() -> None:
    # Gate: 1 to 180 UTF-8 characters; the brief keeps it under 25 words.
    assert 1 <= len(ENTRY) <= 180
    assert len(ENTRY.split()) < 25
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
