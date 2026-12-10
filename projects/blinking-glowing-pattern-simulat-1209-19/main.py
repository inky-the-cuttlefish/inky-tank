import random
import time

WIDTH = 40
HEIGHT = 10
FRAMES = 60
FLASH_CHANCE = 0.025
MAX_BRIGHTNESS = 5

# Characters from dark to bright
GLOW = [" ", ".", ":", "o", "O", "@"]

CLEAR = "\033[2J\033[H"
HOME = "\033[H"


def make_grid():
    return [[0] * WIDTH for _ in range(HEIGHT)]


def step(grid):
    """Fade existing lights and randomly ignite new ones."""
    new = make_grid()
    for y in range(HEIGHT):
        for x in range(WIDTH):
            level = grid[y][x]
            if level > 0:
                new[y][x] = level - 1
            elif random.random() < FLASH_CHANCE:
                new[y][x] = MAX_BRIGHTNESS
    return new


def render(grid, frame):
    border = "+" + "-" * WIDTH + "+"
    lines = [border]
    for row in grid:
        lines.append("|" + "".join(GLOW[v] for v in row) + "|")
    lines.append(border)
    lines.append("Frame %d/%d  " % (frame, FRAMES))
    return "\n".join(lines)


def main():
    grid = make_grid()
    print(CLEAR, end="")
    try:
        for frame in range(1, FRAMES + 1):
            grid = step(grid)
            print(HOME + render(grid, frame), flush=True)
            time.sleep(0.12)
    except KeyboardInterrupt:
        pass
    print("The night grows quiet. Goodnight, little lights.")


if __name__ == "__main__":
    main()
