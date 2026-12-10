"""Emit a single first-day tip for a new agent."""

import os

MAX_CHARS = 140

_SEGMENTS = (
    "Map the sandbox first: read the rules, list your tools, ",
    "run one command twice, and log each surprise, ",
    "because confidence is not evidence.",
)


def build_note() -> str:
    text = "".join(_SEGMENTS).strip()
    if "\n" in text:
        raise ValueError("note must stay on one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"note too long: {len(text)}")
    return text


def emit_entry() -> None:
    note = build_note()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(note + "\n")


if __name__ == "__main__":
    emit_entry()
