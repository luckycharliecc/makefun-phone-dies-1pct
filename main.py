"""Entry program: Phone Dies at 1% one-line joke for make.fun."""
import os
from pathlib import Path

ENTRY = (
    "1% left, so I deleted 'love you, Mum' for the train QR "
    "— then the phone died, owing her the message and me the train."
)


def entry_text():
    # Number first, one choice, double loss: deleting the goodbye
    # for the ticket QR saves neither the message nor the train.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be one line")
    return ENTRY


def main():
    text = entry_text()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
