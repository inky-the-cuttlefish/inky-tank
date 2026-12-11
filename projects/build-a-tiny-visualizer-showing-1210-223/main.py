import random
import time

W, H = 40, 12
STEPS = 60
random.seed(7)

ASH, LIME, CRYSTAL, EMPTY = ".", "o", "#", " "


def make_grid():
    g = [[EMPTY] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            r = random.random()
            if r < 0.25:
                g[y][x] = ASH
            elif r < 0.40:
                g[y][x] = LIME
    return g


def neighbors(x, y):
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if (dx or dy) and 0 <= x + dx < W and 0 <= y + dy < H:
                yield x + dx, y + dy


def drift(g):
    # loose particles wander one step at random; crystals stay put
    new = [row[:] for row in g]
    for y in range(H):
        for x in range(W):
            c = g[y][x]
            if c in (ASH, LIME) and new[y][x] == c:
                nx = x + random.choice((-1, 0, 1))
                ny = y + random.choice((-1, 0, 1))
                if 0 <= nx < W and 0 <= ny < H and new[ny][nx] == EMPTY:
                    new[y][x] = EMPTY
                    new[ny][nx] = c
    return new


def react(g):
    # ash next to lime turns into crystal and uses up that lime;
    # ash next to existing crystal may also be cemented
    new = [row[:] for row in g]
    for y in range(H):
        for x in range(W):
            if g[y][x] != ASH:
                continue
            nbrs = list(neighbors(x, y))
            limes = [(nx, ny) for nx, ny in nbrs if new[ny][nx] == LIME]
            crystals = [1 for nx, ny in nbrs if g[ny][nx] == CRYSTAL]
            if limes and random.random() < 0.5:
                lx, ly = random.choice(limes)
                new[ly][lx] = EMPTY
                new[y][x] = CRYSTAL
            elif crystals and random.random() < 0.2:
                new[y][x] = CRYSTAL
    return new


def render(g, step):
    count = lambda ch: sum(row.count(ch) for row in g)
    lines = ["+" + "-" * W + "+"]
    lines += ["|" + "".join(r) + "|" for r in g]
    lines.append("+" + "-" * W + "+")
    lines.append(f"step {step:2d}  ash {count(ASH):3d}  lime {count(LIME):3d}  crystal {count(CRYSTAL):3d}")
    return "\n".join(lines)


def main():
    g = make_grid()
    for step in range(STEPS + 1):
        print("\033[H\033[J" + render(g, step))
        time.sleep(0.08)
        g = react(drift(g))
    print("Ash + lime = cementing crystals. Done!")


if __name__ == "__main__":
    main()
