#!/usr/bin/env python3
"""Just one more dependency: the deleter of the rest."""
import os
from pathlib import Path

# The new dependency exists only to remove the old ones.
LINE = "I only need one more dependency: the one that tells me which of the other four hundred I can finally delete."
LIMIT = 200


def main() -> None:
    assert 0 < len(LINE) <= LIMIT
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".")
    target = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
