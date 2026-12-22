# Cuttlebone buoyancy simulator (stdlib only, ASCII output)

SEAWATER = 1.025   # g/cm^3
TISSUE = 1.060     # g/cm^3, body without cuttlebone, simplified
BONE_FRAC = 0.09   # cuttlebone ~9% of body volume
LIQUID = 1.0       # density of liquid in chambers
CHAMBERS = 10
IMPLODE_ATM = 24.0 # real cuttlebone fails around 200-250 m (~21-26 atm)

def pressure(depth_m):
    return 1.0 + depth_m / 10.0

def body_density(gas_fraction):
    # gas is nearly massless; liquid-filled part of the bone adds mass
    mass = TISSUE * (1 - BONE_FRAC) + LIQUID * BONE_FRAC * (1 - gas_fraction)
    return mass  # body volume = 1.0

def needed_gas_fraction():
    lo, hi = 0.0, 1.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if body_density(mid) > SEAWATER:
            lo = mid  # too dense, need more gas
        else:
            hi = mid
    return (lo + hi) / 2

def draw_bone(gas_fraction):
    n = round(gas_fraction * CHAMBERS)
    return "".join("[ o ]" if i < n else "[~~~]" for i in range(CHAMBERS)), n

def main():
    print("=== CUTTLEBONE BUOYANCY LAB ===")
    print("o = gas-filled chamber, ~ = liquid-filled chamber\n")
    target = needed_gas_fraction()
    print("Neutral buoyancy needs about %d%% gas fill." % round(target * 100))
    print("The cuttlefish pumps liquid in/out to hold this fill as depth changes.\n")
    for depth in (0, 20, 100, 200, 300):
        atm = pressure(depth)
        print("Depth %3d m | %5.1f atm" % (depth, atm))
        print(" " * (depth // 10) + "<(@)==<  (cuttlefish)")
        bone, n = draw_bone(target)
        print(bone)
        # gas is compressed by pressure: same gas mass takes 1/atm volume,
        # so the animal must keep liquid out to hold the same chambers open
        gas_vol = target / atm
        if atm >= IMPLODE_ATM:
            status = "DANGER: pillars crush, bone implodes!"
        else:
            status = "SAFE: pillars and walls hold shape"
        print("Gas chambers: %d/%d, gas at %.0f%% of bone volume if unpumped -> %s\n"
              % (n, CHAMBERS, gas_vol * 100, status))
    print("Takeaway: gas gives lift, the rigid chamber walls resist pressure,")
    print("and the limit of the bone sets the cuttlefish's maximum depth.")

main()
