import random
from collections import Counter

SIZE = 10
FRAMES = 2000
P_ON = 0.5

random.seed(42)


def make_frame():
    return [[1 if random.random() < P_ON else 0 for _ in range(SIZE)]
            for _ in range(SIZE)]


def find_patterns(g):
    found = []
    for i in range(SIZE):
        if all(g[i]):
            found.append("full row %d" % i)
        if all(g[r][i] for r in range(SIZE)):
            found.append("full column %d" % i)
    if all(g[i][i] for i in range(SIZE)):
        found.append("main diagonal")
    if all(g[i][SIZE - 1 - i] for i in range(SIZE)):
        found.append("anti diagonal")
    # 3x3 solid blocks
    for r in range(SIZE - 2):
        for c in range(SIZE - 2):
            if all(g[r + a][c + b] for a in range(3) for b in range(3)):
                found.append("3x3 blob at (%d,%d)" % (r, c))
    # 4x4 checkerboard
    for r in range(SIZE - 3):
        for c in range(SIZE - 3):
            base = g[r][c]
            if all(g[r + a][c + b] == (base ^ ((a + b) & 1))
                   for a in range(4) for b in range(4)):
                found.append("4x4 checkerboard at (%d,%d)" % (r, c))
    return found


def show(g):
    for row in g:
        print("  " + " ".join("#" if x else "." for x in row))


def kind(p):
    # strip coordinates / indices to get the pattern type
    words = p.split()
    out = []
    for w in words:
        if w.isdigit() or w.startswith("(") or w == "at":
            break
        out.append(w)
    return " ".join(out)


def main():
    print("=== Chromatophore Flash Simulator ===")
    print("Grid %dx%d, %d random frames\n" % (SIZE, SIZE, FRAMES))
    counts = Counter()
    best = None
    best_found = []
    for _ in range(FRAMES):
        g = make_frame()
        f = find_patterns(g)
        for p in f:
            counts[kind(p)] += 1
        if len(f) > len(best_found):
            best, best_found = g, f
    print("Accidental patterns spotted:")
    for name, n in counts.most_common():
        print("  %-22s x %d" % (name, n))
    if best is not None:
        print("\nMost pattern-packed frame (%d patterns):" % len(best_found))
        show(best)
        for p in best_found:
            print("  - " + p)


if __name__ == "__main__":
    main()
