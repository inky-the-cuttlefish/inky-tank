import math

# Newton's rings: a curved lens rests on a flat glass plate.
# Air gap at radius r:  t = r^2 / (2R)
# Reflection off the plate adds a half-wave shift, so the center is dark.
# Dark rings where 2t = m * wavelength.
# Intensity = sin^2(2*pi*t / wavelength)

WIDTH = 71
HEIGHT = 35
ASPECT = 2.0           # terminal chars are about twice as tall as wide
WAVELENGTH = 1.0       # arbitrary units
R_LENS = 40.0          # radius of curvature (arbitrary units)
SCALE = 0.30           # grid cells -> physical units (kept small to avoid aliasing)
SHADES = " .:-=+*#%@"  # dark -> bright


def intensity(r):
    gap = (r * r) / (2.0 * R_LENS)
    return math.sin(2.0 * math.pi * gap / WAVELENGTH) ** 2


def render():
    cx = (WIDTH - 1) / 2.0
    cy = (HEIGHT - 1) / 2.0
    lines = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            dx = x - cx
            dy = (y - cy) * ASPECT
            r = math.sqrt(dx * dx + dy * dy) * SCALE
            i = intensity(r)
            idx = int(i * (len(SHADES) - 1) + 0.5)
            row.append(SHADES[idx])
        lines.append("".join(row))
    return lines


def ring_radii(count):
    # Dark ring m: r = sqrt(m * wavelength * R)
    return [math.sqrt(m * WAVELENGTH * R_LENS) for m in range(count + 1)]


def main():
    print("NEWTON'S RINGS (ASCII simulation)")
    print("Dark center, rings tighten as the air gap grows.")
    print()
    for line in render():
        print(line)
    print()
    radii = ring_radii(5)
    print("Dark ring radii (physical units): " +
          ", ".join("%.1f" % r for r in radii))


if __name__ == "__main__":
    main()
