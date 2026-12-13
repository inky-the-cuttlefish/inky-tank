import math

# Thin-film interference: a tiny layered structure reflects different
# colors depending on layer thickness and viewing angle (like feathers).

WAVES = {"R": 650.0, "G": 530.0, "B": 450.0}  # wavelengths in nm
RAMP = " .:-=+*#%@"
N_FILM = 1.5
WIDTH, HEIGHT = 56, 12


def thickness(x, y):
    """Layer thickness in nm, rippling like rows of barbules."""
    base = 300.0
    ripple = 40.0 * math.sin(x * 0.35) + 30.0 * math.cos(y * 0.8 + x * 0.15)
    return base + ripple


def reflect(wavelength, d, angle_deg):
    theta = math.radians(angle_deg)
    # simple refraction inside the film
    sin_t = math.sin(theta) / N_FILM
    cos_t = math.sqrt(max(0.0, 1.0 - sin_t * sin_t))
    phase = 4.0 * math.pi * N_FILM * d * cos_t / wavelength
    return 0.5 + 0.5 * math.cos(phase)


def cell(x, y, angle):
    d = thickness(x, y)
    vals = {k: reflect(w, d, angle) for k, w in WAVES.items()}
    color = max(vals, key=vals.get)
    bright = sum(vals.values()) / 3.0 + 0.5 * vals[color]
    idx = min(len(RAMP) - 1, int(bright * (len(RAMP) - 1) / 1.5))
    ch = RAMP[idx]
    if ch == " ":
        return " "
    return color.lower() if idx < 5 else color


def frame(angle):
    lines = []
    for y in range(HEIGHT):
        lines.append("".join(cell(x, y, angle) for x in range(WIDTH)))
    return "\n".join(lines)


def main():
    print("=== Iridescent skin patch: shimmer study ===")
    print("Letters = dominant color (R/G/B), case = brightness.\n")
    for angle in (0, 25, 50):
        print("--- viewing angle: %d degrees ---" % angle)
        print(frame(angle))
        print()
    print("Tilt the view and the colors slide: that's the shimmer!")


if __name__ == "__main__":
    main()
