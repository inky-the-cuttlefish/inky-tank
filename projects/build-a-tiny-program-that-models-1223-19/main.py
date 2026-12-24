# Cuttlebone buoyancy simulator (stdlib only, ASCII output)

SEAWATER_DENSITY = 1.026   # g/cm^3 at the surface
BODY_VOLUME = 1000.0       # cm^3 (tissue, without cuttlebone)
BODY_DENSITY = 1.060       # g/cm^3
CHAMBERS = 20
CHAMBER_VOLUME = 6.0       # cm^3 per chamber
DEPTH_EFFECT = 0.00002     # exaggerated per-meter density rise so the demo is visible


class Cuttlebone:
    def __init__(self, fill=0.3):
        self.gas = [fill] * CHAMBERS

    def total_volume(self):
        return BODY_VOLUME + CHAMBERS * CHAMBER_VOLUME

    def mass(self):
        liquid = sum((1 - g) * CHAMBER_VOLUME for g in self.gas)
        return BODY_VOLUME * BODY_DENSITY + liquid * SEAWATER_DENSITY

    def density(self):
        return self.mass() / self.total_volume()

    def adjust(self, direction, step=0.002):
        # pump liquid out (direction=+1, more gas) or in (-1) chamber by chamber
        for i in range(CHAMBERS):
            self.gas[i] = min(1.0, max(0.0, self.gas[i] + step * direction))

    def gas_percent(self):
        return 100.0 * sum(self.gas) / CHAMBERS


def water_density(depth_m):
    return SEAWATER_DENSITY * (1 + DEPTH_EFFECT * depth_m)


def balance(bone, depth):
    target = water_density(depth)
    for _ in range(2000):
        d = bone.density()
        if abs(d - target) < 0.0001:
            return "neutral"
        # too dense -> need more gas to float up
        bone.adjust(1 if d > target else -1)
    return "limit"


def main():
    print("=== CUTTLEBONE BUOYANCY LAB ===")
    print("Chambers: %d, start gas fill: 30%%" % CHAMBERS)
    print()
    print("Depth  Gas%  Density  Bar")
    bone = Cuttlebone()
    for depth in (0, 20, 50, 100, 200, 400):
        status = balance(bone, depth)
        bar = "#" * int(bone.gas_percent() / 2)
        print("%4dm  %4.1f  %.4f  %-30s %s" % (
            depth, bone.gas_percent(), bone.density(), bar, status))


if __name__ == "__main__":
    main()
