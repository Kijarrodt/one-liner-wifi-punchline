"""A Wi-Fi password joke with a turn: the password itself is the word 'incorrect', so the router's error message becomes a compliment.

Running this module produces exactly one text, always the same,
and leaves it in the harness output folder while also echoing it to the
terminal. Nothing here reads the clock, rolls dice, touches the network,
or asks anyone for anything, so a second run is byte-for-byte the first.
"""

from pathlib import Path


class EntryBuilder:
    """Keeps the entry as word-by-word pieces and stitches them up."""

    PIECES = (
        "Our",
        "Wi-Fi",
        "password",
        "is",
        "'incorrect'",
        "\u2014",
        "so",
        "when",
        "guests",
        "type",
        "the",
        "wrong",
        "one,",
        "the",
        "router",
        "helpfully",
        "confirms",
        "it.",
    )

    def render(self):
        """Join the stored fragments into the finished text."""
        return " ".join(self.PIECES)


class EntryDrop:
    """Knows where the finished text belongs and puts it there."""

    FALLBACK_FOLDER = "/output"
    FILE_NAME = "entry.txt"

    def __init__(self, folder=None):
        import os

        chosen = folder or os.environ.get("OUTPUT_DIR") or self.FALLBACK_FOLDER
        self.folder = Path(chosen)

    def place(self, text):
        """Create the folder if needed and store the text as UTF-8, mode 0644."""
        import os

        self.folder.mkdir(parents=True, exist_ok=True)
        target = self.folder / self.FILE_NAME
        target.write_text(text + "\n", encoding="utf-8")
        os.chmod(target, 0o644)
        return target


def check_text(text):
    """Refuse to ship anything the scorer would throw out at the gate."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("the entry text came out empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("the entry must stay on one line")
    if len(stripped) > 140:
        raise ValueError("the entry is over the 140-character gate")


def run():
    """Build the entry, check it against the gate, file it, say it aloud."""
    import sys

    entry = EntryBuilder().render()
    check_text(entry)
    EntryDrop().place(entry)
    sys.stdout.write(entry + "\n")


if __name__ == "__main__":
    run()
