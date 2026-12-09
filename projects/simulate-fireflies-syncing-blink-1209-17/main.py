import math
import random

random.seed(7)

N = 40
K = 1.6
DT = 0.05
STEPS = 400
PRINT_EVERY = 5
WIDTH = 40

phases = [random.uniform(0, 2 * math.pi) for _ in range(N)]
freqs = [random.gauss(2 * math.pi, 0.4) for _ in range(N)]


def order_parameter(ph):
    c = sum(math.cos(p) for p in ph) / len(ph)
    s = sum(math.sin(p) for p in ph) / len(ph)
    return math.hypot(c, s), math.atan2(s, c)


def step(ph):
    r, psi = order_parameter(ph)
    new = []
    for p, w in zip(ph, freqs):
        dp = w + K * r * math.sin(psi - p)
        new.append((p + dp * DT) % (2 * math.pi))
    return new


def render(ph, t):
    flashing = 0
    row = []
    for p in ph:
        d = min(p, 2 * math.pi - p)
        if d < 0.5:
            row.append("*")
            flashing += 1
        else:
            row.append(".")
    r, _ = order_parameter(ph)
    bar = "#" * int(r * WIDTH)
    print("t=%5.2f  %s" % (t, "".join(row)))
    print("  sync r=%.2f |%-*s|  flashing: %d/%d" % (r, WIDTH, bar, flashing, N))
    print()
    return r


def main():
    global phases
    print("=== Firefly Sync (Kuramoto model) ===")
    print("N=%d fireflies, coupling K=%.1f" % (N, K))
    print("'*' = blinking, '.' = dark")
    print()
    r = 0.0
    for i in range(STEPS + 1):
        t = i * DT
        if i % PRINT_EVERY == 0:
            r = render(phases, t)
        phases = step(phases)
    if r > 0.8:
        print("The fireflies are blinking in unison!")
    else:
        print("Only partial sync (r=%.2f)." % r)


if __name__ == "__main__":
    main()
