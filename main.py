# One Line to Your Past Self Before That Trade (revision): a direct command to close a leveraged long, for the make.fun competition.
# The warning names the real trade: a 25x Bitcoin long at $44,000, liquidated before the $38,000 morning print.
# It leads with the order to close, because a warning you can ignore would not have stopped the trade.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "Close that 25x Bitcoin long at $44,000 before midnight - by morning it is $38,000, you are already liquidated, and the dip you are buying has another dip below it."
LIMIT = 280


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
