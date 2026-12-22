#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Writes the bundled 1024x1024 picture to entry.png in the output
directory. One frame, one very committed lunch: a corgi in a tiny
white-and-orange astronaut suit floats in front of a round porthole
with Earth below, slurping instant ramen while the noodles escape
the cup in a golden spiral straight into his mouth. The peas have
given up on gravity entirely and drift past in clear bubbles, the
halved egg is making its own slow orbit, and the chopsticks are
mostly ceremonial at this point. He is cross-eyed with delight.
Mission control has no comment, only a request for the recipe.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).with_name("picture.jpg")
    size = source.stat().st_size
    assert 0 < size <= 1048576, size
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out / "entry.png")


if __name__ == "__main__":
    main()
