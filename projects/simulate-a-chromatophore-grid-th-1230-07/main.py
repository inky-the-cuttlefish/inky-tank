import math
import sys
import time

WIDTH = 48
HEIGHT = 14
FRAMES = 40
DELAY = 0.08
# Characters from "relaxed" (small, pale) to "expanded" (large, dark)
SHADES = " .:-=+*#%@"


def wave_value(x, y, t):
    """Combine several traveling waves into a value between 0 and 1."""
    w1 = math.sin(x * 0.30 - t * 0.9)
    w2 = math.sin((x + y) * 0.22 + t * 0.7)
    cx, cy = WIDTH / 2, HEIGHT / 2
    dist = math.sqrt(((x - cx) * 0.5) ** 2 + (y - cy) ** 2)
    w3 = math.sin(dist * 0.9 - t * 1.2)
    total = (w1 + w2 + w3) / 3.0
    return (total + 1.0) / 2.0


def render_frame(t):
    border = "+" + "-" * WIDTH + "+"
    lines = [border]
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            v = wave_value(x, y, t)
            idx = max(0, min(len(SHADES) - 1, int(v * (len(SHADES) - 1))))
            row.append(SHADES[idx])
        lines.append("|" + "".join(row) + "|")
    lines.append(border)
    return "\n".join(lines)


def main():
    print("CHROMATOPHORE GRID SIMULATOR")
    print("Each cell is a tiny pigment sac expanding and relaxing.")
    print()
    animate = sys.stdout.isatty()
    frames = FRAMES if animate else 3
    height = HEIGHT + 2
    for f in range(frames):
        t = f * 0.5 if animate else f * 2.2
        if animate and f > 0:
            sys.stdout.write("\033[%dA" % height)
        print(render_frame(t))
        if animate:
            sys.stdout.flush()
            time.sleep(DELAY)
        else:
            print()
    print("The cuttlefish is feeling colorful today.")


if __name__ == "__main__":
    main()
