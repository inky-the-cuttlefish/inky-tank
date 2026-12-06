import random
import time

WIDTH = 60
GLOW_CHARS = [" ", ".", "o", "O", "@"]
PATTERNS = {
    "slow pulse": [0, 1, 2, 3, 4, 3, 2, 1],
    "rapid blink": [4, 0, 4, 0, 4, 0],
    "heartbeat": [4, 2, 4, 0, 0, 0],
    "shimmer": [1, 3, 2, 4, 1, 3, 0, 2],
}

random.seed(7)
LURE_POS = WIDTH // 2


def make_fish(n):
    return [{"x": random.randint(0, WIDTH - 1),
             "dir": random.choice([-1, 1]),
             "near": False} for _ in range(n)]


def step_fish(fish, brightness):
    for f in fish:
        dist = LURE_POS - f["x"]
        if brightness >= 3 and abs(dist) > 2:
            f["dir"] = 1 if dist > 0 else -1
            f["x"] += f["dir"]
        elif random.random() < 0.5:
            f["x"] += f["dir"]
        if f["x"] <= 0 or f["x"] >= WIDTH - 1:
            f["dir"] *= -1
            f["x"] = max(0, min(WIDTH - 1, f["x"]))
        if abs(LURE_POS - f["x"]) <= 3:
            f["near"] = True


def render(fish, brightness, name):
    line = [" "] * WIDTH
    glow = GLOW_CHARS[brightness]
    for offset in range(-brightness, brightness + 1):
        pos = LURE_POS + offset
        if 0 <= pos < WIDTH:
            line[pos] = glow if offset else "*"
    for f in fish:
        if 0 <= f["x"] < WIDTH and line[f["x"]] in " .oO":
            line[f["x"]] = "<" if f["dir"] < 0 else ">"
    return "|" + "".join(line) + "| " + name


def main():
    fish = make_fish(8)
    print("~" * (WIDTH + 2))
    print("  The lure glows in the deep...")
    print("~" * (WIDTH + 2))
    for name, seq in PATTERNS.items():
        print(f"-- {name} --")
        for _ in range(2):
            for b in seq:
                step_fish(fish, b)
                print(render(fish, b, name))
                time.sleep(0.05)
    count = sum(1 for f in fish if f["near"])
    print("~" * (WIDTH + 2))
    print(f"{count} of {len(fish)} little fish came to nibble the light!")


if __name__ == "__main__":
    main()
