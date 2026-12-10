import random

random.seed(7)

BAR_WIDTH = 30
GLOW_FACES = [
    ("dim ember", 1),
    ("soft candle", 2),
    ("warm lantern", 3),
    ("bright star", 5),
    ("supernova", 8),
]


def bar(energy, maximum):
    filled = int(BAR_WIDTH * energy / maximum)
    return "[" + "#" * filled + "." * (BAR_WIDTH - filled) + "]"


def mood(energy):
    if energy > 75:
        return "Radiant and unstoppable!"
    if energy > 50:
        return "Still shining nicely."
    if energy > 25:
        return "Flickering a little..."
    if energy > 0:
        return "Running on sparkle fumes."
    return "Lights out. Time to recharge!"


def main():
    maximum = 100
    energy = maximum
    minute = 0
    total_glow = 0

    print("=== GLOW ENERGY TRACKER ===")
    print("Watch your energy drain while you glow.\n")

    while energy > 0:
        minute += 10
        name, cost = random.choice(GLOW_FACES)
        drain = cost * random.randint(1, 3)
        energy = max(0, energy - drain)
        total_glow += cost

        print("t+%3d min | %-12s | %3s" % (minute, name, "-" + str(drain)))
        print("  %s %3d%%" % (bar(energy, maximum), energy))
        print("  " + mood(energy))
        print()

    hours = minute / 60.0
    print("=== SUMMARY ===")
    print("You glowed for %.1f hours." % hours)
    print("Total glow intensity points: %d" % total_glow)
    if total_glow > 100:
        print("Verdict: You were basically a small sun.")
    elif total_glow > 60:
        print("Verdict: A very respectable glow.")
    else:
        print("Verdict: A gentle, cozy shimmer.")


if __name__ == "__main__":
    main()
