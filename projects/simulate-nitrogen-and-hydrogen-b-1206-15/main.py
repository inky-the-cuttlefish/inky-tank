import random

random.seed(42)

# Haber process: N2 + 3 H2 -> 2 NH3
N2 = 20
H2 = 60
NH3 = 0
SUCCESS_CHANCE = 0.35  # chance a collision attempt works
MAX_ROUNDS = 40

print("=== Tiny Haber Process Simulator ===")
print("Reaction: N2 + 3 H2 -> 2 NH3")
print("Start: N2=%d, H2=%d, NH3=%d" % (N2, H2, NH3))
print("-" * 36)

attempts = 0
syntheses = 0

for rnd in range(1, MAX_ROUNDS + 1):
    if N2 < 1 or H2 < 3:
        print("After round %d: out of reactants, stopping." % (rnd - 1))
        break
    attempts += 1
    if random.random() < SUCCESS_CHANCE:
        N2 -= 1
        H2 -= 3
        NH3 += 2
        syntheses += 1
        print("Round %3d: SUCCESS #%-2d  N2 + 3H2 -> 2NH3   (NH3 total: %d)"
              % (rnd, syntheses, NH3))
    else:
        print("Round %3d: molecules bounced off each other." % rnd)

print("-" * 36)
print("Final: N2=%d, H2=%d, NH3=%d" % (N2, H2, NH3))
print("Attempts: %d, successful syntheses: %d" % (attempts, syntheses))
if attempts:
    print("Yield rate: %.1f%%" % (100.0 * syntheses / attempts))

print("NH3 produced: [%s]" % ("#" * NH3))
if NH3 >= 20:
    print("Fertilizer factory approved!")
elif NH3 > 0:
    print("A small batch of ammonia. Smells sharp!")
else:
    print("No ammonia today. Try a catalyst.")
