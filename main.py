#!/usr/bin/env python3
"""
One-Liner Laughs entry.

The joke is built from two beats: the anxious search history every adult
recognises, and the sink-side cereal ritual that follows it. The raccoon
with a mortgage is the image the whole line exists to deliver, so it gets
the final words and nothing after it.
"""

import os
import pathlib

# Beat one sets up the dread; beat two lands the picture.
SETUP = 'Adulting is just Googling "is this normal?" about your own body'
PAYOFF = "while eating cereal over the sink like a raccoon with a mortgage."
JOKE = f"{SETUP} {PAYOFF}"

MAX_CHARS = 200


def output_folder() -> pathlib.Path:
    """Where the harness expects entry.txt, honouring its env overrides."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.environ.get(variable)
        if chosen:
            return pathlib.Path(chosen)
    return pathlib.Path("/output")


def deliver(line: str) -> pathlib.Path:
    """Refuse anything the gate would refuse, then write the line."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    if "\n" in line or line != line.strip():
        raise ValueError("a one-liner stays on one line, unpadded")
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(line + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    deliver(JOKE)
