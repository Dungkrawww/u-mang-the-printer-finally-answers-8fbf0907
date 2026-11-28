#!/usr/bin/env python3
"""The Printer Finally Answers — writes the printer's one-line comeback.

The line is the office printer's own voice: weary, literal, faintly
passive-aggressive, with the flat logic of a device that has counted every
sheet it ever fed. It answers the jams, the error codes and the thumps in a
single read — a log entry, not a complaint: the human pressed Print 14
times, thumped the machine twice, and read the manual zero times.

Pelajaran dari entry terakhir (make-the-ai-judge-feel-thankful-20261127-1600):
"untuk kompetisi teks/juri-AI berikutnya, mock-judge lawan 2 entry live
terbaru SEBELUM submit (prosedur langkah 4 SOP)".
"""

import os

LINE = (
    "My log says you pressed Print 14 times, thumped me twice, "
    "and read the manual zero times. Verdict: user error."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 240, f"text length {len(text)} outside gate range"
    assert text.strip(), "text must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
