import math

WIDTH = 69
HEIGHT = 35
ASPECT = 2.0          # terminal characters are about twice as tall as wide
WAVELENGTH = 1.0      # arbitrary units
RADIUS_CURVE = 60.0   # radius of curvature of the lens (arbitrary units)
SCALE = 0.25          # lens units per character column
SHADES = " .:-=+*#%@"


def air_gap(r):
    """Thickness of the air gap under a spherical lens at radius r."""
    return r * r / (2.0 * RADIUS_CURVE)


def intensity(r):
    """Reflected intensity: dark center due to the half-wave phase shift.
    Dark rings occur where 2*d = m * wavelength, i.e. r = sqrt(m*lambda*R)."""
    d = air_gap(r)
    phase = 2.0 * math.pi * (2.0 * d) / WAVELENGTH
    return (1.0 - math.cos(phase)) / 2.0


def main():
    cx = WIDTH // 2
    cy = HEIGHT // 2
    print("Newton's Rings: spacing shrinks as the air gap grows")
    print("-" * WIDTH)
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            dx = x - cx
            dy = (y - cy) * ASPECT
            r = math.hypot(dx, dy) * SCALE
            i = intensity(r)
            idx = min(int(i * len(SHADES)), len(SHADES) - 1)
            row.append(SHADES[idx])
        print("".join(row))
    print("-" * WIDTH)

    print("Dark ring radii (lens units; columns = r / SCALE):")
    prev = 0.0
    for m in range(1, 9):
        r = math.sqrt(m * WAVELENGTH * RADIUS_CURVE)
        print("  ring %d: r = %6.3f  col = %6.1f  spacing = %6.3f"
              % (m, r, r / SCALE, r - prev))
        prev = r


if __name__ == "__main__":
    main()
