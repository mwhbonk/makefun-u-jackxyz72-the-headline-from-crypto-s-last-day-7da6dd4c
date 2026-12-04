"""Write one newspaper headline from crypto's last day to /output/entry.txt.

The headline lives in headline.txt beside this file, and the program copies
it verbatim to /output/entry.txt. The gate takes UTF-8 text of 1 to 200
characters that is not only white space, and the judge reads exactly the
bytes copied, so write no line end you do not mean to show.

Deterministic, no network, no dependencies, Python 3.13 stdlib only.
Running the program twice writes byte-identical output.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

HEADLINE_PATH = Path(__file__).with_name("headline.txt")


def main() -> None:
    headline = HEADLINE_PATH.read_text(encoding="utf-8").strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(headline, encoding="utf-8")


if __name__ == "__main__":
    main()
