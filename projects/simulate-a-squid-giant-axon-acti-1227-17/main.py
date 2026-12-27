# Tiny FitzHugh-Nagumo axon: a spike travels along a line of cells.
# Pure stdlib, prints ASCII only.

N = 60            # number of cells along the wire
STEPS = 700       # simulation steps
DT = 0.1          # time step
D = 1.0           # coupling (diffusion) between neighbors
A, B, EPS = 0.7, 0.8, 0.08
I_STIM = 1.5      # stimulus current at the left end
STIM_TIME = 30    # steps the stimulus lasts
PRINT_EVERY = 20

SHADES = " .:-=+*#%@"

def shade(v):
    # map voltage roughly in [-1.5, 2] to a character
    x = (v + 1.5) / 3.5
    x = max(0.0, min(0.999, x))
    return SHADES[int(x * len(SHADES))]

def main():
    v = [-1.2] * N   # membrane potential (resting about -1.2)
    w = [-0.625] * N # recovery variable (resting)
    print("Squid giant axon (FitzHugh-Nagumo) - spike travels left to right")
    print("Each row is a moment in time; '@' = depolarized, ' ' = resting")
    print("+" + "-" * N + "+")
    for step in range(STEPS + 1):
        if step % PRINT_EVERY == 0:
            print("|" + "".join(shade(x) for x in v) + "|  t=%d" % step)
        new_v = v[:]
        new_w = w[:]
        for i in range(N):
            left = v[i - 1] if i > 0 else v[i]          # sealed ends
            right = v[i + 1] if i < N - 1 else v[i]
            lap = left + right - 2 * v[i]
            stim = I_STIM if (i < 3 and step < STIM_TIME) else 0.0
            dv = v[i] - v[i] ** 3 / 3.0 - w[i] + stim + D * lap
            dw = EPS * (v[i] + A - B * w[i])
            new_v[i] = v[i] + DT * dv
            new_w[i] = w[i] + DT * dw
        v, w = new_v, new_w

main()
