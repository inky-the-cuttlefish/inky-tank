# Sunset sky simulator: ASCII only, stdlib only, no file/network access.

WIDTH = 40
HEIGHT = 12
FRAMES = 6
HORIZON = HEIGHT - 1

# Sky shading characters from light to dense
SHADES = ".,:;+#"

NAMES = [
    "clear blue",
    "light blue",
    "pale gold",
    "golden yellow",
    "bright orange",
    "deep orange",
]


def blend(start, end, t):
    """Linear blend between two RGB tuples."""
    return tuple(int(s + (e - s) * t) for s, e in zip(start, end))


def draw_frame(step):
    t = step / (FRAMES - 1)
    rgb = blend((70, 130, 230), (255, 120, 20), t)

    # Sun sinks from high in the sky to below the horizon
    sun_row = 2 + t * (HORIZON + 2 - 2)
    sun_col = WIDTH // 2

    lines = []
    for row in range(HORIZON):
        # Sky gets warmer toward the horizon; warmth grows with time
        warmth = (row / float(HORIZON)) * 0.5 + t * 0.5
        idx = min(len(SHADES) - 1, int(warmth * len(SHADES)))
        line = []
        for col in range(WIDTH):
            dr = row - sun_row
            dc = (col - sun_col) / 2.0
            if dr * dr + dc * dc <= 4:
                line.append("O")
            else:
                line.append(SHADES[idx])
        lines.append("".join(line))

    lines.append("~" * WIDTH)

    header = "Frame %d/%d - sky: %s - RGB%s" % (step + 1, FRAMES, NAMES[step], rgb)
    return header + "\n" + "\n".join(lines)


def main():
    print("=== SUNSET SIMULATOR ===")
    for step in range(FRAMES):
        print()
        print(draw_frame(step))
    print()
    print("The sun has set. Goodnight!")


main()
