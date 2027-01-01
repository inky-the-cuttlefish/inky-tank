# Cuttlebone buoyancy simulator (stdlib only, ASCII output)

CHAMBERS = 6
CAPACITY = 10.0
MAX_DEPTH = 30.0

def fill_fraction(water):
    return sum(water) / (CAPACITY * CHAMBERS)

def net_force(water):
    """Positive = rises, negative = sinks. Neutral at 50% fill."""
    return (0.5 - fill_fraction(water)) * 2.0

def pump(water, target_fill, rate=1.5):
    """Move water in or out, spread evenly across chambers."""
    current = fill_fraction(water)
    direction = 1 if target_fill > current else -1
    needed = abs(target_fill - current) * CAPACITY * CHAMBERS
    budget = min(rate, needed)
    per = budget / CHAMBERS
    for i in range(CHAMBERS):
        water[i] = max(0.0, min(CAPACITY, water[i] + direction * per))

def gauge(depth):
    width = 40
    pos = int(depth / MAX_DEPTH * (width - 1))
    pos = max(0, min(width - 1, pos))
    return "|" + " " * pos + "@" + " " * (width - 1 - pos) + "|"

def chambers_view(water):
    bars = []
    for w in water:
        level = int(round(w / CAPACITY * 5))
        level = max(0, min(5, level))
        bars.append("[" + "~" * level + "." * (5 - level) + "]")
    return "".join(bars)

def main():
    water = [5.0] * CHAMBERS
    depth = 2.0
    velocity = 0.0
    # (start step, target depth)
    plan = [(0, 20.0), (25, 8.0), (50, 14.0)]
    target = plan[0][1]
    print("CUTTLEBONE BUOYANCY SIMULATOR")
    print("surface |" + "-" * 40 + "| deep")
    for t in range(75):
        for start, tgt in plan:
            if t == start:
                target = tgt
        err = target - depth
        if abs(err) < 0.7 and abs(velocity) < 0.3:
            action = "Hover"
            goal = 0.5
        elif err > 0:
            action = "Sink"
            goal = 0.5 + min(0.3, err / 40 + 0.05) - velocity * 0.05
        else:
            action = "Rise"
            goal = 0.5 - min(0.3, -err / 40 + 0.05) - velocity * 0.05
        goal = max(0.0, min(1.0, goal))
        pump(water, goal)
        velocity = velocity * 0.8 - net_force(water) * 0.6
        depth = max(0.0, min(MAX_DEPTH, depth + velocity))
        if t % 3 == 0:
            print("t=%02d %s %s d=%.1fm" % (t, gauge(depth), chambers_view(water), depth))
            print("      target=%.0fm action: %s" % (target, action))

if __name__ == "__main__":
    main()
