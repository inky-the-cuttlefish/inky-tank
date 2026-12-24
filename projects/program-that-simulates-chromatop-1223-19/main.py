import random

random.seed(7)

# Each patch: (name, RGB color of the seafloor)
PATCHES = [
    ("sand",       (214, 190, 140)),
    ("seaweed",    (40, 120, 60)),
    ("coral",      (230, 100, 90)),
    ("dark rock",  (60, 60, 70)),
    ("pebbles",    (140, 140, 130)),
    ("kelp shade", (70, 90, 40)),
]

TOLERANCE = 12        # max color distance counted as "matched"
STEP_MS = 10          # simulation tick in milliseconds
MAX_MS = 2000         # give up after this long


def distance(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5


def step_toward(cur, target, speed):
    """Move each channel a fraction of the way to the target, plus jitter."""
    out = []
    for c, t in zip(cur, target):
        jitter = random.uniform(-1.5, 1.5)
        out.append(c + (t - c) * speed + jitter)
    return tuple(out)


def match_time(start, target, speed):
    cur = start
    t = 0
    while t < MAX_MS:
        if distance(cur, target) <= TOLERANCE:
            return t, cur
        cur = step_toward(cur, target, speed)
        t += STEP_MS
    return None, cur


def bar(ms, scale=10):
    if ms is None:
        return "#" * 80 + "> timeout"
    return "#" * max(1, int(ms / scale))


def main():
    speed = 0.12  # how quickly the chromatophores expand/contract
    current = (128.0, 128.0, 128.0)
    results = []
    print("=== Chromatophore Color-Match Simulator ===")
    print("Skin starts neutral gray. Speed factor: %.2f\n" % speed)
    print("%-12s %-10s %s" % ("patch", "time(ms)", "timeline"))
    print("-" * 60)
    for name, color in PATCHES:
        ms, current = match_time(current, color, speed)
        results.append((name, ms))
        label = "timeout" if ms is None else str(ms)
        print("%-12s %-10s %s" % (name, label, bar(ms)))
    print("-" * 60)
    done = [(n, m) for n, m in results if m is not None]
    if done:
        total = sum(m for _, m in done)
        fastest = min(done, key=lambda r: r[1])
        slowest = max(done, key=lambda r: r[1])
        print("Total camouflage time: %d ms" % total)
        print("Fastest: %s (%d ms)" % fastest)
        print("Slowest: %s (%d ms)" % slowest)
        print("Average: %.0f ms" % (total / len(done)))
    else:
        print("Inky never matched anything. Awkward.")


if __name__ == "__main__":
    main()
