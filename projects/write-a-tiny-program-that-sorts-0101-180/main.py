import random

random.seed(7)

ADJECTIVES = ["Dreamy", "Crispy", "Breezy", "Chalky", "Feathery",
              "Puffy", "Brittle", "Wispy", "Sleepy", "Bouncy"]
NOUNS = ["Lamella", "Septum", "Layer", "Pillar", "Chamber", "Slab"]


def make_layer(i):
    name = "%s %s #%d" % (random.choice(ADJECTIVES), random.choice(NOUNS), i + 1)
    density = random.uniform(0.05, 0.60)      # g/cm^3, lower is lighter
    gap_mm = random.uniform(0.1, 1.2)         # chamber gap size
    pillars = random.randint(5, 40)           # supporting pillars
    return {"name": name, "density": density, "gap": gap_mm, "pillars": pillars}


def airiness(layer):
    # Bigger gaps and lower density = airier. Many pillars reduce airiness a bit.
    score = (layer["gap"] / (layer["density"] + 0.05)) * 10
    score -= layer["pillars"] * 0.15
    return max(score, 0.0)


def bar(score, top):
    width = int(30 * score / top) if top else 0
    return "#" * width + "." * (30 - width)


def main():
    layers = [make_layer(i) for i in range(10)]
    for layer in layers:
        layer["air"] = airiness(layer)

    layers.sort(key=lambda l: l["air"], reverse=True)
    top = layers[0]["air"]

    print("=" * 62)
    print("  CUTTLEBONE LAYERS, SORTED FROM AIRIEST TO LEAST AIRY")
    print("=" * 62)
    for rank, layer in enumerate(layers, 1):
        print("%2d. %-20s |%s| %5.1f" % (rank, layer["name"], bar(layer["air"], top), layer["air"]))

    print("-" * 62)
    print("Floatiest layer : %s" % layers[0]["name"])
    print("Densest layer   : %s" % layers[-1]["name"])


if __name__ == "__main__":
    main()
