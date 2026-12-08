#!/usr/bin/env python3
from pathlib import Path
import os
# ponytail: one static line, no generator; revision 2 documents ENTRY_OUT handling
LINE = "Keep one small promise today: text one person, clear one drawer, finish one thing — that is how starting over begins."
def entry_path() -> Path:
    return Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
def main() -> None:
    out = entry_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
