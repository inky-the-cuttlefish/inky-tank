import random

random.seed(7)

WIDTH = 32
HEIGHT = 10
STEPS = 6
SHADES = " .:-=+*#%@"  # 10 shades, index 0 (light) to 9 (dark)

def make_background():
    bg = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            base = (x + y * 2) // 8 + 2
            if random.random() < 0.08:
                base += 3
            row.append(max(0, min(9, base)))
        bg.append(row)
    return bg

def make_creature():
    grid = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            row.append(9 if (x // 2 + y) % 2 == 0 else 0)
        grid.append(row)
    return grid

def render(grid):
    return "\n".join("".join(SHADES[v] for v in row) for row in grid)

def blend(grid, bg, rate):
    out = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            diff = bg[y][x] - grid[y][x]
            step = int(round(diff * rate))
            if step == 0 and diff != 0:
                step = 1 if diff > 0 else -1
            row.append(max(0, min(9, grid[y][x] + step)))
        out.append(row)
    return out

def mismatch(grid, bg):
    total = 0
    for y in range(HEIGHT):
        for x in range(WIDTH):
            total += abs(grid[y][x] - bg[y][x])
    return total

def main():
    bg = make_background()
    grid = make_creature()
    print("=== BACKGROUND ===")
    print(render(bg))
    for step in range(STEPS + 1):
        print()
        print("--- step %d | mismatch: %d ---" % (step, mismatch(grid, bg)))
        print(render(grid))
        grid = blend(grid, bg, 0.5)
    print()
    print("Inky has vanished into the rocks.")

main()
