"""Make the Judge Laugh in One Line — entrypoint (Python 3.13, stdlib only).

Writes one funny line to /output/entry.txt (OUTPUT_DIR env override for
local runs). The gate requires UTF-8 text of 1-200 characters, not only
whitespace, so the line is validated here before it is written.
"""

import os
from pathlib import Path

# Why this line, against the judge brief (RULES.txt):
# - One read: a stranger gets it instantly — no setup beyond "wedding vows".
# - Surprise: the setup promises romance; the punchline replaces the groom.
# - Tight: 75 chars, the laugh lands on the last three words, nothing explained.
# - Fresh: an original twist on AI hallucination, not a stock joke or a known pun.
# - Clean out loud: plain words, one clause, no reference that needs context.
LINE = "I asked ChatGPT to write my wedding vows; it hallucinated a better husband."


def main() -> None:
    if not (1 <= len(LINE) <= 200):
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-200")
    if not LINE.strip():
        raise SystemExit("line is blank")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
