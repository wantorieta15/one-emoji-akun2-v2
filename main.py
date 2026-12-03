"""One Emoji for Your Wallet Today - Akun 2 v2 (@wantorieta15).

Entry: a single gorilla emoji.

Why this one: the wallet is not crying, not empty, not dead - it is
APING IN and holding. The gorilla is the trader's totem for diamond
hands: ape together strong, never sell, hold through every red
candle. One face says the whole mood - stubborn, fearless, still
holding - and every trader reads it instantly, no words needed.
It replaces the v1 pinching hand with a hold story instead of a
small-balance joke.

The program writes exactly one emoji and nothing else to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
No trailing newline, no extra characters: the judge compares the
file byte for byte, so the output must be the emoji alone.
"""

import os
import sys

EMOJI = "\U0001f98d"  # gorilla
ENTRY_FILENAME = "entry.txt"


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, ENTRY_FILENAME)


def main():
    if len(EMOJI) != 1:
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EMOJI)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != EMOJI:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
