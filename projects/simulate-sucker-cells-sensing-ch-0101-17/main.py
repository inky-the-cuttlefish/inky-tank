import random

random.seed(8)  # fixed seed so the output is repeatable

SNACKS = {
    "crab":       {"salty": 7, "sweet": 2, "umami": 9},
    "clam":       {"salty": 6, "sweet": 3, "umami": 7},
    "shrimp":     {"salty": 5, "sweet": 4, "umami": 8},
    "seaweed":    {"salty": 3, "sweet": 5, "umami": 2},
    "sea pickle": {"salty": 4, "sweet": 1, "umami": 3},
    "old boot":   {"salty": 1, "sweet": 0, "umami": 0},
}

# each sucker type is tuned to different chemicals
SUCKER_PREFS = {"salty": 0.8, "sweet": 0.5, "umami": 1.2}

NUM_SUCKERS = 12


def sense(snack, distance):
    """Return total tickle score for one snack across all suckers."""
    total = 0.0
    for _ in range(NUM_SUCKERS):
        for chem, amount in SNACKS[snack].items():
            signal = amount * SUCKER_PREFS[chem] / (1 + distance)
            signal *= random.uniform(0.7, 1.3)  # noisy cells
            total += signal
    return total


def tickle_label(score):
    if score > 80:
        return "WIGGLE WIGGLE!"
    if score > 60:
        return "tickle tickle"
    if score > 30:
        return "mild tingle"
    return "meh"


def main():
    print("=== Octopus Arm Sucker Sensor ===")
    print("Suckers on duty: %d" % NUM_SUCKERS)
    print()

    results = []
    for snack in SNACKS:
        distance = random.randint(1, 5)
        score = sense(snack, distance)
        results.append((score, snack, distance))

    results.sort(reverse=True)

    for score, snack, dist in results:
        bar = "~" * int(score / 5)
        print("%-11s dist=%d %6.1f %s" % (snack, dist, score, bar))
        print("            -> %s" % tickle_label(score))

    best = results[0]
    print()
    print("Tentacles reach for the %s first!" % best[1])


if __name__ == "__main__":
    main()
