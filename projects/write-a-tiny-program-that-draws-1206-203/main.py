import random

random.seed(7)

WIDTH = 50
HEIGHT = 16

def make_tank():
    grid = [[" "] * WIDTH for _ in range(HEIGHT)]
    for _ in range(80):
        # more bubbles near the bottom (row HEIGHT-1), fewer near the top
        y = HEIGHT - 1 - int((random.random() ** 1.8) * HEIGHT)
        y = max(0, min(HEIGHT - 1, y))
        x = random.randint(0, WIDTH - 1)
        # height above the bottom: 0 = bottom, 1 = top
        rise = (HEIGHT - 1 - y) / (HEIGHT - 1)
        if rise < 0.33:
            ch = "."
        elif rise < 0.66:
            ch = "o"
        else:
            ch = "O"
        grid[y][x] = ch
    return grid

def draw_tank(grid):
    print("+" + "-" * WIDTH + "+")
    for row in grid:
        print("|" + "".join(row) + "|")
    print("+" + "~" * WIDTH + "+")
    print("   N2 N2 N2  FIZZ FIZZ  N2 N2 N2")

def bar_chart():
    print()
    print("Composition of dry air (approx.)")
    data = [
        ("Nitrogen N2", 78.08),
        ("Oxygen O2", 20.95),
        ("Argon Ar", 0.93),
        ("Other", 0.04),
    ]
    for name, pct in data:
        n = int(round(pct / 2))
        bar = "o" * n if n else "."
        print("%-12s %6.2f%% %s" % (name, pct, bar))

def main():
    print("=== Fizzing Nitrogen Bubble Chart ===")
    print("Legend: O = big bubble, o = medium, . = tiny")
    print()
    draw_tank(make_tank())
    bar_chart()
    print()
    print("Fun fact: nitrogen makes up about 78% of the air you breathe!")

main()
