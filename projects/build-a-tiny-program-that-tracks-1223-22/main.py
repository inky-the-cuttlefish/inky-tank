import random

random.seed(7)

WIDTH = 20
TANK_W = 12


def bar(value, width=WIDTH):
    value = max(0, min(100, value))
    filled = int(round(value / 100 * width))
    return "[" + "#" * filled + "." * (width - filled) + "] " + str(value).rjust(3) + "%"


def mood(calm, fullness):
    if calm > 75 and fullness > 75:
        return "Zen master. The fish are living their best life."
    if calm > 75:
        return "Peaceful, but the tank could use a top-up."
    if fullness > 75:
        return "Plenty of water, but things feel a bit choppy."
    if calm < 30 and fullness < 30:
        return "Yikes. Low water and high drama. Time for a reset!"
    return "Pretty average fishy day."


EVENTS = [
    ("Added fresh water", 0, 25),
    ("Bubbler turned on", 10, 0),
    ("Cat stares at tank", -20, 0),
    ("Water evaporates", 0, -15),
    ("Soft music plays", 15, 0),
    ("Kid taps the glass", -25, -5),
    ("Plant added", 12, 3),
    ("Big water change", 5, 20),
    ("Lights dimmed", 18, 0),
    ("Leaky corner found", -5, -20),
]


def make_row():
    row = ""
    while len(row) < TANK_W:
        piece = random.choice(["~", "~", "~", "o", " ", "<><"])
        row += piece
    return row[:TANK_W].ljust(TANK_W)


def draw_tank(fullness):
    rows = 5
    water_rows = int(round(max(0, min(100, fullness)) / 100 * rows))
    lines = []
    for r in range(rows):
        level_from_bottom = rows - r
        if level_from_bottom <= water_rows:
            fill = make_row()
        else:
            fill = " " * TANK_W
        lines.append("|" + fill + "|")
    lines.append("+" + "-" * TANK_W + "+")
    return "\n".join(lines)


def main():
    calm = 50
    fullness = 50
    print("=== TANK TRACKER: Calm and Fullness ===")
    for step in range(1, 9):
        name, dc, df = random.choice(EVENTS)
        calm = max(0, min(100, calm + dc))
        fullness = max(0, min(100, fullness + df))
        print()
        print("Step %d: %s" % (step, name))
        print(draw_tank(fullness))
        print("Calm     " + bar(calm))
        print("Fullness " + bar(fullness))
        print("Mood: " + mood(calm, fullness))


if __name__ == "__main__":
    main()
