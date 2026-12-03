#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

The image bytes are stored beside this file as entry.png.b64.
This program uses no network access.
"""

import base64
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEST = Path("/output/entry.png")


def main():
    text = (HERE / "entry.png.b64").read_text(encoding="ascii").strip()
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes(base64.b64decode(text))


if __name__ == "__main__":
    main()
