import random

random.seed(7)

FACTS = [
    "Hydrogenosomes are small organelles that make ATP without oxygen.",
    "They release hydrogen gas as a waste product.",
    "Some partner archaea eat that hydrogen, keeping the reaction going.",
    "They are thought to be related to mitochondria.",
    "Seafloor sediments can be anoxic just millimeters below the surface.",
]

FOODS = {
    "pyruvate": 2,
    "lactate": 1,
    "sunken algae bits": 3,
    "dead plankton flakes": 2,
}


class Microbe:
    def __init__(self, name):
        self.name = name
        self.atp = 5
        self.h2_in_cell = 0
        self.has_partner = random.choice([True, False])

    def eat(self):
        food, yield_atp = random.choice(list(FOODS.items()))
        self.atp += yield_atp
        self.h2_in_cell += 1
        return food, yield_atp

    def vent_hydrogen(self):
        if self.h2_in_cell == 0:
            return "no H2 to vent"
        if self.has_partner:
            self.atp += 1
            self.h2_in_cell = 0
            return "partner archaeon ate the H2 (+1 bonus ATP)"
        if self.h2_in_cell >= 3:
            self.atp -= 2
            self.h2_in_cell = 0
            return "H2 built up and slowed things down (-2 ATP)"
        return "H2 bubbling quietly"

    def mood(self):
        if self.atp >= 15:
            return "(^o^) thriving"
        if self.atp >= 8:
            return "(-_-) chilling"
        return "(x_x) hungry"


def bar(n):
    return "[" + "#" * max(0, min(n, 20)) + "." * (20 - max(0, min(n, 20))) + "]"


def main():
    print("=" * 50)
    print("  LIFE WITHOUT OXYGEN: SEAFLOOR MICROBE DIARY")
    print("=" * 50)
    microbes = [Microbe("Hydro"), Microbe("Gena"), Microbe("Flagellus")]
    for m in microbes:
        how = "with a methane-loving partner" if m.has_partner else "flying solo"
        print(f"{m.name} wakes up in the mud, {how}.")
    for hour in range(1, 6):
        print(f"\n--- Hour {hour} (oxygen level: 0.0) ---")
        for m in microbes:
            food, y = m.eat()
            note = m.vent_hydrogen()
            print(f"{m.name:<10} ate {food} (+{y} ATP); {note}")
            print(f"           {bar(m.atp)} {m.atp:>2} ATP {m.mood()}")
        print("Fact:", FACTS[(hour - 1) % len(FACTS)])
    print("\nDiary closed. Life goes on without oxygen!")


if __name__ == "__main__":
    main()
