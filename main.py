"""Explain a modern job to grandma in one sentence, 25 words or fewer."""
import os
from pathlib import Path

# Cloud engineer, translated into furniture: invisible shelves, other
# people's computers, and the three things grandma actually keeps online.
LINE = (
    "Grandma, I'm a cloud engineer: I rent invisible shelves in other "
    "people's computers so your photos and bingo app never fall off."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assert len(LINE.split()) <= 25 and len(LINE) <= 200, LINE
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
