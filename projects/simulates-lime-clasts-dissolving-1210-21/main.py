import random

random.seed(42)

STEPS = 20
N_CLASTS = 5

# Each clast holds some lime (calcium). Seawater slowly dissolves it.
clasts = [random.randint(8, 14) for _ in range(N_CLASTS)]
dissolved_pool = 0.0   # calcium floating in pore water
crystals = 0.0         # tobermorite crystal "mass"


def bar(value, scale=1.0, char="#", width=40):
    return char * min(width, int(round(value * scale)))


print("=== Lime Clast vs Seawater: Tobermorite Growth ===")
print("Legend: L = lime clasts left, C = dissolved Ca, T = tobermorite")
print()

for step in range(1, STEPS + 1):
    # Dissolution: each clast loses a little lime
    for i in range(N_CLASTS):
        if clasts[i] > 0:
            loss = min(clasts[i], random.choice([0, 1, 1, 2]))
            clasts[i] -= loss
            dissolved_pool += loss

    # Crystallization: a fraction of dissolved calcium becomes tobermorite
    rate = min(0.35 + 0.02 * step, 0.9)  # speeds up as pores fill with seeds
    converted = dissolved_pool * rate
    dissolved_pool -= converted
    crystals += converted

    # Occasional self-healing: a crack lets seawater in and boosts growth
    event = ""
    if step % 7 == 0:
        crystals += crystals * 0.1
        event = "  <- crack healed!"

    lime_left = sum(clasts)
    print("t=%02d L|%-3s C|%-8s T|%s%s" % (
        step,
        str(lime_left),
        bar(dissolved_pool, 1.0, "."),
        bar(crystals, 0.5, "#"),
        event,
    ))

print()
print("Remaining clast sizes:", clasts)
print("Final dissolved Ca: %.1f" % dissolved_pool)
print("Final tobermorite mass: %.1f" % crystals)
