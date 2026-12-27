import random

random.seed(7)

CHAMBERS = 10
WATER_DENSITY = 1.00
BODY_DENSITY = 1.06      # tissue density without gas
GAS_EFFECT = 0.012       # density drop per gas-filled chamber


def density(gas_chambers):
    return BODY_DENSITY - GAS_EFFECT * gas_chambers


def bar(gas):
    # '#' = gas-filled, '~' = liquid-filled
    return "[" + "#" * gas + "~" * (CHAMBERS - gas) + "]"


def depth_row(depth, max_depth=20, width=40):
    pos = int(depth / max_depth * (width - 1))
    pos = max(0, min(width - 1, pos))
    return "|" + " " * pos + "<>=<" + " " * max(0, width - pos - 4) + "|"


def main():
    gas = 3
    depth = 10.0
    velocity = 0.0
    target = 12.0

    print("CUTTLEBONE BUOYANCY SIMULATOR")
    print("Chambers: # = gas, ~ = liquid")
    print("Goal: hover at depth %.1f m" % target)
    print("-" * 60)

    for step in range(1, 26):
        error = depth - target  # positive = too deep
        if error > 0.8 and velocity >= -0.2:
            action = "add gas (rise)"
            gas = min(CHAMBERS, gas + 1)
        elif error < -0.8 and velocity <= 0.2:
            action = "release gas (sink)"
            gas = max(0, gas - 1)
        else:
            action = "hold steady"

        # Net force from density difference (denser than water sinks), with drag
        net = (density(gas) - WATER_DENSITY) * 4.0
        net += random.uniform(-0.05, 0.05)  # little currents
        velocity = velocity * 0.6 + net
        depth += velocity
        depth = max(0.0, min(20.0, depth))

        print("t=%02d %s depth=%.2fm v=%+.2f" % (step, bar(gas), depth, velocity))
        print("     %s  %s" % (depth_row(depth), action))

    print("-" * 60)
    print("Final depth %.2f m (goal %.1f m), %d/%d chambers gas-filled"
          % (depth, target, gas, CHAMBERS))


if __name__ == "__main__":
    main()
