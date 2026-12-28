import math

WIDTH = 64
ROWS = 3
FRAMES = 12
WAVELENGTH = 0.55  # micrometers (green light)
SHADES = " .:-=+*#%@"


def gap_thickness(x, tilt, offset):
    """Air gap (micrometers) between the plates at position x (0..1)."""
    return offset + tilt * x


def intensity(gap):
    """Two-beam interference with a half-wave phase flip on one reflection."""
    phase = 4 * math.pi * gap / WAVELENGTH + math.pi
    return (1 + math.cos(phase)) / 2


def render_row(tilt, offset):
    chars = []
    for i in range(WIDTH):
        x = i / (WIDTH - 1)
        level = intensity(gap_thickness(x, tilt, offset))
        idx = min(int(level * len(SHADES)), len(SHADES) - 1)
        chars.append(SHADES[idx])
    return "".join(chars)


def main():
    print("AIR WEDGE FRINGE SIMULATOR")
    print("Wavelength: %.2f um" % WAVELENGTH)
    print("Tilt up, then back down. Watch the bands slide!")
    print()
    border = "+" + "-" * WIDTH + "+"
    half = FRAMES / 2
    for f in range(FRAMES):
        # tilt rises then falls (triangle wave)
        tilt = 1.0 + 5.0 * (1 - abs(f - half) / half)
        # slight drift of the upper plate shifts bands sideways
        offset = 0.1 * f
        fringes = 2 * tilt / WAVELENGTH
        print("Frame %2d  tilt=%.2f um  offset=%.2f um  fringes~%.1f"
              % (f + 1, tilt, offset, fringes))
        print(border)
        row = render_row(tilt, offset)
        for _ in range(ROWS):
            print("|" + row + "|")
        print(border)
        print()


if __name__ == "__main__":
    main()
