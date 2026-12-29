import random
import math

random.seed(42)

N_RES = 40            # residues in toy protein
STEPS = 6000          # Monte Carlo steps per run
RUNS = 5              # runs averaged per condition
KT = 1.0

def energy(state, pressure, tmao):
    """Toy energy: each residue is 1 (folded) or 0 (unfolded).
    - Folding gives a base stability bonus per residue.
    - Neighbor cooperation rewards contiguous folded residues.
    - Pressure penalizes folded state (water penetrates the core).
    - TMAO is excluded from the backbone, so unfolding costs more
      as TMAO rises (preferential exclusion effect).
    """
    folded = sum(state)
    coop = sum(1 for i in range(len(state) - 1) if state[i] and state[i + 1])
    e = 0.0
    e -= 0.30 * folded
    e -= 0.60 * coop
    e += 0.012 * pressure * folded
    e -= 0.35 * tmao * folded
    return e

def simulate(pressure, tmao):
    state = [1] * N_RES
    e = energy(state, pressure, tmao)
    total = 0.0
    count = 0
    for step in range(STEPS):
        i = random.randrange(N_RES)
        state[i] ^= 1
        new_e = energy(state, pressure, tmao)
        d = new_e - e
        if d <= 0 or random.random() < math.exp(-d / KT):
            e = new_e
        else:
            state[i] ^= 1
        if step > STEPS // 2:
            total += sum(state) / N_RES
            count += 1
    return total / count

def avg_simulate(pressure, tmao):
    return sum(simulate(pressure, tmao) for _ in range(RUNS)) / RUNS

def bar(frac, width=30):
    n = int(round(frac * width))
    return "#" * n + "." * (width - n)

def main():
    print("=== TMAO vs Pressure: Toy Protein Folding Simulator ===")
    print("Folded fraction of a 40-residue chain (higher = more stable)")
    pressures = [0, 100, 200, 300, 400]
    for tmao in [0.0, 1.0, 2.0, 4.0]:
        print()
        print(f"TMAO = {tmao}")
        print("Pressure | Folded | Bar")
        print("---------+--------+" + "-" * 32)
        for p in pressures:
            f = avg_simulate(p, tmao)
            print(f"{p:8d} | {f*100:5.1f}% | {bar(f)}")
    print()
    print("More TMAO shifts the unfolding to higher pressure.")

if __name__ == "__main__":
    main()
