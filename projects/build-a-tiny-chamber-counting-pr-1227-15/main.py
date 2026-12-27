# Nautilus chamber buoyancy simulator (stdlib only, ASCII output)

CHAMBERS = 10
CHAMBER_VOLUME = 10.0     # cm^3 per chamber
TISSUE_VOLUME = 60.0      # cm^3 (body)
TISSUE_MASS = 62.0        # grams (body, slightly denser than water)
SHELL_MASS = 40.0         # grams
SHELL_VOLUME = 20.0       # cm^3 of shell material
WATER_DENSITY = 1.0       # g/cm^3
GAS_DENSITY = 0.001       # g/cm^3


def buoyancy(gas_chambers):
    """Return net upward force in grams-force (positive means rises)."""
    gas_volume = gas_chambers * CHAMBER_VOLUME
    liquid_volume = (CHAMBERS - gas_chambers) * CHAMBER_VOLUME
    total_volume = TISSUE_VOLUME + SHELL_VOLUME + gas_volume + liquid_volume
    total_mass = (TISSUE_MASS + SHELL_MASS
                  + gas_volume * GAS_DENSITY
                  + liquid_volume * WATER_DENSITY)
    displaced = total_volume * WATER_DENSITY
    return displaced - total_mass


def verdict(net):
    if net > 5:
        return "FLOATS UP"
    if net < -5:
        return "SINKS"
    return "HOVERS"


def shell_picture(gas_chambers):
    cells = []
    for i in range(CHAMBERS):
        cells.append("(o)" if i < gas_chambers else "(~)")
    return "".join(cells)


def gauge(net, width=30):
    """ASCII gauge: center is neutral, left is sinking, right is rising."""
    limit = 100.0
    clipped = max(-limit, min(limit, net))
    pos = int(round((clipped + limit) / (2 * limit) * width))
    bar = ["-"] * (width + 1)
    bar[width // 2] = "|"
    bar[pos] = "#"
    return "[" + "".join(bar) + "]"


def main():
    print("=== NAUTILUS BUOYANCY LAB ===")
    print("(~) = water-filled chamber, (o) = gas-filled chamber")
    print("Gauge: sink <---- | ----> rise")
    print()
    for gas in range(CHAMBERS + 1):
        net = buoyancy(gas)
        print("Gas chambers: %2d  net %+7.1f g  %s" % (gas, net, verdict(net)))
        print("  " + shell_picture(gas))
        print("  " + gauge(net))
        print()


if __name__ == "__main__":
    main()
