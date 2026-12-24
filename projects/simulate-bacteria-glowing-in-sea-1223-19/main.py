import random

random.seed(7)

WIDTH = 40
HEIGHT = 8
NIGHTS = 5
THRESHOLD = 25  # bright cells needed to trigger "quorum" glow


def make_sea():
    # Each cell has a chance of holding a bright bacterium
    density = random.uniform(0.03, 0.20)
    return [[random.random() < density for _ in range(WIDTH)]
            for _ in range(HEIGHT)]


def spread_glow(sea):
    # Quorum sensing: bacteria next to bright neighbors may light up too
    new = [row[:] for row in sea]
    for y in range(HEIGHT):
        for x in range(WIDTH):
            if sea[y][x]:
                continue
            n = 0
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if dx == 0 and dy == 0:
                        continue
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < HEIGHT and 0 <= xx < WIDTH and sea[yy][xx]:
                        n += 1
            if n >= 2 and random.random() < 0.35:
                new[y][x] = True
    return new


def show(sea):
    for row in sea:
        print("  " + "".join("*" if c else "." for c in row))


def count(sea):
    return sum(sum(1 for c in row if c) for row in sea)


def squid_decides(bright):
    if bright >= THRESHOLD * 2:
        return "Squid says: Bright as a disco! Counter-illuminate and hunt!"
    if bright >= THRESHOLD:
        return "Squid says: Nice glow. Cruise out and look for shrimp."
    return "Squid says: Too dim. Hiding in the dark rocks."


print("=== Bioluminescent Bay: Quorum Sensing ===")
for night in range(1, NIGHTS + 1):
    print(f"\n--- Night {night} ---")
    sea = make_sea()
    before = count(sea)
    print(f"Before quorum: {before} bright cells")
    show(sea)
    for _ in range(3):
        sea = spread_glow(sea)
    after = count(sea)
    print(f"After quorum: {after} bright cells")
    show(sea)
    print(squid_decides(after))
