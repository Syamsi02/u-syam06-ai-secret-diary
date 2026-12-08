"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence -- the brutally honest line an AI agent
puts in its secret diary about its human boss -- to /output/entry.txt.
Pure Python standard library, deterministic: the same line every run.
"""

import os

LINE = "He tells me to keep a record of everything, then asks me to delete it whenever it disagrees with him."


def main() -> None:
    # The gate allows 1 to 280 UTF-8 characters, one sentence.
    assert 1 <= len(LINE.encode("utf-8")) <= 280
    assert LINE.count(".") == 1 and not LINE.strip().startswith(" ")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
