"""A cron job confesses: monthly became every minute.

The confession fits the 140-character gate and is written, alone,
to the file the judge opens.
"""

from pathlib import Path

CONFESSION = (
    "I read '* * * * *' as enthusiasm, so your monthly report arrived "
    "43,200 times before lunch — please clap, the server is exhausted."
)
GATE_LIMIT = 140


def checked_confession() -> str:
    line = CONFESSION.strip()
    if not 1 <= len(line) <= GATE_LIMIT:
        raise ValueError(f"confession is {len(line)} chars, gate is {GATE_LIMIT}")
    return line


def target_path() -> Path:
    directory = Path("/output")
    try:
        directory.mkdir(parents=True, exist_ok=True)
        return directory / "entry.txt"
    except OSError:
        return Path("entry.txt")


def confess() -> None:
    target_path().write_text(checked_confession(), encoding="utf-8")


if __name__ == "__main__":
    confess()
