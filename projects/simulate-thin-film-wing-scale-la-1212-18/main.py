import math

# Simple multilayer interference model (Bragg-like) for Morpho wing scales.
N_CHITIN = 1.56   # refractive index of chitin
N_AIR = 1.0
T_CHITIN = 60e-9  # layer thickness in meters
T_AIR = 68e-9
LAYERS = 8        # number of chitin/air pairs

def peak_wavelength(angle_deg, order=1):
    """Constructive interference wavelength for a given viewing angle."""
    s = math.sin(math.radians(angle_deg))
    cos_c = math.sqrt(1 - (s / N_CHITIN) ** 2)
    cos_a = math.sqrt(1 - (s / N_AIR) ** 2)
    path = 2 * (N_CHITIN * T_CHITIN * cos_c + N_AIR * T_AIR * cos_a)
    return path / order

def reflectance(wl, angle_deg):
    """Rough reflectance: Gaussian peak around the Bragg wavelength."""
    peak = peak_wavelength(angle_deg)
    width = 40e-9 + 5e-9 * (LAYERS - 4)
    strength = 1 - (1 / (1 + 0.25 * LAYERS))
    return strength * math.exp(-((wl - peak) / width) ** 2)

def color_name(nm):
    if nm < 400: return "ultraviolet"
    if nm < 440: return "violet"
    if nm < 490: return "blue"
    if nm < 520: return "cyan"
    if nm < 570: return "green"
    if nm < 620: return "yellow/orange"
    return "red"

def bar(value, width=40):
    n = max(0, min(width, int(round(value * width))))
    return "#" * n + "." * (width - n)

def main():
    print("=== Morpho Wing Scale Simulator ===")
    print("Layers: %d pairs, chitin %d nm, air %d nm" %
          (LAYERS, round(T_CHITIN * 1e9), round(T_AIR * 1e9)))
    print("Brightness = reflectance of 460 nm (morpho blue) light")
    print()
    print("Angle  Peak(nm)  Color          Brightness")
    print("-" * 62)
    for angle in range(0, 90, 10):
        peak = peak_wavelength(angle) * 1e9
        r = reflectance(460e-9, angle)
        print("%4d  %8.1f  %-13s  %s" % (angle, peak, color_name(peak), bar(r)))
    print()
    print("As the viewing angle grows, the peak shifts to shorter wavelengths.")

if __name__ == "__main__":
    main()
