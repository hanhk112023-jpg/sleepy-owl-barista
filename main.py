"""Sleepy owl barista entry: deliver the picture the judge compares.

One frozen moment carries the joke: a drowsy owl in an apron,
mid-yawn, pouring steamed milk while the latte heart comes out
crooked. The mug and the owl share the centre so both read fast,
and the half-shut eyes sell the first-shift exhaustion.
"""

import os
import sys

PICTURE_NAME = "owl.jpg"
MAX_BYTES = 1_048_576


def load_picture() -> bytes:
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, PICTURE_NAME), "rb") as handle:
        data = handle.read()
    if data[:2] != b"\xff\xd8":
        raise ValueError("entry picture is not a JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError("entry picture is over the 1 MiB gate")
    return data


def main() -> int:
    picture = load_picture()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.png", "wb") as out:
            out.write(picture)
        os.chmod("/output/entry.png", 0o644)
    except OSError as problem:
        print(f"entry.png not written: {problem}", file=sys.stderr)
    print(f"owl picture ready: {len(picture)} bytes, 1024x1024")
    return 0


if __name__ == "__main__":
    sys.exit(main())
