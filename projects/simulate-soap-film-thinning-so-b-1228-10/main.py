import math
import random

random.seed(7)

W = 60
H = 16
FRAMES = 6
STEPS_PER_FRAME = 40

film = [[1.0 + random.uniform(-0.03, 0.03) for _ in range(W)] for _ in range(H)]

PALETTE = " .:-=+*#%@"


def step(f):
    """Drain downward slowly, diffuse sideways, evaporate a little."""
    new = [row[:] for row in f]
    for y in range(H - 1):
        for x in range(W):
            flow = f[y][x] * 0.004
            new[y][x] -= flow
            new[y + 1][x] += flow
    for y in range(H):
        for x in range(W):
            left = new[y][(x - 1) % W]
            right = new[y][(x + 1) % W]
            v = new[y][x] * 0.8 + (left + right) * 0.1
            v *= 0.9995
            new[y][x] = max(v, 0.02)
    for _ in range(W):
        rx = random.randrange(W)
        ry = random.randrange(H)
        new[ry][rx] *= 1.0 + random.uniform(-0.02, 0.02)
    return new


def render(f, t):
    lines = []
    for y in range(H):
        out = []
        for x in range(W):
            d = f[y][x]
            if d < 0.05:
                out.append(" ")
                continue
            phase = math.sin(d * 9.0 + t * 0.7 + x * 0.05)
            idx = int((phase + 1) / 2 * (len(PALETTE) - 1))
            out.append(PALETTE[idx])
        lines.append("|" + "".join(out) + "|")
    border = "+" + "-" * W + "+"
    return "\n".join([border] + lines + [border])


def main():
    f = film
    t = 0
    for frame in range(1, FRAMES + 1):
        for _ in range(STEPS_PER_FRAME):
            f = step(f)
            t += 1
        top = sum(f[0]) / W
        bottom = sum(f[-1]) / W
        print(f"Frame {frame} / {FRAMES}  (soap film, thinning...)")
        print(render(f, t))
        print(f"avg thickness top: {top:.3f}  bottom: {bottom:.3f}\n")


if __name__ == "__main__":
    main()
