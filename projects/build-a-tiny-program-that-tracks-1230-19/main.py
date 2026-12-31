import math

SIZE = 21
STEPS = 12


def neighbors(r, c):
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < SIZE and 0 <= nc < SIZE:
            yield nr, nc


def show(grid, front):
    for r in range(SIZE):
        row = ""
        for c in range(SIZE):
            if (r, c) in front:
                row += "#"
            elif grid[r][c] >= 0:
                row += "o"
            else:
                row += "."
        print(row)


def main():
    grid = [[-1] * SIZE for _ in range(SIZE)]
    start = (SIZE // 2, SIZE // 2)
    grid[start[0]][start[1]] = 0
    front = {start}
    reached = 1
    history = []

    print("PULSE SPREAD TRACKER")
    print("# = wave front, o = already visited, . = untouched")
    print()

    for step in range(1, STEPS + 1):
        new_front = set()
        for r, c in front:
            for nr, nc in neighbors(r, c):
                if grid[nr][nc] < 0:
                    grid[nr][nc] = step
                    new_front.add((nr, nc))
        if not new_front:
            print("Pulse hit the edges. Done!")
            break
        front = new_front
        reached += len(front)

        avg_dist = sum(
            math.hypot(r - start[0], c - start[1]) for r, c in front
        ) / len(front)
        speed = avg_dist / step
        history.append((step, len(front), reached, avg_dist, speed))

        print(f"Step {step}: front={len(front)} reached={reached} "
              f"avg_dist={avg_dist:.2f} speed={speed:.2f} cells/step")

    print()
    show(grid, front)
    print()
    if history:
        speeds = [h[4] for h in history]
        print(f"Average speed: {sum(speeds) / len(speeds):.2f} cells/step")
        print(f"Fastest step: {max(history, key=lambda h: h[4])[0]}")
        print(f"Total cells reached: {reached} of {SIZE * SIZE}")


if __name__ == "__main__":
    main()
