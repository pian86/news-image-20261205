#!/usr/bin/env python3
"""Entrypoint for the news-image-20261205 submission.

The grading sandbox installs nothing, so this program uses only the
Python standard library. It copies the pre-rendered infographic
``entry.png`` (drawn beforehand by ``draw.py`` and committed in this
repository) to ``/output/entry.png``. No network, no third-party
packages, fully deterministic: every run writes the identical bytes.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(SRC, "rb") as src:
        data = src.read()
    with open(DST, "wb") as dst:
        dst.write(data)
    print("wrote %s (%d bytes)" % (DST, len(data)))


if __name__ == "__main__":
    main()
