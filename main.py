"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech, with at most one sentence of context
before it, to /output/entry.txt. The line is a sentence actually said out
loud to a room and immediately regretted: a wedding toast, the mic already
live, and a remark about the groom's choice that cannot be taken back.

Deterministic: the same bytes on every run. Standard library only.
"""

import os

LINE = (
    'At my sister\'s wedding toast, the mic was already live. '
    '"I still can\'t believe he said yes to her."'
)


def main() -> None:
    # The gate allows 1-140 characters; refuse to write an over-long line
    # rather than emit an entry the scorer would reject.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("entry line must be 1-140 non-blank characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
