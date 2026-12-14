"""Entry for make.fun bounty: One Line to Your Boss You'd Never Send.

Writes the one-line entry text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output).
"""

import os
from pathlib import Path

OPENING = "Per your 11:48 p.m. 'quick question,' attached are my resignation, "
ATTACHMENTS = "my sleep schedule, and the notes you renamed final_v7_REAL; "
CLOSING = "please tell me which one was urgent."
ENTRY_TEXT = OPENING + ATTACHMENTS + CLOSING


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
