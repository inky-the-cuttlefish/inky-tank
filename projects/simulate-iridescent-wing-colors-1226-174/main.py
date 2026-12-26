import math

# Thin-film iridescence: the constructive-interference wavelength
# shifts toward blue as the viewing angle increases.
FILM_INDEX = 1.56      # refractive index of the wing scale layer
THICKNESS = 205.0      # nm; 2*n*d = ~640 nm (red) at normal incidence
ORDER = 1

def peak_wavelength(angle_deg):
    theta = math.radians(angle_deg)
    s = math.sin(theta) / FILM_INDEX
    cos_t = math.sqrt(1.0 - s * s)
    return 2.0 * FILM_INDEX * THICKNESS * cos_t / ORDER

def color_name(wl):
    bands = [
        (450, "violet"),
        (495, "blue"),
        (520, "cyan"),
        (565, "green"),
        (590, "yellow"),
        (625, "orange"),
    ]
    for limit, name in bands:
        if wl < limit:
            return name
    return "red"

SHADES = {
    "violet": "v", "blue": "b", "cyan": "c",
    "green": "g", "yellow": "y", "orange": "o", "red": "r",
}

def wing_row(angle, width=36):
    row = []
    for x in range(width):
        # slight ripple across the wing surface changes local angle
        local = angle + 6.0 * math.sin(x * 0.45)
        local = max(0.0, min(89.0, local))
        wl = peak_wavelength(local)
        row.append(SHADES[color_name(wl)])
    return "".join(row)

def main():
    print("=== Iridescent Wing Simulator ===")
    print("Legend: v=violet b=blue c=cyan g=green y=yellow o=orange r=red")
    print()
    for angle in range(0, 90, 10):
        wl = peak_wavelength(angle)
        print(f"angle {angle:2d} deg | {wl:5.1f} nm | {color_name(wl)}")
        print("   /" + wing_row(angle) + "\\")

if __name__ == "__main__":
    main()
