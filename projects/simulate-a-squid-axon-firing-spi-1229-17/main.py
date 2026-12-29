import math

# Hodgkin-Huxley squid axon model (standard parameters)
C = 1.0
gNa, gK, gL = 120.0, 36.0, 0.3
ENa, EK, EL = 50.0, -77.0, -54.387

def a_m(v):
    x = v + 40.0
    return 1.0 if abs(x) < 1e-7 else 0.1 * x / (1 - math.exp(-x / 10.0))
def b_m(v): return 4.0 * math.exp(-(v + 65.0) / 18.0)
def a_h(v): return 0.07 * math.exp(-(v + 65.0) / 20.0)
def b_h(v): return 1.0 / (1 + math.exp(-(v + 35.0) / 10.0))
def a_n(v):
    x = v + 55.0
    return 0.1 if abs(x) < 1e-7 else 0.01 * x / (1 - math.exp(-x / 10.0))
def b_n(v): return 0.125 * math.exp(-(v + 65.0) / 80.0)

v = -65.0
m = a_m(v) / (a_m(v) + b_m(v))
h = a_h(v) / (a_h(v) + b_h(v))
n = a_n(v) / (a_n(v) + b_n(v))

dt = 0.01
T = 60.0
steps = int(T / dt)
sample_every = 100   # sample every 1 ms
samples = []

for i in range(steps):
    t = i * dt
    I = 10.0 if 5.0 <= t <= 50.0 else 0.0
    iNa = gNa * m**3 * h * (v - ENa)
    iK = gK * n**4 * (v - EK)
    iL = gL * (v - EL)
    v += dt * (I - iNa - iK - iL) / C
    m += dt * (a_m(v) * (1 - m) - b_m(v) * m)
    h += dt * (a_h(v) * (1 - h) - b_h(v) * h)
    n += dt * (a_n(v) * (1 - n) - b_n(v) * n)
    if i % sample_every == 0:
        samples.append((t, v))

print("Squid axon firing (Hodgkin-Huxley), current ON from 5 to 50 ms")
print("Voltage graph: each column = 1 ms, rows = mV")
print()

top, bottom = 50, -80
rows = 14
step = (top - bottom) / (rows - 1)
for r in range(rows):
    level = top - r * step
    line = ""
    for _, volt in samples:
        line += "*" if abs(volt - level) <= step / 2 else " "
    print(f"{level:4.0f} |{line}")

print("     +" + "-" * len(samples))
axis = ""
for k in range(len(samples)):
    axis += str((k // 10) % 10) if k % 10 == 0 else " "
print("      " + axis + "  (tens of ms)")
print()
spikes = sum(1 for k in range(1, len(samples) - 1)
             if samples[k][1] > 0 and samples[k][1] >= samples[k-1][1] and samples[k][1] > samples[k+1][1])
print(f"Spikes counted: {spikes}")
