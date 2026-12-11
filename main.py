"""Phone Dies at 1%: One-Line Joke Contest — entry program."""
import os

LINE = "1% left, so I typed 'love you' to Mum, deleted it for the train-ticket QR, and died owing her both."


def get_line():
    # One idea, number first: the last percent forces a choice between
    # the goodbye text and the ticket QR, and the phone dies owing both.
    # No padding before the punchline. Gate: 1-140 characters.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    return LINE


def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
