import random

random.seed(7)

FACTS = [
    "The cuttlebone is not a bone. It is a porous internal shell made of aragonite.",
    "It is built from many thin chambers (septa) stacked like a layered sponge.",
    "Each chamber holds gas and liquid. Pumping liquid out raises buoyancy.",
    "Pumping liquid in makes the cuttlefish heavier so it can sink.",
    "The pillars between layers resist crushing water pressure at depth.",
    "Past roughly 200 to 600 m (species dependent) the cuttlebone can implode.",
    "It also supports the body and helps the animal hover with little effort.",
]

ART = r"""
         ___________
      .-'           '-.     <- mantle (muscle)
     /  _____________  \
    |  |=============|  |   <- cuttlebone (layered chambers)
    |  |=============|  |
     \ |_____________| /
      '-.___________.-'
     /// /// /// /// ///    <- arms and tentacles
"""


def simulate(steps=12):
    depth = 20.0   # meters
    liquid = 0.50  # fraction of chamber volume filled with liquid
    target = 10.0  # where the cuttlefish wants to hover
    neutral = 0.50 # liquid level giving neutral buoyancy
    print("Step  Depth(m)  Liquid%  Action")
    print("----  --------  -------  ----------------------")
    for i in range(1, steps + 1):
        if depth > target + 1:
            liquid = max(0.2, liquid - 0.05)
            action = "pump liquid OUT (rise)"
        elif depth < target - 1:
            liquid = min(0.8, liquid + 0.05)
            action = "pump liquid IN (sink)"
        else:
            action = "hold steady (hover)"
        # more liquid = heavier = sinks; less = rises
        depth += (liquid - neutral) * 20 + random.uniform(-0.2, 0.2)
        depth = max(0.0, depth)
        print(f"{i:>4}  {depth:>8.1f}  {liquid * 100:>6.0f}%  {action}")


def main():
    print("=== CUTTLEBONE EXPLORER ===")
    print(ART)
    print("Facts:")
    for n, fact in enumerate(FACTS, 1):
        print(f"{n:>2}. {fact}")
    print()
    print("Buoyancy demo: the cuttlefish tries to hover at 10 m")
    simulate()
    print()
    print("Moral: a tiny sponge-like shell is a clever built-in depth control!")


if __name__ == "__main__":
    main()
