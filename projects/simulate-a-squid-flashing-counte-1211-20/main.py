import math
import random

random.seed(7)

BAR_WIDTH = 30
SHADES = " .:-=+*#%@"


def bar(value):
    value = max(0.0, min(1.0, value))
    filled = int(round(value * BAR_WIDTH))
    return "[" + "#" * filled + "." * (BAR_WIDTH - filled) + "]"


def background(t):
    # Slow dive darkens the water, clouds and waves add flicker.
    depth_fade = max(0.1, 1.0 - t * 0.02)
    wave = 0.15 * math.sin(t * 0.7)
    cloud = 0.25 * math.sin(t * 0.23 + 1.0) * math.sin(t * 1.9)
    return max(0.0, min(1.0, depth_fade * 0.8 + wave + cloud))


def squid_glyph(light):
    idx = int(light * (len(SHADES) - 1))
    s = SHADES[idx]
    return "<" + s * 3 + "(" + s + s + ")" + s * 2 + "=====>"


def main():
    print("=== SQUID COUNTER-ILLUMINATION SIMULATOR ===")
    print("Photophores glow to erase the squid's shadow from below.\n")

    light = 0.5          # current photophore output
    reaction = 0.55      # how quickly the squid adjusts
    total_error = 0.0
    steps = 40
    invisible = 0

    for t in range(steps):
        bg = background(t)
        # Squid senses the brightness with a little noise.
        sensed = bg + random.uniform(-0.04, 0.04)
        light += (sensed - light) * reaction
        light = max(0.0, min(1.0, light))

        error = abs(bg - light)
        total_error += error
        match = int(round((1.0 - error) * 100))

        if match >= 95:
            status = "INVISIBLE"
            invisible += 1
        elif match >= 85:
            status = "hidden"
        else:
            status = "SPOTTED!"

        print("t=%02d bg %s lamp %s" % (t, bar(bg), bar(light)))
        print("      %s  match %3d%%  %s" % (squid_glyph(light), match, status))

    print()
    print("Average match: %.1f%%" % (100 * (1 - total_error / steps)))
    print("Invisible for %d of %d steps." % (invisible, steps))


if __name__ == "__main__":
    main()
