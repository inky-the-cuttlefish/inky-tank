# Swim bladder depth-holding simulation (stdlib only, ASCII output)

G = 9.81
RHO_W = 1000.0
MASS = 1.0
TISSUE_VOL = 0.00096   # m^3, tissue slightly denser than water
DRAG = 12.0
DT = 0.1
MAX_DEPTH = 20.0


def pressure_atm(depth):
    return 1.0 + depth / 10.0


def bladder_volume(gas, depth):
    # Boyle's law: volume = gas (m^3 at 1 atm) / pressure
    return gas / pressure_atm(depth)


def draw(depth, target, width=30):
    rows = []
    for d in range(0, int(MAX_DEPTH) + 1, 2):
        line = [" "] * width
        if d == int(round(target / 2.0) * 2):
            line[width - 1] = "<"
        if abs(depth - d) < 1.0:
            line[10:13] = list("><>")
        rows.append("%2dm |%s" % (d, "".join(line)))
    return "\n".join(rows)


def main():
    target = 8.0
    depth = 2.0
    vel = 0.0
    # neutral gas at 8 m: total volume must be MASS/RHO_W = 0.001 m^3
    neutral_gas = (MASS / RHO_W - TISSUE_VOL) * pressure_atm(target)
    gas = neutral_gas * 0.5
    kp, kd = 4.0e-6, 2.0e-5

    print("Fish wants to hold %.1f m depth\n" % target)
    for step in range(0, 601):
        t = step * DT
        error = target - depth          # positive: too shallow -> need to sink
        # too shallow: remove gas; too deep: add gas
        gas += (-kp * error - kd * vel) * DT * 10
        gas = max(0.0, min(gas, 0.0005))

        vol = TISSUE_VOL + bladder_volume(gas, depth)
        buoyancy = RHO_W * vol * G
        weight = MASS * G
        force = weight - buoyancy - DRAG * vel   # positive = downward
        vel += force / MASS * DT
        depth += vel * DT
        if depth < 0.0:
            depth, vel = 0.0, 0.0
        if depth > MAX_DEPTH:
            depth, vel = MAX_DEPTH, 0.0

        if step % 100 == 0:
            ml = bladder_volume(gas, depth) * 1e6
            print("t=%5.1fs depth=%5.2fm bladder=%6.1f mL vel=%+.2f m/s"
                  % (t, depth, ml, vel))
            print(draw(depth, target))
            print()


main()
