import math

W, H = 60, 22
STEPS = [0, 40, 120, 300]

# Characters representing interference intensity (dark -> bright)
BANDS = " .:-=+*#%@"


def thickness(x, y, t):
    # Film is thicker at the bottom (gravity drainage), thins over time.
    base = 0.15 + 0.85 * (y / (H - 1))
    drain = math.exp(-t / 150.0)
    # Gentle convection swirl, fading as the film settles
    swirl = 0.03 * math.sin(x * 0.25 + y * 0.4 + t * 0.05)
    swirl *= (1 - 0.5 * drain)
    th = base * (0.2 + 0.8 * drain) * (1 + swirl * 3)
    return max(th, 0.0)


def band_char(th):
    # Very thin film turns black (destructive interference everywhere)
    if th < 0.03:
        return " "
    r = math.sin(2 * math.pi * th * 6.0 / 0.70) ** 2
    g = math.sin(2 * math.pi * th * 6.0 / 0.55) ** 2
    b = math.sin(2 * math.pi * th * 6.0 / 0.45) ** 2
    val = (r + g + b) / 3.0
    idx = min(int(val * len(BANDS)), len(BANDS) - 1)
    return BANDS[idx]


def render(t):
    lines = []
    for y in range(H):
        row = "".join(band_char(thickness(x, y, t)) for x in range(W))
        lines.append("|" + row + "|")
    return "\n".join(lines)


def main():
    print("SOAP FILM DRAINING SIMULATION")
    print("(thin film at top turns dark first, bands shift as it drains)\n")
    for t in STEPS:
        print("+" + "-" * W + "+")
        print("time step t = %d" % t)
        print(render(t))
        print("+" + "-" * W + "+")
        print()


if __name__ == "__main__":
    main()
