# Nautilus vs cuttlebone buoyancy toy model (ASCII only, stdlib only)

SEAWATER = 1.025  # g/cm^3


def bar(value, lo=0.6, hi=1.4, width=40):
    frac = (value - lo) / (hi - lo)
    n = max(0, min(width, int(frac * width)))
    mark = int((SEAWATER - lo) / (hi - lo) * width)
    cells = ["#" if i < n else "." for i in range(width)]
    if 0 <= mark < width:
        cells[mark] = "|"
    return "".join(cells)


class Animal:
    def __init__(self, name, tissue_volume, tissue_density, shell_volume,
                 shell_mass, liquid_frac):
        self.name = name
        self.tissue_volume = tissue_volume
        self.tissue_density = tissue_density
        self.shell_volume = shell_volume
        self.shell_mass = shell_mass
        self.liquid_frac = liquid_frac

    def density(self):
        gas = self.shell_volume * (1 - self.liquid_frac)
        liquid = self.shell_volume * self.liquid_frac
        mass = (self.tissue_volume * self.tissue_density
                + self.shell_mass + liquid * SEAWATER)
        vol = self.tissue_volume + gas + liquid + self.shell_mass / 2.5
        return mass / vol

    def pump(self, delta):
        self.liquid_frac = max(0.0, min(1.0, self.liquid_frac + delta))

    def verdict(self):
        d = self.density()
        if d > SEAWATER + 0.005:
            return "sinks"
        if d < SEAWATER - 0.005:
            return "floats up"
        return "neutral"


def show(a, step):
    d = a.density()
    print("  %-10s step %d liquid %3d%%  density %.3f %-9s [%s]" % (
        a.name, step, int(round(a.liquid_frac * 100)), d,
        a.verdict(), bar(d)))


def main():
    print("Gas-and-liquid buoyancy: nautilus shell vs cuttlebone")
    print("Bar: # = density, | = seawater (%.3f)" % SEAWATER)
    print()
    n = Animal("Nautilus", 300, 1.06, 400, 60, 0.30)
    c = Animal("Cuttlefish", 300, 1.06, 150, 20, 0.50)
    # tune liquid so each starts slightly heavy
    n.liquid_frac = 0.20
    c.liquid_frac = 0.60
    print("Both start with some liquid in their shells.")
    for a in (n, c):
        show(a, 0)
    print()
    print("Both pump liquid in/out in 4 steps:")
    for step in range(1, 5):
        for a in (n, c):
            a.pump(0.15 if step % 2 else -0.15)
            show(a, step)
    print()
    print("Nautilus: big rigid chambers, gas is a large volume, fine tuning.")
    print("Cuttlebone: small porous plate, liquid moves through pores.")
    print("Same trick: trade liquid for gas to adjust density.")


if __name__ == "__main__":
    main()
