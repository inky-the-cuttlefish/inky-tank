import random

random.seed(7)

W, H = 40, 12
STEPS = 30
THRESHOLD = 1.0
PRODUCE_BASE = 0.02
PRODUCE_GLOW = 0.30
DECAY = 0.05
DIFFUSE = 0.20

bact = [[random.random() < 0.55 for _ in range(W)] for _ in range(H)]
signal = [[0.0] * W for _ in range(H)]
glow = [[False] * W for _ in range(H)]


def neighbors(y, x):
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        ny, nx = y + dy, x + dx
        if 0 <= ny < H and 0 <= nx < W:
            yield ny, nx


def step():
    global signal
    new = [[0.0] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            s = signal[y][x]
            if bact[y][x]:
                s += PRODUCE_GLOW if glow[y][x] else PRODUCE_BASE
            nb = list(neighbors(y, x))
            out = s * DIFFUSE
            keep = s - out
            new[y][x] += keep * (1 - DECAY)
            for ny, nx in nb:
                new[ny][nx] += (out / len(nb)) * (1 - DECAY)
    signal = new
    for y in range(H):
        for x in range(W):
            if bact[y][x] and signal[y][x] > THRESHOLD:
                glow[y][x] = True


def draw(t):
    total = sum(sum(r) for r in bact)
    lit = sum(1 for y in range(H) for x in range(W) if glow[y][x])
    print("Step %d: %d/%d bacteria glowing (%.0f%%)" % (t, lit, total, 100.0 * lit / total))
    for y in range(H):
        row = ""
        for x in range(W):
            if not bact[y][x]:
                row += " "
            elif glow[y][x]:
                row += "*"
            else:
                row += "o"
        print("|" + row + "|")
    print()


print("QUORUM SENSING: o = dim bacterium, * = glowing bacterium\n")
draw(0)
for t in range(1, STEPS + 1):
    step()
    if t in (5, 10, 15, 20, 30):
        draw(t)
