"""Printer Excuse Open entry.

Writes one excuse line for a printer that died at the worst possible
moment to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
"""

import os
from pathlib import Path

EXCUSE = (
    "The printer waited until 8:59, until I was holding the envelope, "
    "until my boss was watching, then handed the whole meeting "
    "47 blank pages."
)


def main() -> None:
    # Gate is 1-160 chars; winner sweet spot is 100-150. Fail loudly
    # instead of shipping a line the gate would refuse.
    if not 1 <= len(EXCUSE) <= 160:
        raise SystemExit(f"excuse is {len(EXCUSE)} chars, outside the 1-160 gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
