# Buoyancy comparison: nautilus chambers vs cuttlebone
# Simplified toy model, not real biology data.

SEAWATER = 1.026  # g/cm3
BODY_TISSUE = 1.06  # g/cm3 (approx. soft tissue)
LO, HI = 0.80, 1.20


def density(total_mass, total_volume):
    return total_mass / total_volume


def bar(value, lo=LO, hi=HI, width=40):
    pos = int((value - lo) / (hi - lo) * width)
    pos = max(0, min(width, pos))
    sea = int((SEAWATER - lo) / (hi - lo) * width)
    line = ["-"] * (width + 1)
    line[sea] = "|"
    line[pos] = "O"
    return "".join(line)


def verdict(d):
    if abs(d - SEAWATER) < 0.01:
        return "neutral (hovering)"
    return "sinks" if d > SEAWATER else "floats up"


def nautilus(liquid_fraction):
    # Shell chambers: gas + liquid, liquid pumped out via siphuncle.
    body_vol = 800.0
    body_mass = body_vol * BODY_TISSUE
    shell_vol = 250.0
    shell_solid_vol = 40.0
    shell_solid_mass = shell_solid_vol * 2.7
    chamber_vol = shell_vol - shell_solid_vol
    liquid_mass = chamber_vol * liquid_fraction * SEAWATER
    mass = body_mass + shell_solid_mass + liquid_mass
    return density(mass, body_vol + shell_vol)


def cuttlebone(liquid_fraction):
    # Porous cuttlebone: thin plates with gas/liquid in slits.
    body_vol = 800.0
    body_mass = body_vol * BODY_TISSUE
    bone_vol = 150.0
    bone_solid_vol = 20.0
    bone_solid_mass = bone_solid_vol * 2.6
    pore_vol = bone_vol - bone_solid_vol
    liquid_mass = pore_vol * liquid_fraction * SEAWATER
    mass = body_mass + bone_solid_mass + liquid_mass
    return density(mass, body_vol + bone_vol)


def show(title, fn):
    print(title)
    for pct in range(0, 101, 10):
        d = fn(pct / 100)
        print(f"  liquid {pct:3d}% {bar(d)} {d:.3f} {verdict(d)}")
    print()


def main():
    print("=== BUOYANCY LAB: Nautilus vs Cuttlefish ===")
    print(f"Scale: {LO} ... | = seawater ... {HI}\n")
    show("Nautilus (siphuncle pumps liquid in/out of chambers)", nautilus)
    show("Cuttlefish (liquid fills/empties cuttlebone slits)", cuttlebone)
    print("Both animals trade gas for liquid to hover; the nautilus")
    print("uses big chambers, the cuttlebone uses many tiny slits.")


main()
