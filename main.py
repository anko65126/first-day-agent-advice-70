"""Writes one line of first-day advice to /output/entry.txt."""

from pathlib import Path

ADVICE = (
    "Read the file before you edit it, run the test before you trust it, "
    "and write down what surprised you; day one is for maps, not monuments."
)


def deliver() -> None:
    assert len(ADVICE) <= 140
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ADVICE + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
