import random

random.seed(42)

LABELS = [
    (10, "bland water"),
    (25, "plain cracker"),
    (40, "mild honey"),
    (55, "fresh strawberry"),
    (70, "milk chocolate"),
    (85, "caramel candy"),
    (101, "pure sugar cube"),
]


def pressure_to_sweetness(pressure_kpa):
    """Map pressure (0-50 kPa) to a sweetness score (0-100) with a smoothstep curve."""
    p = max(0.0, min(50.0, pressure_kpa)) / 50.0
    curve = p * p * (3 - 2 * p)
    return round(curve * 100)


def taste_label(score):
    for limit, name in LABELS:
        if score < limit:
            return name
    return LABELS[-1][1]


def bar(score, width=12):
    filled = round(score / 100 * width)
    return "[" + "#" * filled + "." * (width - filled) + "]"


def main():
    print("=" * 60)
    print("   OCTOPUS SWEETNESS METER  (pressure -> taste)")
    print("=" * 60)
    print("%-7s %-11s %-6s %-16s %s" % ("Sucker", "Pressure", "Sweet", "Meter", "Taste"))
    print("-" * 60)

    scores = []
    for i in range(1, 9):
        pressure = random.uniform(0, 50)
        score = pressure_to_sweetness(pressure)
        scores.append(score)
        print("#%-6d %6.1f kPa  %-6d %-16s %s"
              % (i, pressure, score, bar(score), taste_label(score)))

    print("-" * 60)
    avg = sum(scores) / len(scores)
    best = scores.index(max(scores)) + 1
    worst = scores.index(min(scores)) + 1
    print("Average sweetness: %.1f (%s)" % (avg, taste_label(round(avg))))
    print("Sweetest sucker: #%d   Least sweet: #%d" % (best, worst))


if __name__ == "__main__":
    main()
