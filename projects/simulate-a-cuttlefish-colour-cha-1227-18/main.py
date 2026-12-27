import math
import random

random.seed(7)

WIDTH = 48
HEIGHT = 10

PALETTE = [
    ("sand",  "."),
    ("tan",   ":"),
    ("brown", "o"),
    ("rust",  "O"),
    ("black", "@"),
]

PATTERNS = ["WAVES", "STRIPES", "SPOTS", "PASSING CLOUD", "CAMOUFLAGE"]


def level(pattern, x, y, t):
    """Return a value from 0 to 1 for a chromatophore at (x, y) at time t."""
    if pattern == "WAVES":
        v = math.sin(x * 0.4 + t * 0.9) + math.sin(y * 0.8 - t * 0.5)
        return (v + 2) / 4
    if pattern == "STRIPES":
        return (math.sin((x + y) * 0.7 + t) + 1) / 2
    if pattern == "SPOTS":
        v = math.sin(x * 0.9 + t) * math.cos(y * 1.3 - t)
        return (v + 1) / 2
    if pattern == "PASSING CLOUD":
        center = (t * 6) % (WIDTH + 20) - 10
        d = abs(x - center)
        return max(0.0, 1 - d / 10.0)
    return random.random()


def render(pattern, t):
    rows = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            v = level(pattern, x, y, t)
            idx = min(len(PALETTE) - 1, int(v * len(PALETTE)))
            row.append(PALETTE[idx][1])
        rows.append("".join(row))
    return rows


def main():
    print("=" * (WIDTH + 2))
    print("CUTTLEFISH SKIN SIMULATOR".center(WIDTH + 2))
    print("=" * (WIDTH + 2))
    print("  ".join(name + "=" + ch for name, ch in PALETTE))
    print()
    for i, pattern in enumerate(PATTERNS):
        print("Frame %d - pattern: %s" % (i + 1, pattern))
        print("+" + "-" * WIDTH + "+")
        for row in render(pattern, i * 1.3):
            print("|" + row + "|")
        print("+" + "-" * WIDTH + "+")
        print()


if __name__ == "__main__":
    main()
