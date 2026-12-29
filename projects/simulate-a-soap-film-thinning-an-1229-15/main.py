import random

random.seed(7)

POP_THRESHOLD = 0.10   # film thickness (arbitrary units) where it pops
START = 1.00
CELLS = 12             # film is split into vertical slices, top to bottom
WIDTH = 40
MAX_TICKS = 200
SHOW_EVERY = 3


def make_film():
    # Thicker at the bottom because of gravity pooling
    return [START * (0.8 + 0.4 * i / (CELLS - 1)) for i in range(CELLS)]


def step(film):
    new = film[:]
    for i in range(CELLS):
        # Evaporation, stronger on thinner parts
        base = random.uniform(0.005, 0.03)
        loss = base * (1.0 + (1.0 - min(film[i], 1.0)))
        # Gravity drainage: top loses more, passes liquid downward
        drain = 0.02 * (1.0 - i / CELLS)
        new[i] -= loss + drain
        if i + 1 < CELLS:
            new[i + 1] += drain * 0.6
    return new


def bar(value):
    n = max(0, int(value / 1.4 * WIDTH))
    return "#" * n


def show(tick, film):
    print("--- tick %d ---" % tick)
    for i, t in enumerate(film):
        flag = " <-- thin!" if t < POP_THRESHOLD * 2 else ""
        print("%2d |%-*s| %.2f%s" % (i, WIDTH, bar(t), t, flag))


def main():
    film = make_film()
    tick = 0
    print("A soap bubble floats in the air...")
    while tick < MAX_TICKS:
        popped = [i for i, t in enumerate(film) if t < POP_THRESHOLD]
        if tick % SHOW_EVERY == 0 or popped:
            show(tick, film)
        if popped:
            print()
            print("   .  *  .   *   .")
            print(" *   . POP! .  *")
            print("   .  *  .   *   .")
            print("Slice %d fell below %.2f and the film burst at tick %d!"
                  % (popped[0], POP_THRESHOLD, tick))
            return
        film = step(film)
        tick += 1
    print("The bubble survived %d ticks!" % MAX_TICKS)


main()
