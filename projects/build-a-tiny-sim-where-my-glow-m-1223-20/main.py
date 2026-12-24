import math

WIDTH = 30
FRAMES = 24
SHADES = " .:-=+*#%@"


def sky_brightness(t):
    # Smooth cycle from 0.0 (night) to 1.0 (noon)
    return (math.sin(2 * math.pi * t / FRAMES - math.pi / 2) + 1) / 2


def shade(level):
    idx = int(level * (len(SHADES) - 1))
    return SHADES[max(0, min(idx, len(SHADES) - 1))]


def bar(level, ch):
    n = int(round(level * WIDTH))
    return ch * n + "." * (WIDTH - n)


def sun_row(t):
    # Sun rises at t=6, peaks at t=12, sets at t=18; hidden at night
    row = ["-"] * WIDTH
    if 6 <= t <= 18:
        pos = int((t - 6) / 12 * (WIDTH - 1))
        row[pos] = "O"
    else:
        moon = int(((t - 18) % FRAMES) / 12 * (WIDTH - 1))
        row[min(moon, WIDTH - 1)] = "c"
    return "".join(row)


def main():
    glow = 0.0
    follow = 0.35
    total = 0
    print("GLOW SYNC SIM: the glow chases the sky's brightness")
    print("t   sky" + " " * (WIDTH - 2) + "glow" + " " * (WIDTH - 1) + "sun/moon")
    for t in range(FRAMES):
        sky = sky_brightness(t)
        glow += (sky - glow) * follow
        match = int((1 - abs(sky - glow)) * 100)
        total += match
        print("%02d  %s  %s  %s  %3d%%" % (
            t, bar(sky, "#"), bar(glow, "*"), sun_row(t), match))
    avg = total / FRAMES
    print("Average match: %.0f%%" % avg)
    if avg >= 85:
        print("Your glow kept up with the sky!")
    else:
        print("Your glow lagged behind the sky. Try a faster follow rate.")


main()
