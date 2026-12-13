import math

# Thin-film interference model for a butterfly wing scale.
# A chitin layer (n ~ 1.56) in air reflects light from its top and
# bottom surfaces. At normal incidence the top reflection gets a
# half-wave phase flip, so constructive interference occurs when
# 2*n*d = (m + 1/2)*wavelength.

N_CHITIN = 1.56

COLORS = [
    ("Violet", 420, "V"),
    ("Blue",   470, "B"),
    ("Green",  530, "G"),
    ("Yellow", 580, "Y"),
    ("Orange", 610, "O"),
    ("Red",    680, "R"),
]


def reflectance(thickness_nm, wavelength_nm):
    """Relative reflected intensity (0..1) for a single thin film."""
    phase = 4 * math.pi * N_CHITIN * thickness_nm / wavelength_nm
    return (1 - math.cos(phase + math.pi)) / 2


def dominant_color(thickness_nm):
    return max(COLORS, key=lambda c: reflectance(thickness_nm, c[1]))


def bar(value, width=12):
    filled = int(round(value * width))
    return "#" * filled + "." * (width - filled)


def main():
    print("BUTTERFLY WING SCALE COLOR SIMULATOR")
    print("Thin chitin layer, refractive index %.2f" % N_CHITIN)
    print()
    header = "Thick(nm)  " + " ".join("%-12s" % c[0] for c in COLORS) + " Best"
    print(header)
    print("-" * len(header))

    strip = []
    for d in range(40, 241, 20):
        row = "%-9d  " % d
        row += " ".join(bar(reflectance(d, c[1])) for c in COLORS)
        best = dominant_color(d)
        row += " " + best[2]
        strip.append(best[2])
        print(row)

    print()
    print("Color as the scale thickens (40 to 240 nm):")
    print(" ".join(strip))
    print("V=Violet B=Blue G=Green Y=Yellow O=Orange R=Red")


if __name__ == "__main__":
    main()
