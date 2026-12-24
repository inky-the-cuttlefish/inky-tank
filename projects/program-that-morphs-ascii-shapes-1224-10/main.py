import random

W, H = 40, 15
FRAMES = 5
SAND = ".,:'`"

random.seed(7)


def shape_mask(kind):
    cx, cy = W // 2, H // 2
    mask = set()
    for y in range(H):
        for x in range(W):
            dx = abs(x - cx) / 2.0  # compensate for tall characters
            dy = abs(y - cy)
            if kind == "diamond":
                inside = dx + dy <= 5
            elif kind == "circle":
                inside = dx * dx + dy * dy <= 25
            else:
                inside = dx <= 5 and dy <= 4
            if inside:
                mask.add((x, y))
    return mask


def make_background():
    bg = []
    for y in range(H):
        row = []
        for x in range(W):
            wave = (x // 3 + y * 2) % 7
            if wave < 2:
                row.append(random.choice(SAND))
            else:
                row.append(" " if random.random() < 0.7 else ".")
        bg.append(row)
    return bg


def render(mask, bg, progress):
    lines = []
    for y in range(H):
        line = []
        for x in range(W):
            if (x, y) in mask and random.random() >= progress:
                line.append("#")
            else:
                line.append(bg[y][x])
        lines.append("".join(line))
    return "\n".join(lines)


def main():
    bg = make_background()
    for kind in ("diamond", "circle", "square"):
        mask = shape_mask(kind)
        print("=== " + kind.upper() + " dissolving into sand ===")
        for f in range(FRAMES):
            progress = f / (FRAMES - 1)
            print(render(mask, bg, progress))
            print("-" * W)
        print()


if __name__ == "__main__":
    main()
