import random

# Rough, illustrative uptake rates (mg ammonia per plant per day).
# These are fun estimates, not lab data.
PLANTS = {
    "Hornwort":     0.90,
    "Water Sprite": 0.80,
    "Java Fern":    0.35,
    "Anubias":      0.25,
    "Amazon Sword": 0.60,
    "Duckweed":     1.00,
}

# How many of each plant are in the imaginary tank.
TANK = {
    "Hornwort":     3,
    "Water Sprite": 2,
    "Java Fern":    4,
    "Anubias":      2,
    "Amazon Sword": 1,
    "Duckweed":     5,
}


def bubble_rain(rows=6, width=40, seed=7):
    rng = random.Random(seed)
    count = 0
    print("Bubbles rising in the tank:")
    print("+" + "-" * width + "+")
    for _ in range(rows):
        line = [" "] * width
        for i in range(width):
            if rng.random() < 0.12:
                line[i] = rng.choice(["o", "O", "."])
                count += 1
        print("|" + "".join(line) + "|")
    print("+" + "~" * width + "+")
    return count


def graph(bubbles):
    print()
    print("Ammonia absorption per day (mg), each # = 0.25 mg")
    print("-" * 52)
    total = 0.0
    # More bubbles = slightly more oxygen = tiny bonus (capped).
    bonus = 1.0 + min(bubbles, 100) / 1000.0
    for name, rate in PLANTS.items():
        n = TANK[name]
        amount = rate * n * bonus
        total += amount
        bar = "#" * int(round(amount / 0.25))
        print("%-13s x%d | %-20s %.2f" % (name, n, bar, amount))
    print("-" * 52)
    print("Total plant appetite: %.2f mg/day" % total)


def main():
    print("=== TINY BUBBLE COUNTER ===")
    bubbles = bubble_rain()
    print("Bubbles counted: %d" % bubbles)
    graph(bubbles)


if __name__ == "__main__":
    main()
