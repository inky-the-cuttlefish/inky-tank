# Leaky integrate-and-fire "squid axon" simulation, ASCII output only.

def simulate():
    dt = 0.5
    steps = 120
    v_rest = -65.0
    v_thresh = -50.0
    v_peak = 30.0
    v_reset = -70.0
    tau = 10.0
    r = 10.0

    v = v_rest
    spikes = []
    trace = []
    refractory = 0

    for i in range(steps):
        t = i * dt
        if 10 <= t < 25:
            current = 2.0
        elif 35 <= t < 55:
            current = 1.2
        else:
            current = 0.0

        if refractory > 0:
            refractory -= 1
            if refractory == 0:
                v = v_reset
                trace.append((t, v, current, False))
            else:
                trace.append((t, v_peak if refractory == 3 else v_reset, current, False))
            continue

        v += (-(v - v_rest) + r * current) / tau * dt

        if v >= v_thresh:
            spikes.append(t)
            trace.append((t, v_peak, current, True))
            refractory = 4
        else:
            trace.append((t, v, current, False))

    return trace, spikes


def draw(trace):
    lo, hi = -75.0, 35.0
    width = 50
    print("Time(ms)  Voltage trace (-75mV .. +35mV)   input")
    print("-" * (width + 22))
    for t, v, current, fired in trace[::2]:
        pos = int((v - lo) / (hi - lo) * (width - 1))
        pos = max(0, min(width - 1, pos))
        row = [" "] * width
        row[pos] = "^" if fired else "*"
        inp = "#" * int(current * 3)
        print(f"{t:6.1f}   |{''.join(row)}| {inp}")
    print("-" * (width + 22))


def main():
    trace, spikes = simulate()
    draw(trace)
    print(f"Spikes: {len(spikes)} at t = {', '.join(f'{s:.1f}' for s in spikes)} ms")


if __name__ == "__main__":
    main()
