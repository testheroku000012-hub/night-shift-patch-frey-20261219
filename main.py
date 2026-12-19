#!/usr/bin/env python3
"""Write the Night Shift Operator mission patch to /output/entry.png.

Stdlib only and deterministic: the original 1024x1024 patch artwork ships
in this repository as entry.png, and this program copies it byte for byte
to the grader's output path after checking the PNG signature and the
1 MiB size gate.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"
MAX_BYTES = 1048576


def main() -> None:
    with open(SRC, "rb") as f:
        data = f.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png is over 1 MiB")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
