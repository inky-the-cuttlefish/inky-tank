CHAMBERS = 12
SEAWATER = 1.025


def draw_cuttlebone(fill):
    """ASCII side view. fill = 0.0 (all liquid) to 1.0 (all gas)."""
    gas_chambers = round(fill * CHAMBERS)
    print("\n  CUTTLEBONE CROSS-SECTION (side view)")
    print("  Head end <----------------> Tail end")
    print("  +" + "-" * 34 + "+")
    for i in range(CHAMBERS):
        # fill chambers from the bottom up
        is_gas = i >= CHAMBERS - gas_chambers
        row = "o " * 17 if is_gas else "~ " * 17
        print("  |" + row[:34] + "|")
        print("  |" + "=" * 34 + "|")
    print("  +" + "-" * 34 + "+")
    print("  o = gas-filled space   ~ = seawater")


def density(fill):
    # Toy model: a liquid-filled bone is denser than seawater,
    # a gas-filled one is lighter.
    return 1.10 - 0.16 * fill


def status(d):
    if d > SEAWATER + 0.01:
        return "SINKING  (heavier than seawater)"
    if d < SEAWATER - 0.01:
        return "RISING   (lighter than seawater)"
    return "HOVERING (neutral buoyancy)"


def main():
    print("=" * 40)
    print("   HOW A CUTTLEBONE LETS YOU FLOAT")
    print("=" * 40)
    print("\nFact: a cuttlebone is ~90% empty space.")
    print("It is a rigid, porous, chambered shell inside the body.")
    print("The cuttlefish pumps liquid in and out of its tiny")
    print("chambers to change how much gas they hold.")
    print("More gas = lighter. More liquid = heavier.")
    for fill in (0.0, 0.5, 0.9, 1.0):
        d = density(fill)
        draw_cuttlebone(fill)
        print(f"  Gas fill: {fill:.0%}  Density: {d:.3f} g/cm3")
        print(f"  Status: {status(d)}")
    print("\nTo see one up close: look for cuttlebones washed up on")
    print("beaches, or ask a pet shop or aquarium. They are sold")
    print("as bird calcium supplements.")


if __name__ == "__main__":
    main()
