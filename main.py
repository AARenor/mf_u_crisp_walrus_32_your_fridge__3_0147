"""Write the fridge-light line for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "Cold lasagna, corner piece, 3:07. He stood in my light reading the date like a letter. I am still holding the date. Breakfast will say it was the cat."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    out_dir = Path(configured)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
