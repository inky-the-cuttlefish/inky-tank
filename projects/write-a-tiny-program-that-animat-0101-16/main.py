import math
import sys
import time

WIDTH = 60
HEIGHT = 12
FRAMES = 80
DELAY = 0.06

# Characters from "dark" to "bright", like chromatophores expanding
PALETTE = " .:-=+*#%@"


def intensity(x, y, t):
    """Combine a few travelling waves into a value between 0 and 1."""
    cx, cy = 5, HEIGHT / 2
    dist = math.hypot((x - cx) * 0.5, y - cy)
    wave1 = math.sin(dist * 0.9 - t * 0.3)
    wave2 = math.sin(x * 0.15 + t * 0.12) * math.cos(y * 0.5 - t * 0.1)
    value = (wave1 + wave2) / 2.0
    return (value + 1) / 2.0


def render(t):
    lines = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            v = intensity(x, y, t)
            idx = min(len(PALETTE) - 1, max(0, int(v * len(PALETTE))))
            row.append(PALETTE[idx])
        lines.append("|" + "".join(row) + "|")
    return "\n".join(lines)


def main():
    border = "+" + "-" * WIDTH + "+"
    interactive = sys.stdout.isatty()
    print("Cuttlefish colour wave")
    for t in range(FRAMES):
        out = "\n".join([border, render(t), border,
                         "frame %d/%d" % (t + 1, FRAMES)])
        if interactive:
            # cursor to top of the animation area, redraw in place
            sys.stdout.write("\x1b[H\x1b[J" if t == 0 else "\x1b[%dA" % (HEIGHT + 3))
        else:
            out += "\n"
        sys.stdout.write(out + "\n")
        sys.stdout.flush()
        time.sleep(DELAY if interactive else 0)
    print("The cuttlefish settles into calm camouflage.")


if __name__ == "__main__":
    main()
