import math

# Thin-film interference for a soap film (n ~ 1.33) in air.
N_FILM = 1.33
WAVELENGTHS = {"red": 650.0, "green": 530.0, "blue": 460.0}  # nm


def reflectance(thickness_nm, wavelength_nm):
    # Two-beam approximation; one reflection has a half-wave phase flip.
    phase = 4.0 * math.pi * N_FILM * thickness_nm / wavelength_nm + math.pi
    return 0.5 * (1.0 + math.cos(phase))


def color_name(t):
    r = reflectance(t, WAVELENGTHS["red"])
    g = reflectance(t, WAVELENGTHS["green"])
    b = reflectance(t, WAVELENGTHS["blue"])
    total = r + g + b
    if total < 0.35:
        return "black", "  "
    if total > 2.4:
        return "white", "##"
    mix = sorted([(r, "R"), (g, "G"), (b, "B")], reverse=True)
    singles = {"R": "red", "G": "green", "B": "blue"}
    if mix[0][0] - mix[1][0] < 0.15:
        pair = "".join(sorted([mix[0][1], mix[1][1]]))
        names = {"GR": "yellow", "BR": "magenta", "BG": "cyan"}
        return names[pair], pair.lower()
    letter = mix[0][1]
    return singles[letter], letter * 2


def main():
    print("=== Soap bubble color vs. film thickness ===")
    print("nm    color     swatch")
    for t in range(0, 801, 40):
        name, sw = color_name(t)
        print("%4d  %-9s %s" % (t, name, sw * 8))

    print()
    print("=== Cuttebone chambers (wall thickness grows upward) ===".replace("Cuttebone", "Cuttlebone"))
    width = 30
    chambers = 10
    for i in range(chambers, 0, -1):
        t = 50 + i * 60  # pretend wall thickness in nm
        name, sw = color_name(t)
        wall = (sw * width)[:width]
        print("|%s| %3d nm %s" % (wall, t, name))
    print("+" + "-" * width + "+")
    print("Thicker walls shift the colors, just like a draining bubble!")


if __name__ == "__main__":
    main()
