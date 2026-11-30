"""Pets Complain: One Line, One Laugh.

Writes a single one-line pet complaint to /output/entry.txt.
Stdlib only, deterministic, no network.
"""

import os

LINE = "I sit on his laptop during every meeting. He calls it sabotage. I call it quality control."


def main() -> None:
    # Gate self-check: 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts characters and the tie-break
    # counts bytes, so the file is exactly the complaint line, nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
