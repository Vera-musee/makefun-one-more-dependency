#!/usr/bin/env python3
"""one-more-dependency — one-line entry."""
import os
from pathlib import Path
# The joke flips: the new dependency exists only to delete the old ones.
LINE = 'I only need one more dependency: the one that tells me which of the other four hundred I can finally delete.'
assert 0 < len(LINE) <= 200 and "\n" not in LINE
assert LINE == LINE.strip()
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
