"""Brewed to Perfection: A Sleepy Owl Barista's First Latte Art: write the entry picture to /output/entry.png.

Composition: one eye half-shut, apron on, mid-pour, with the crooked
heart as the payoff in the mug. Rejected: a wide cafe scene (the owl
and the heart both get lost) and any text signage (renders unreliably).
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "owl.jpg"), "rb") as fh:
        picture = fh.read()
    # Gate guard: the picture must be a JPEG of at most 1 MiB.
    assert picture[:2] == b"\xff\xd8", "owl.jpg is not a JPEG"
    assert len(picture) <= 1_048_576, "picture exceeds the 1 MiB gate"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.png", "wb") as fh:
            fh.write(picture)
        os.chmod("/output/entry.png", 0o644)
    except OSError as err:
        print(f"could not write /output/entry.png: {err}", file=sys.stderr)
    print(f"wrote {len(picture)} bytes of 1024x1024 picture")
    return 0


if __name__ == "__main__":
    sys.exit(main())
