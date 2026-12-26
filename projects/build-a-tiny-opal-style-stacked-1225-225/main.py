import math

# Opal-style stacked layer color mixer (ASCII only, stdlib only).
# Idea: periodic layers reflect wavelengths near 2 * n * d (Bragg-like).
# We sweep layer spacing d (nm) and show the dominant reflected hue.

N_EFF = 1.45  # effective refractive index of the silica spheres/gaps

def reflectance(wavelength, spacing, layers):
    """Approximate reflectance: Gaussian peak at 2*n*d, sharper with more layers."""
    peak = 2 * N_EFF * spacing
    width = 400.0 / (layers ** 0.5 + 1)
    return math.exp(-((wavelength - peak) / width) ** 2)

def color_name(wl):
    bands = [
        (380, "violet"), (450, "blue"), (495, "green"),
        (570, "yellow"), (590, "orange"), (620, "red"), (750, "infrared"),
    ]
    if wl < 380:
        return "ultraviolet"
    name = "violet"
    for start, label in bands:
        if wl >= start:
            name = label
    return name

def spectrum_bar(spacing, layers):
    shades = " .:-=+*#%@"
    bar = ""
    for wl in range(380, 751, 10):
        r = reflectance(wl, spacing, layers)
        bar += shades[min(len(shades) - 1, int(r * (len(shades) - 1)))]
    return bar

def dominant(spacing, layers):
    best_wl, best_r = 380, -1
    for wl in range(380, 751, 5):
        r = reflectance(wl, spacing, layers)
        if r > best_r:
            best_wl, best_r = wl, r
    return best_wl

def main():
    layers = 12
    print("OPAL LAYER MIXER  (layers = %d, n = %.2f)" % (layers, N_EFF))
    print("Spectrum axis: 380nm" + " " * 29 + "750nm")
    print("-" * 60)
    for spacing in range(120, 261, 10):
        wl = dominant(spacing, layers)
        print("d=%3dnm |%s| %3dnm %s" % (spacing, spectrum_bar(spacing, layers), wl, color_name(wl)))
    print()
    print("Now tweak layer count at fixed spacing d=180nm:")
    for layers in (2, 6, 12, 40):
        print("layers=%2d |%s|" % (layers, spectrum_bar(180, layers)))
    print()
    print("Tip: edit N_EFF, spacing range, or layers and rerun to see hues shift!")

if __name__ == "__main__":
    main()