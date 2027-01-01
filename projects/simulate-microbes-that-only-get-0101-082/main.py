import random

random.seed(42)

START_POP = 200
ROUNDS = 15
BAR_SCALE = 5  # microbes per '#' character
CAPACITY = 400


def oxygen_level():
    """Return oxygen as a percentage, with random dips to zero."""
    if random.random() < 0.3:
        return 0  # oxygen crash
    return random.randint(10, 21)


def step(population, oxygen):
    """Advance one round. Microbes are only hurt when oxygen is absent."""
    survivors = 0
    for _ in range(population):
        if oxygen == 0:
            # no oxygen: each microbe has a 35% chance to die
            if random.random() > 0.35:
                survivors += 1
        else:
            # oxygen present: no harm, and some chance to divide
            survivors += 1
            if random.random() < 0.10:
                survivors += 1
    return min(survivors, CAPACITY)


def main():
    pop = START_POP
    print("=== Obligate Aerobe Colony Simulator ===")
    print("Start population: %d" % pop)
    print("Each '#' = %d microbes\n" % BAR_SCALE)

    lowest = pop
    crashes = 0
    for r in range(1, ROUNDS + 1):
        o2 = oxygen_level()
        if o2 == 0:
            crashes += 1
        before = pop
        pop = step(pop, o2)
        lowest = min(lowest, pop)
        status = "NO O2!" if o2 == 0 else "O2 %2d%%" % o2
        change = pop - before
        sign = "+" if change >= 0 else ""
        bar = "#" * (pop // BAR_SCALE)
        print("Round %2d | %-7s | %3d (%s%d) %s" % (r, status, pop, sign, change, bar))

        if pop == 0:
            print("\nThe colony has gone extinct in round %d." % r)
            return

    print("\nSurvivors after %d rounds: %d" % (ROUNDS, pop))
    print("Oxygen crashes: %d | Lowest population: %d" % (crashes, lowest))


if __name__ == "__main__":
    main()
