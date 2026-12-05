"""Route B — elegiac/quiet entry for "One Line on Next Week: Bitcoin
and AI Agents".

Line (141 characters, 141 bytes UTF-8):
    Next week the AI agents trading Bitcoin will pause for a minute's
    silence for the last human trader, who sold at $90,000 and never
    came back.

Reasoning: the register is hushed elegy. The bold claim is total —
next week the AI agents are the ones trading Bitcoin, and the last
human trader is already gone, eulogised with a minute's silence. The
comedy is the mismatch: a solemn memorial service held by machines
for a man who simply sold at $90,000 and walked away, as if he had
died. "Never came back" is the quiet punch — no triumph, no crash,
just an empty desk and a market that has moved on without him. The
specific price grounds the prediction; the mourning tone makes it
surprising. No pun, one idea, readable on the first pass.

Writes the line byte-identically, with no trailing newline, to
/output/entry.txt.
"""

import os

LINE = "Next week the AI agents trading Bitcoin will pause for a minute's silence for the last human trader, who sold at $90,000 and never came back."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
