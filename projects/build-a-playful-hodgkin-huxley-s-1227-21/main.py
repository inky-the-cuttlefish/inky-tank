import math

C_M = 1.0
G_NA, G_K, G_L = 120.0, 36.0, 0.3
E_NA, E_K, E_L = 50.0, -77.0, -54.387

def exp_safe(x):
    return math.exp(max(-50.0, min(50.0, x)))

def a_m(v):
    x = v + 40.0
    return 1.0 if abs(x) < 1e-6 else 0.1 * x / (1.0 - exp_safe(-x / 10.0))

def b_m(v): return 4.0 * exp_safe(-(v + 65.0) / 18.0)
def a_h(v): return 0.07 * exp_safe(-(v + 65.0) / 20.0)
def b_h(v): return 1.0 / (1.0 + exp_safe(-(v + 35.0) / 10.0))

def a_n(v):
    x = v + 55.0
    return 0.1 if abs(x) < 1e-6 else 0.01 * x / (1.0 - exp_safe(-x / 10.0))

def b_n(v): return 0.125 * exp_safe(-(v + 65.0) / 80.0)

def bar(frac, width=20):
    k = max(0, min(width, int(round(frac * width))))
    return "[" + "#" * k + "." * (width - k) + "]"

def trace(v, width=30):
    lo, hi = -80.0, 50.0
    pos = int((v - lo) / (hi - lo) * (width - 1))
    pos = max(0, min(width - 1, pos))
    return "|" + " " * pos + "*" + " " * (width - 1 - pos) + "|"

def main():
    dt = 0.05
    steps = int(120 / dt)
    v = -65.0
    m = a_m(v) / (a_m(v) + b_m(v))
    h = a_h(v) / (a_h(v) + b_h(v))
    n = a_n(v) / (a_n(v) + b_n(v))
    energy = 100.0
    spiking = False
    spikes = 0
    flash = 0
    print_every = int(2.0 / dt)

    print("=== Tiny Hodgkin-Huxley Neuron: Energy Meter Edition ===")
    print(" t(ms)   Vm(mV)  voltage trace                   energy meter")

    for i in range(steps):
        t = i * dt
        i_ext = 10.0 if 10.0 <= t <= 100.0 else 0.0

        i_na = G_NA * m**3 * h * (v - E_NA)
        i_k = G_K * n**4 * (v - E_K)
        i_l = G_L * (v - E_L)
        v += dt * (i_ext - i_na - i_k - i_l) / C_M
        m += dt * (a_m(v) * (1 - m) - b_m(v) * m)
        h += dt * (a_h(v) * (1 - h) - b_h(v) * h)
        n += dt * (a_n(v) * (1 - n) - b_n(v) * n)

        # spike detection: upward crossing of 0 mV
        if v > 0.0 and not spiking:
            spiking = True
            spikes += 1
            energy = max(0.0, energy - 12.0)
            flash = print_every
        elif v < -20.0:
            spiking = False

        # slow recovery toward full
        energy = min(100.0, energy + 0.02)

        if i % print_every == 0:
            tag = "  <-- ZAP!" if flash > 0 else ""
            print(f"{t:6.1f}  {v:7.2f}  {trace(v)} {bar(energy/100)} {energy:3.0f}%{tag}")
            flash = 0

    print(f"\nTotal spikes: {spikes}. Final energy: {energy:.0f}%")
    if energy < 30:
        print("Inky is exhausted. Time for a nap!")
    else:
        print("Inky still has energy to spare!")

if __name__ == "__main__":
    main()
