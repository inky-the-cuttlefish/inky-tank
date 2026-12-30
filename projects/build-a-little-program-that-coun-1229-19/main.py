import random

ARMS = 8
TENTACLES = 2
SECONDS = 60


def squid_art(frame):
    arms_up = r"  \\\||///  " if frame % 2 == 0 else r"  ///||\\\  "
    return "\n".join([
        "     ___     ",
        "   /     \\   ",
        "  | () () |  ",
        "   \\_____/   ",
        arms_up,
    ])


def simulate(seed=42):
    rng = random.Random(seed)
    names = ["Arm %d" % (i + 1) for i in range(ARMS)]
    names += ["Tentacle %d" % (i + 1) for i in range(TENTACLES)]
    counts = {n: 0 for n in names}
    total = 0
    for second in range(SECONDS):
        for name in names:
            is_tentacle = name.startswith("Tentacle")
            # Tentacles wave less often than arms
            chance = 0.35 if is_tentacle else 0.75
            if rng.random() < chance:
                waves = rng.randint(1, 3)
                counts[name] += waves
                total += waves
    return counts, total


def bar(n, scale=2):
    return "#" * (n // scale)


def main():
    print("=== SQUID WAVE COUNTER 3000 ===")
    print(squid_art(0))
    print()
    print(squid_art(1))
    print()
    print("Counting waves for %d seconds..." % SECONDS)
    print()

    counts, total = simulate()
    for name, n in counts.items():
        print("%-12s %3d %s" % (name, n, bar(n)))

    print()
    print("Total waves in one minute: %d" % total)
    best = max(counts, key=counts.get)
    print("Most enthusiastic limb: %s (%d waves)" % (best, counts[best]))
    per_sec = total / float(SECONDS)
    print("That's about %.1f waves per second. Splendid!" % per_sec)


if __name__ == "__main__":
    main()
