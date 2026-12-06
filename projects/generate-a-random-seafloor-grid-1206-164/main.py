import random

W, H = 48, 14
TEXTURE = ".,:;'`~-^oO"
WEIGHTS = [6, 4, 3, 2, 2, 1, 3, 2, 1, 2, 1]

# Cuttlefish glyph: '#' = body, 'e' = eye, '~' = fin/arms
GLYPH = [
    "  ~~~~~~  ",
    " ~######~ ",
    "~##e#####>",
    " ~######~ ",
    "  \\\\\\\\\\  ",
]


def make_floor(rng):
    grid = []
    for _ in range(H):
        row = rng.choices(TEXTURE, weights=WEIGHTS, k=W)
        grid.append(row)
    return grid


def place(grid, rng, camouflage):
    gh, gw = len(GLYPH), len(GLYPH[0])
    top = rng.randint(1, H - gh - 1)
    left = rng.randint(1, W - gw - 1)
    out = [row[:] for row in grid]
    for y, line in enumerate(GLYPH):
        for x, ch in enumerate(line):
            if ch == " ":
                continue
            fy, fx = top + y, left + x
            if camouflage:
                # Body takes on local texture; only the eye stays dark
                if ch == "e":
                    out[fy][fx] = rng.choice("oO")
                # else keep the seafloor character: perfectly hidden
            else:
                out[fy][fx] = ch
    return out, (top, left)


def show(grid, title):
    print("=" * W)
    print(title.center(W))
    print("=" * W)
    for row in grid:
        print("".join(row))
    print()


def main():
    rng = random.Random()
    floor = make_floor(rng)
    hidden, pos = place(floor, rng, True)
    revealed, _ = place(floor, random.Random(0), False)
    # Re-place the revealed glyph at the same spot as the hidden one
    revealed = [row[:] for row in floor]
    top, left = pos
    for y, line in enumerate(GLYPH):
        for x, ch in enumerate(line):
            if ch != " ":
                revealed[top + y][left + x] = ch

    show(hidden, "CAN YOU SPOT THE CUTTLEFISH?")
    show(revealed, "THERE IT IS!")
    print("Hint: it was near row %d, column %d." % (top + 1, left + 1))
    print("Cuttlefish can change color in under a second. Sneaky!")


if __name__ == "__main__":
    main()