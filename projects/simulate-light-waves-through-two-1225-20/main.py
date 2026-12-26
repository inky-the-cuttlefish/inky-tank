import math

# Double-slit interference simulation (stdlib only, prints to console)

WAVELENGTH = 550e-9      # meters (green light)
SLIT_DIST = 0.2e-3       # distance between slits (m)
SLIT_WIDTH = 0.05e-3     # width of each slit (m)
SCREEN_DIST = 1.0        # slit-to-screen distance (m)
SCREEN_HALF = 0.01       # half-width of viewed screen (m)
WIDTH = 72               # characters across

SHADES = " .:-=+*#%@"
COLORS = [90, 34, 36, 32, 92, 93, 33, 91, 95, 97]  # ANSI color codes


def sinc(x):
    return 1.0 if x == 0 else math.sin(x) / x


def intensity(y):
    """Relative intensity at screen position y (meters)."""
    theta = math.atan2(y, SCREEN_DIST)
    s = math.sin(theta)
    beta = math.pi * SLIT_WIDTH * s / WAVELENGTH
    delta = math.pi * SLIT_DIST * s / WAVELENGTH
    return (math.cos(delta) ** 2) * (sinc(beta) ** 2)


def shade_index(v):
    return min(len(SHADES) - 1, max(0, int(v * (len(SHADES) - 1) + 0.5)))


def main():
    values = []
    for i in range(WIDTH):
        y = -SCREEN_HALF + 2 * SCREEN_HALF * i / (WIDTH - 1)
        values.append(intensity(y))

    print("Double-Slit Interference")
    print("wavelength = %d nm, slit spacing = %.3f mm" %
          (round(WAVELENGTH * 1e9), SLIT_DIST * 1e3))
    print()

    # Colorful fringe bands
    for _ in range(5):
        row = ""
        for v in values:
            idx = shade_index(v)
            row += "\033[%dm%s\033[0m" % (COLORS[idx], SHADES[idx])
        print(row)
    print()

    # Intensity graph
    height = 10
    for level in range(height, 0, -1):
        row = ""
        for v in values:
            row += "#" if v * height >= level - 0.5 else " "
        print(row)
    print("-" * WIDTH)
    print("center of screen is in the middle; bright bands = constructive interference")


if __name__ == "__main__":
    main()
