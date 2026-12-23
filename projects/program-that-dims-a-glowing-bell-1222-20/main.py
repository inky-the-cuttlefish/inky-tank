import math

# Simulated lanternfish that adjusts belly photophores to match the
# background light, hiding its silhouette from predators below.

SHADES = " .:-=+*#%@"

def background_brightness(step):
    # Sunlight fades and flickers as the fish moves through the water.
    base = 50 + 40 * math.sin(step / 6.0)
    ripple = 8 * math.sin(step * 1.7)
    return max(0, min(100, int(round(base + ripple))))

def glow_char(level):
    level = max(0, min(100, level))
    idx = min(len(SHADES) - 1, level * len(SHADES) // 101)
    return SHADES[idx]

def bar(value, width=20):
    filled = value * width // 100
    return "[" + "#" * filled + "-" * (width - filled) + "]"

def draw_fish(belly, bg):
    water = glow_char(bg)
    glow = glow_char(belly)
    body = "><((" + glow * 5 + "))>"
    return water * 4 + body + water * 4

def main():
    belly = 100
    print("LANTERNFISH COUNTER-ILLUMINATION")
    print("Goal: belly glow == background brightness")
    print("(fish is drawn against the water; when belly matches, it vanishes)\n")
    hidden = 0
    for step in range(25):
        bg = background_brightness(step)
        # Fish adjusts gradually, not instantly.
        belly += int(round((bg - belly) * 0.6))
        if abs(bg - belly) <= 2:
            belly = bg
        error = abs(bg - belly)
        ok = error <= 2
        hidden += ok
        status = "invisible!" if ok else "adjusting..."
        print("t={0:02d} bg    {1} {2:3d}".format(step, bar(bg), bg))
        print("     belly {0} {1:3d}  {2}".format(bar(belly), belly, status))
        print("     " + draw_fish(belly, bg))
        print()
    print("Hidden in {0} of 25 moments. Sneaky!".format(hidden))

main()
