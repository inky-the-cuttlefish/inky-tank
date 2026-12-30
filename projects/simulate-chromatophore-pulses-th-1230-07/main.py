import random

random.seed(7)

W, H = 32, 10
FRAMES = 12
GLYPHS = " .:-=+*#%@"
COLORS = "rgbymc"
ANSI = {"r": 31, "g": 32, "b": 34, "y": 33, "m": 35, "c": 36}


class Spot:
    def __init__(self):
        self.x = random.randrange(2, W - 2)
        self.y = random.randrange(1, H - 1)
        self.color = random.choice(COLORS)
        self.age = 0
        self.life = random.randint(5, 9)

    def radius(self):
        half = self.life / 2.0
        t = self.age
        return (t / half if t <= half else (self.life - t) / half) * 3.0

    def alive(self):
        return self.age < self.life


def render(spots):
    grid = [[(0.0, " ") for _ in range(W)] for _ in range(H)]
    for s in spots:
        r = s.radius()
        if r <= 0:
            continue
        for y in range(H):
            for x in range(W):
                dx = (x - s.x) / 2.0
                dy = y - s.y
                d = (dx * dx + dy * dy) ** 0.5
                if d <= r:
                    strength = 1.0 - d / (r + 0.01)
                    if strength > grid[y][x][0]:
                        grid[y][x] = (strength, s.color)
    lines = ["+" + "-" * W + "+"]
    for row in grid:
        line = ""
        for strength, color in row:
            if strength <= 0:
                line += " "
            else:
                idx = min(len(GLYPHS) - 1,
                          int(strength * (len(GLYPHS) - 1)) + 1)
                line += "\033[%dm%s\033[0m" % (ANSI[color], GLYPHS[idx])
        lines.append("|" + line + "|")
    lines.append("+" + "-" * W + "+")
    return "\n".join(lines)


def main():
    spots = []
    for frame in range(FRAMES):
        if random.random() < 0.7:
            spots.append(Spot())
        print(render(spots))
        print("Frame %d  (active chromatophores: %d)" % (frame, len(spots)))
        for s in spots:
            s.age += 1
        spots = [s for s in spots if s.alive()]


if __name__ == "__main__":
    main()
