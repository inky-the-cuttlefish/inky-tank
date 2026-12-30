import random

random.seed(42)

WIDTH, HEIGHT = 40, 12
DOTS = 25
PHOTONS = 20000
BOUNCES = 6

dots = [(random.uniform(0, WIDTH), random.uniform(0, HEIGHT)) for _ in range(DOTS)]
screen = [[[0, 0, 0] for _ in range(WIDTH)] for _ in range(HEIGHT)]


def nearest_dot(x, y):
    return min(dots, key=lambda d: (d[0] - x) ** 2 + (d[1] - y) ** 2)


def scatter(x, y):
    """Move to the nearest dot, then leave in a random direction."""
    tx, ty = nearest_dot(x, y)
    return tx + random.gauss(0, 3), ty + random.gauss(0, 1.5)


for _ in range(PHOTONS):
    color = random.randrange(3)
    x, y = random.uniform(0, WIDTH), random.uniform(0, HEIGHT)
    for _ in range(BOUNCES):
        x, y = scatter(x, y)
    cx, cy = int(x), int(y)
    if 0 <= cx < WIDTH and 0 <= cy < HEIGHT:
        screen[cy][cx][color] += 1

totals = [sum(c) for row in screen for c in row]
hit = sum(totals)


def glyph(cell):
    t = sum(cell)
    if t < 5:
        return " "
    shares = [c / t for c in cell]
    top = max(range(3), key=lambda i: shares[i])
    if shares[top] > 0.5:
        return "rgb"[top]
    return "W"


print("Light scattering off %d dots (%d photons, %d bounces each)" % (DOTS, PHOTONS, BOUNCES))
print("W = well mixed (white), r/g/b = one color dominates, blank = too dim")
print("+" + "-" * WIDTH + "+")
for row in screen:
    print("|" + "".join(glyph(c) for c in row) + "|")
print("+" + "-" * WIDTH + "+")

if hit:
    sums = [sum(c[i] for row in screen for c in row) for i in range(3)]
    print("Total color shares: R %.0f%%  G %.0f%%  B %.0f%%  (%d of %d photons landed)"
          % (100 * sums[0] / hit, 100 * sums[1] / hit, 100 * sums[2] / hit, hit, PHOTONS))
