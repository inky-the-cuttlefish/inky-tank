import math

# Thin-film interference model for a soap film (n ~ 1.33) in air.
# The front surface reflection has a half-wave phase shift, giving
# reflectance ~ sin^2(2*pi*n*t / wavelength).

N_FILM = 1.33

CHANNELS = {
    "R": 650.0,
    "G": 530.0,
    "B": 460.0,
}


def reflectance(thickness_nm, wavelength_nm):
    """Relative reflected intensity (0..1) for one wavelength."""
    phase = 4.0 * math.pi * N_FILM * thickness_nm / wavelength_nm
    return math.sin(phase / 2.0) ** 2


def hue_name(r, g, b):
    """Map channel strengths to a rough color name."""
    top = max(r, g, b)
    if top < 0.08:
        return "dark/black"
    r, g, b = r / top, g / top, b / top
    if r > 0.8 and g > 0.8 and b > 0.8:
        return "white/silver"
    if r > 0.8 and g > 0.8:
        return "yellow"
    if g > 0.8 and b > 0.8:
        return "cyan"
    if r > 0.8 and b > 0.8:
        return "magenta"
    if r >= g and r >= b:
        return "red/orange"
    if g >= r and g >= b:
        return "green"
    return "blue"


def bar(value, width=20):
    n = int(round(value * width))
    return "#" * n + "." * (width - n)


def main():
    print("THIN-FILM BUBBLE COLOR VISUALIZER")
    print("Soap film n=%.2f, reflected light by thickness" % N_FILM)
    print()
    print("%6s  %-20s %-20s %-20s  %s" % ("nm", "Red", "Green", "Blue", "Hue"))
    print("-" * 85)
    for t in range(0, 601, 40):
        r = reflectance(t, CHANNELS["R"])
        g = reflectance(t, CHANNELS["G"])
        b = reflectance(t, CHANNELS["B"])
        print("%6d  %s %s %s  %s" % (t, bar(r), bar(g), bar(b), hue_name(r, g, b)))
    print()
    print("Thin films look dark; thicker ones cycle through colors.")


if __name__ == "__main__":
    main()
