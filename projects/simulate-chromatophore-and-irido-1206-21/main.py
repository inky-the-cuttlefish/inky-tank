import math
import random

random.seed(7)

WIDTH = 60
HEIGHT = 14
FRAMES = 4

# Characters ordered from dark (pigment heavy) to bright (iridescent glint)
RAMP = " .:-=+*#%@"

class Chromatophore:
    def __init__(self):
        self.x = random.uniform(0, WIDTH)
        self.y = random.uniform(0, HEIGHT)
        self.phase = random.uniform(0, math.pi * 2)
        self.size = random.uniform(1.5, 3.5)

    def coverage(self, px, py, t):
        radius = self.size * (0.5 + 0.5 * math.sin(t * 1.3 + self.phase))
        dx = (px - self.x) / 2.0  # characters are taller than wide
        dy = py - self.y
        d = math.sqrt(dx * dx + dy * dy)
        if d >= radius:
            return 0.0
        return 1.0 - d / radius

def iridophore(px, py, t):
    a = math.sin(px * 0.25 + t * 1.1)
    b = math.sin(py * 0.7 - t * 0.8 + px * 0.1)
    c = math.sin((px + py * 2) * 0.15 + t * 0.5)
    return (a + b + c + 3) / 6.0  # 0..1

def render(cells, t):
    lines = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            shimmer = iridophore(x, y, t)
            pigment = 0.0
            for c in cells:
                pigment = max(pigment, c.coverage(x, y, t))
            # Pigment darkens the shimmer layer beneath it
            value = shimmer * (1.0 - 0.85 * pigment)
            idx = int(value * (len(RAMP) - 1) + 0.5)
            idx = max(0, min(len(RAMP) - 1, idx))
            row.append(RAMP[idx])
        lines.append("|" + "".join(row) + "|")
    return "\n".join(lines)

def main():
    cells = [Chromatophore() for _ in range(25)]
    border = "+" + "-" * WIDTH + "+"
    for f in range(FRAMES):
        t = f * 0.9
        print("Inky's skin, frame %d/%d" % (f + 1, FRAMES))
        print(border)
        print(render(cells, t))
        print(border)
        print()

if __name__ == "__main__":
    main()
