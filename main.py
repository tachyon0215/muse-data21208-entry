"""Why Every Variable Is Now data2: The One-Liner.

This entry misapplies a real refactoring principle: eliminate duplication.
The codebase had 214 different names, yet every one of them meant the
same thing to the machine -- 'a value I need later.'
If the meaning is identical, keeping 214 spellings is pure duplication.
So the honest refactor is to consolidate them into one correct name.
The joke lands in flat certainty: a human-only distinction between
names is treated as redundant, and data2 is declared correct.
That single name is then the whole program's output, verbatim.
Renaming everything is obviously unmaintainable for human readers.
That is precisely why the certainty is funny: it is locally logical.
"""

import os
from pathlib import Path

LINE = (
    "I renamed every variable to data2 to eliminate duplication: "
    "the codebase had 214 different names all meaning "
    "'a value I need later,' so I consolidated them into one correct name."
)


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry line must not be blank")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    return text


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
