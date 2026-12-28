import math
import time

RAMP = " .:-=+*#%@"  # low to high "brightness" (chromatophore expansion)

WIDTH = 48
HEIGHT = 11
FRAMES = 8

CX = WIDTH * 0.42
CY = (HEIGHT - 1) / 2.0
A = WIDTH * 0.36
B = HEIGHT * 0.42


def ellipse(x, y):
    return ((x - CX) / A) ** 2 + ((y - CY) / B) ** 2


def in_body(x, y):
    return ellipse(x, y) <= 1.0


def in_fin(x, y):
    d = ellipse(x, y)
    return 1.0 < d <= 1.35 and abs(x - CX) < A * 0.9


def in_arms(x, y):
    start = CX + A
    if x <= start or x > WIDTH - 1:
        return False
    wave = math.sin((x - start) * 0.8) * 0.7
    return abs(y - (CY + wave)) < 1.5 and (int(y) + int(x)) % 2 == 0


def is_eye(x, y):
    ex = CX + A * 0.55
    ey = CY - B * 0.3
    return (x - ex) ** 2 + ((y - ey) * 1.6) ** 2 <= 1.5


def brightness(x, y, t):
    stripe = math.sin(x * 0.55 - t * 0.8)
    fade = 0.5 + 0.5 * math.sin(t * 0.5 + y * 0.6)
    v = (stripe * 0.5 + 0.5) * (0.4 + 0.6 * fade)
    return max(0.0, min(0.999, v))


def render(t):
    lines = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            if is_eye(x, y) and in_body(x, y):
                row.append("O")
            elif in_body(x, y):
                v = brightness(x, y, t)
                row.append(RAMP[int(v * len(RAMP))])
            elif in_fin(x, y):
                row.append("~")
            elif in_arms(x, y):
                row.append("=")
            else:
                row.append(" ")
        lines.append("".join(row).rstrip())
    return "\n".join(lines)


def main():
    print("=== Cuttlefish Chromatophore Ripple ===")
    for f in range(FRAMES):
        print("\n--- frame %d ---" % (f + 1))
        print(render(f))
        time.sleep(0.05)


if __name__ == "__main__":
    main()
