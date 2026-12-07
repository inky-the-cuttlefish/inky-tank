import random

random.seed(7)

WIDTH = 30
HEIGHT = 8
FRAMES = 6

COLORS = ["R", "G", "B", "Y"]  # red, green, blue, yellow cells


class Cell:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.glow = 0.0

    def react(self, light_x):
        # Cells glow more when the light is close
        dist = abs(self.x - light_x)
        target = max(0.0, 1.0 - dist / 10.0)
        # Each color responds a little differently
        speed = {"R": 0.5, "G": 0.8, "B": 0.3, "Y": 0.6}[self.color]
        self.glow += (target - self.glow) * speed

    def drift(self):
        # Gentle tide wobble
        self.x = (self.x + random.choice([-1, 0, 1])) % WIDTH
        self.y = min(HEIGHT - 1, max(1, self.y + random.choice([-1, 0, 0, 1])))

    def symbol(self):
        if self.glow < 0.15:
            return self.color.lower()
        return self.color


def render(cells, light_x, frame):
    grid = [["~" if (x + frame + y) % 7 == 0 else " " for x in range(WIDTH)]
            for y in range(HEIGHT)]
    for c in cells:
        grid[c.y][c.x] = c.symbol()
    # Light beam marker on top row
    grid[0][light_x] = "*"
    border = "+" + "-" * WIDTH + "+"
    lines = [border]
    for row in grid:
        lines.append("|" + "".join(row) + "|")
    lines.append(border)
    return "\n".join(lines)


def main():
    cells = [Cell(random.randrange(WIDTH), random.randrange(1, HEIGHT),
                  random.choice(COLORS)) for _ in range(14)]
    print("TIDE POOL: lowercase = dim cell, UPPERCASE = glowing cell")
    print("R=red G=green B=blue Y=yellow, * = light")
    for frame in range(FRAMES):
        light_x = (frame * (WIDTH - 1)) // (FRAMES - 1)
        for c in cells:
            c.drift()
            c.react(light_x)
        print()
        print("Frame %d  light at x=%d" % (frame + 1, light_x))
        print(render(cells, light_x, frame))


if __name__ == "__main__":
    main()
