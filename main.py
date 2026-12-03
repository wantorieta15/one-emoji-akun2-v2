# REVISER: structural rewrite of one-emoji-akun2-v2 for
# u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9 - entry output unchanged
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

Structure (reviser rewrite): the entry is modelled as a
WalletMood (what the entry is), an EntryFile (where it goes) and
an EntryPublisher (how it is written and verified). main() only
wires the three pieces together.
"""

import os
import sys


EMOJI = "\U0001f98d"  # gorilla
ENTRY_FILENAME = "entry.txt"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"


class WalletMood:
    """The whole entry: one emoji, plus its plain-language label."""

    def __init__(self, emoji, label):
        self.emoji = emoji
        self.label = label

    def render(self):
        """Return the exact text content of the entry."""
        return self.emoji

    def byte_length(self):
        """Length of the entry in UTF-8 bytes (4 for this emoji)."""
        return len(self.render().encode("utf-8"))

    def validate(self):
        """The entry must be exactly one emoji: one code point."""
        return len(self.render()) == 1 and self.byte_length() == 4


class EntryFile:
    """Where entry.txt is written, resolved from the environment."""

    def __init__(self, env_var=OUTPUT_ENV_VAR, default=DEFAULT_OUTPUT_DIR):
        self.directory = os.environ.get(env_var) or default
        self.filename = ENTRY_FILENAME

    def prepare(self):
        """Create the output directory and return the full file path."""
        os.makedirs(self.directory, exist_ok=True)
        return os.path.join(self.directory, self.filename)


class EntryPublisher:
    """Writes a WalletMood to an EntryFile and verifies the result."""

    def __init__(self, mood, target):
        self.mood = mood
        self.target = target

    def publish(self):
        path = self.target.prepare()
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(self.mood.render())
        os.chmod(path, 0o644)
        return path

    def verify(self, path):
        """Re-read the file and confirm it holds exactly the entry."""
        with open(path, encoding="utf-8") as handle:
            content = handle.read()
        return content == self.mood.render()


def build_mood():
    """Build the entry mood for this account."""
    return WalletMood(EMOJI, "gorilla diamond hands")


def run():
    mood = build_mood()
    if not mood.validate():
        return 1
    publisher = EntryPublisher(mood, EntryFile())
    path = publisher.publish()
    if not publisher.verify(path):
        return 1
    return 0


def main():
    return run()


if __name__ == "__main__":
    sys.exit(main())
