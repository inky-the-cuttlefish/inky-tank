import math
import sys
import time

WIDTH = 41
FRAMES = 60
PERIOD = 20.0
GLOW_CHARS = " .:-=+*#%@"


def brightness(t):
    # smooth pulse between 0.0 and 1.0
    return (math.sin(t * 2 * math.pi / PERIOD) + 1.0) / 2.0


def glow_char(level):
    level = max(0.0, min(1.0, level))
    idx = int(level * (len(GLOW_CHARS) - 1))
    return GLOW_CHARS[idx]


def draw_lure(t):
    b = brightness(t)
    center = WIDTH // 2
    radius = 2 + int(b * (center - 2))
    line = []
    for x in range(WIDTH):
        dist = abs(x - center)
        if dist == 0:
            line.append("O")
        elif dist <= radius:
            falloff = 1.0 - (dist / (radius + 1.0))
            line.append(glow_char(falloff * b))
        else:
            line.append(" ")
    return "".join(line)


def centered(text):
    return text.center(WIDTH).rstrip()


def main():
    print("=" * WIDTH)
    print(centered("The deep sea. Something waits, motionless..."))
    print("=" * WIDTH)
    print()
    print(" " * (WIDTH // 2) + "|")
    print(" " * (WIDTH // 2) + "|")
    try:
        for t in range(FRAMES):
            b = brightness(t)
            bar = "#" * int(b * 10)
            sys.stdout.write("\r%s  [%-10s]" % (draw_lure(t), bar))
            sys.stdout.flush()
            time.sleep(0.08)
    except KeyboardInterrupt:
        pass
    print()
    print()
    print(centered("...still waiting."))
    print(centered("(a fish drifts closer)"))
    print(centered("<><"))


if __name__ == "__main__":
    main()
