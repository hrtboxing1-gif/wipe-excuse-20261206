#!/usr/bin/env python3
"""make.fun entry: "The Excuse You Blurt Out After Wiping Production"
(u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae).

Writes the one-line excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3, standard library only.
No network. The line is at most 140 characters per the bounty gate.
"""
import os
from pathlib import Path

ENTRY = "Good news: the migration worked. Bad news: it worked on production."

# The bounty gate rejects an entry that is empty or over 140 characters,
# so refuse to write one instead of shipping a bad file.
if not ENTRY or len(ENTRY) > 140:
    raise SystemExit(f"entry is {len(ENTRY)} chars; limit is 140")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(ENTRY, encoding="utf-8")

# Self-check: the bytes just written must match the entry.txt shipped in
# this repository, so the program and the recorded entry can never drift.
recorded = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
if recorded != ENTRY:
    raise SystemExit("entry.txt in repo does not match ENTRY")
print(f"Wrote {len(ENTRY)} chars to {out_path}")
