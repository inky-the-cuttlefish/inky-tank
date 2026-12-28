import math

WAVELENGTHS = {"R": 650.0, "G": 550.0, "B": 450.0}

def air_mass(elevation_deg):
    e = max(elevation_deg, -0.5)
    return 1.0 / (math.sin(math.radians(e)) + 0.50572 * (e + 6.07995) ** -1.6364)

def scattered_color(elevation_deg):
    am = air_mass(elevation_deg)
    result = []
    for ch in ("R", "G", "B"):
        k = (450.0 / WAVELENGTHS[ch]) ** 4 * 0.12
        transmitted = math.exp(-k * am)
        scattered = (1 - transmitted) * k
        weight = min(1.0, max(0.0, elevation_deg / 40.0))
        result.append(weight * scattered * 2.2 + (1 - weight) * transmitted)
    m = max(result) or 1.0
    return tuple(int(255 * min(1.0, v / m)) for v in result)

def color_name(rgb):
    r, g, b = rgb
    if b > r and b > g:
        return "blue"
    if r > 200 and g > 150 and b < 120:
        return "orange"
    if r > 200 and g < 150:
        return "deep red-orange"
    if r > 200 and g > 200:
        return "pale gold"
    return "dim twilight"

def main():
    print("RAYLEIGH SCATTERING: DUSK SKY SIMULATOR")
    print("Scatter strength ~ 1 / wavelength^4\n")
    print("Sun elev | Air mass |   RGB          | Color           | Sky")
    print("-" * 72)
    for elev in (80, 60, 40, 20, 10, 5, 2, 0):
        rgb = scattered_color(elev)
        am = air_mass(elev)
        r, g, b = rgb
        bar = ":" * 30
        print(f"{elev:5d} deg | {am:8.2f} | ({r:3d},{g:3d},{b:3d}) | "
              f"{color_name(rgb):<15} | {bar}")

if __name__ == "__main__":
    main()
