import math
import random

random.seed(7)

WIDTH, HEIGHT = 60, 20


def simulate(steps=60):
    """Charged particle curving in a magnetic field, slowing as it loses energy."""
    x, y = 2.0, HEIGHT / 2.0
    speed = 1.6
    angle = 0.0
    curvature = 0.05
    track = []
    depths = []
    for t in range(steps):
        track.append((x, y, t))
        depths.append(y)
        angle += curvature * (1.0 + t / 30.0)  # tighter curl as it slows
        x += speed * math.cos(angle)
        y += speed * math.sin(angle) * 0.6
        speed *= 0.975
        if random.random() < 0.08:  # random small kink from collisions
            angle += random.uniform(-0.2, 0.2)
        if not (0 <= x < WIDTH and 0 <= y < HEIGHT):
            break
    return track, depths


def draw_chamber(track):
    grid = [[" "] * WIDTH for _ in range(HEIGHT)]
    # background liquid bubbles
    for _ in range(40):
        grid[random.randrange(HEIGHT)][random.randrange(WIDTH)] = "."
    for x, y, t in track:
        ix, iy = int(x), int(y)
        if 0 <= ix < WIDTH and 0 <= iy < HEIGHT:
            grid[iy][ix] = "o" if t % 3 else "O"
    print("+" + "-" * WIDTH + "+")
    for row in grid:
        print("|" + "".join(row) + "|")
    print("+" + "-" * WIDTH + "+")


def draw_depth(depths):
    print("\nDEPTH OVER TIME (longer bar = deeper)")
    for t, d in enumerate(depths):
        if t % 3:
            continue
        bar = "#" * int(d)
        print("t=%02d |%-*s| %4.1f" % (t, HEIGHT, bar, d))


def main():
    print("=== TINY BUBBLE CHAMBER ===")
    track, depths = simulate()
    draw_chamber(track)
    draw_depth(depths)


if __name__ == "__main__":
    main()
