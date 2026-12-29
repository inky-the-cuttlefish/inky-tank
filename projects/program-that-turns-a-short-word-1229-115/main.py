import random

WORD = "babylon"

VERT = ["v", "|", "Y"]
HORIZ = ["-", "=", ">"]
DIAG = ["/", "\\", "<"]


def letter_pattern(ch, rows=5, cols=4):
    """Build a deterministic wedge grid for a letter."""
    rng = random.Random(ord(ch.lower()) * 7919)
    grid = []
    for _ in range(rows):
        row = []
        for _ in range(cols):
            roll = rng.random()
            if roll < 0.25:
                row.append(rng.choice(VERT))
            elif roll < 0.45:
                row.append(rng.choice(HORIZ))
            elif roll < 0.60:
                row.append(rng.choice(DIAG))
            else:
                row.append(" ")
        grid.append(row)
    return grid


def build_tablet(word):
    letters = [c for c in word if c.isalpha()]
    patterns = [letter_pattern(c) for c in letters]
    lines = []
    for r in range(5):
        lines.append(" : ".join("".join(p[r]) for p in patterns))
    return lines


def print_tablet(word):
    lines = build_tablet(word)
    inner = max(len(l) for l in lines) + 2
    print("  " + "_" * inner)
    print(" /" + "~" * inner + "\\")
    for line in lines:
        print(" |" + (" " + line).ljust(inner) + "|")
    print(" \\" + "_" * inner + "/")


def main():
    print("Pressing the word '" + WORD + "' into wet clay...")
    print()
    print_tablet(WORD)
    print()
    print("The scribe lets it dry in the sun. Tablet complete!")


if __name__ == "__main__":
    main()
