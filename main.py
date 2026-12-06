"""One Line, One Excuse - make.fun bounty.

Prints exactly one funny sentence excusing a game studio delay.
If the grader provides an output directory, the same line is also
written to entry.txt there (the file the scorer reads) and to line.txt.
"""

import os
from pathlib import Path

LINE = "We delayed launch because the final boss kept beating our QA team 47-0, and HR said we can't ship a boss that bullies its own employees."
# LINE is one sentence, 136 characters, within the bounty's 200-character limit.


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
        Path(out_dir, "entry.txt").write_text(LINE + "\n", encoding="utf-8")
        Path(out_dir, "line.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
