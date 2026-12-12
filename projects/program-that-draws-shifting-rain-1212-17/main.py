import math
import time

WAVES = {"R": 650.0, "G": 530.0, "B": 460.0}
N_FILM = 1.33

def reflectance(t, wl):
    phase = 4.0 * math.pi * N_FILM * t / wl + math.pi
    return (1.0 + math.cos(phase)) / 2.0

def pick_char(t):
    r = reflectance(t, WAVES["R"])
    g = reflectance(t, WAVES["G"])
    b = reflectance(t, WAVES["B"])
    total = r + g + b
    if total < 0.5:
        return " "
    if total > 2.4:
        return "W"
    hi = max(r, g, b)
    on = {c for c, v in (("R", r), ("G", g), ("B", b)) if v > hi - 0.15}
    if on == {"R", "G"}:
        return "Y"
    if on == {"G", "B"}:
        return "C"
    if on == {"R", "B"}:
        return "M"
    return max((r, "R"), (g, "G"), (b, "B"))[1]

def frame(base, width=60, rows=6):
    out = []
    for row in range(rows):
        out.append("".join(
            pick_char(base + x * 6.0 + row * 15.0) for x in range(width)))
    return out

def main():
    print("Thin film interference (soap film thickening)")
    print("R G B = red green blue, Y yellow, C cyan, M magenta, W white, blank = dark\n")
    border = "+" + "-" * 60 + "+"
    for i in range(8):
        base = i * 45
        print("Frame %d (base thickness %d nm)" % (i + 1, base))
        print(border)
        for line in frame(base):
            print("|" + line + "|")
        print(border)
        print()
        time.sleep(0.2)

if __name__ == "__main__":
    main()
