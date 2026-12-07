import random

random.seed(7)

WIDTH = 40
HEIGHT = 9

BACKGROUNDS = {
    "sand":    {"chars": ".. ,", "color": "pale tan",     "pattern": "uniform"},
    "pebbles": {"chars": "o O.", "color": "mottled gray", "pattern": "mottle"},
    "seaweed": {"chars": "|| )(", "color": "striped green", "pattern": "stripes"},
}

BODY = [
    "    _________    ",
    "  .'         '.  ",
    " (  @       @  ) ",
    "  '._________.'  ",
    "   /|/|/|/|/|\\   ",
]


def make_scene(name):
    chars = BACKGROUNDS[name]["chars"]
    return [[random.choice(chars) for _ in range(WIDTH)] for _ in range(HEIGHT)]


def paint_cuttlefish(grid, name):
    chars = BACKGROUNDS[name]["chars"]
    top = 2
    left = (WIDTH - len(BODY[0])) // 2
    for i, line in enumerate(BODY):
        for j, ch in enumerate(line):
            if ch == " ":
                continue
            if ch == "@":
                grid[top + i][left + j] = "@"  # eyes stay visible
            elif ch in "_.'()/\\|":
                # body outline is faint: mostly blends in, sometimes shows
                if random.random() < 0.35:
                    grid[top + i][left + j] = ch
                else:
                    grid[top + i][left + j] = random.choice(chars)
    return grid


def main():
    print("=== CUTTLEFISH CAMOUFLAGE LAB ===")
    for name, info in BACKGROUNDS.items():
        print()
        print(f"Background: {name.upper()}")
        print(f"Skin color: {info['color']} ({info['pattern']})")
        print("-" * WIDTH)
        grid = paint_cuttlefish(make_scene(name), name)
        for row in grid:
            print("".join(row))
        print("-" * WIDTH)
        print("Only the eyes give me away!")


main()
