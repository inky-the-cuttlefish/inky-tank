import random

random.seed(7)

WIDTH = 50
THRESHOLD = 0.30  # oxygen level below which the drug switches on
STEPS = 12


def make_oxygen_map(width):
    """Oxygen level per cell: high in healthy tissue, low in a 'tumor' core."""
    o2 = []
    for x in range(width):
        base = 0.9
        if 20 <= x <= 32:
            dist = abs(x - 26)
            base = 0.08 + 0.05 * dist
        base += random.uniform(-0.03, 0.03)
        o2.append(max(0.0, min(1.0, base)))
    return o2


def draw_tissue(o2):
    chars = []
    for v in o2:
        if v < THRESHOLD:
            chars.append("#")  # hypoxic
        elif v < 0.6:
            chars.append("+")
        else:
            chars.append(".")
    return "".join(chars)


def draw_bubbles(bubbles, width):
    row = [" "] * width
    for b in bubbles:
        row[b["x"]] = "O" if b["on"] else "o"
    return "".join(row)


def main():
    o2 = make_oxygen_map(WIDTH)
    bubbles = [{"x": random.randint(0, 8), "on": False} for _ in range(8)]
    released = 0

    print("=== Oxygen-Sensing Bubble Simulator ===")
    print("Tissue: . = oxygen-rich, + = mild, # = hypoxic (tumor)")
    print("Bubbles: o = drug OFF, O = drug ON")
    print()
    print("      " + draw_tissue(o2))

    for step in range(1, STEPS + 1):
        for b in bubbles:
            b["x"] = min(WIDTH - 1, b["x"] + random.randint(1, 4))
            was_on = b["on"]
            b["on"] = o2[b["x"]] < THRESHOLD
            if b["on"] and not was_on:
                released += 1
        print("t=%2d  %s" % (step, draw_bubbles(bubbles, WIDTH)))

    on_now = sum(1 for b in bubbles if b["on"])
    print()
    print("Drug release events: %d" % released)
    print("Bubbles currently ON: %d of %d" % (on_now, len(bubbles)))
    if released:
        print("The bubbles only fired inside the low-oxygen zone!")
    else:
        print("No bubble hit the tumor this time.")


if __name__ == "__main__":
    main()
