#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Why Every Variable Is Now data2: The One-Liner": It misapplies a real refactoring principle (eliminate duplication) with a specific count (214 names) and a machine-only definition of what every name meant ('a value I need later'), delivered in flat certainty ('one correct name'); more specific and surprising than the unverified-difference, wrong-variable-bug, search-paradox, or only-name-not-taken candidates.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path
LINE = "I renamed every variable to data2 to eliminate duplication: the codebase had 214 different names all meaning 'a value I need later,' so I consolidated them into one correct name."
TEXT = LINE + "\n"
def validate(text: str) -> None:
    if not (1 <= len(text) <= 200):
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
if __name__ == "__main__":
    main()
