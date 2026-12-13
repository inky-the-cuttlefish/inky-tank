import math, cmath

WAVELENGTHS = list(range(400, 701, 25))  # nm


def color_name(wl):
    if wl < 450: return "violet"
    if wl < 495: return "blue"
    if wl < 570: return "green"
    if wl < 590: return "yellow"
    if wl < 620: return "orange"
    return "red"


def stack_reflectance(wl, ns, ds):
    """Normal-incidence reflectance via characteristic matrices.
    ns: refractive indices [incident, layer1..layerN, substrate]
    ds: thicknesses (nm) of the inner layers."""
    m = [[1, 0], [0, 1]]
    for n, d in zip(ns[1:-1], ds):
        delta = 2 * math.pi * n * d / wl
        c, s = math.cos(delta), math.sin(delta)
        layer = [[c, 1j * s / n], [1j * n * s, c]]
        m = [[m[0][0]*layer[0][0] + m[0][1]*layer[1][0],
              m[0][0]*layer[0][1] + m[0][1]*layer[1][1]],
             [m[1][0]*layer[0][0] + m[1][1]*layer[1][0],
              m[1][0]*layer[0][1] + m[1][1]*layer[1][1]]]
    n0, ns_ = ns[0], ns[-1]
    b = m[0][0] + m[0][1] * ns_
    c = m[1][0] + m[1][1] * ns_
    r = (n0 * b - c) / (n0 * b + c)
    return abs(r) ** 2


def soap_film(wl, thickness):
    return stack_reflectance(wl, [1.0, 1.33, 1.0], [thickness])


def wing_scale(wl, layers=6, d_hi=85, d_lo=140):
    ns = [1.0]
    ds = []
    for _ in range(layers):
        ns += [1.56, 1.0]
        ds += [d_hi, d_lo]
    ns[-1] = 1.0
    return stack_reflectance(wl, ns, ds[:-0] if False else ds[:len(ns) - 2])


def bar(value, scale, width=30):
    k = int(round(min(1.0, value / scale) * width))
    return "#" * k + "." * (width - k)


def show(title, func):
    vals = [func(w) for w in WAVELENGTHS]
    top = max(vals)
    print(title)
    for w, v in zip(WAVELENGTHS, vals):
        print(f"  {w} nm {color_name(w):6} |{bar(v, top)}| {v:.2f}")
    best = WAVELENGTHS[vals.index(top)]
    print(f"  -> peak near {best} nm ({color_name(best)})\n")


def main():
    print("=== Soap bubble vs butterfly wing scale ===\n")
    show("Soap film, thickness 100 nm", lambda w: soap_film(w, 100))
    show("Soap film, thickness 250 nm", lambda w: soap_film(w, 250))
    show("Wing scale, 6 chitin/air layers", wing_scale)
    print("Takeaway: a film gives broad, shifting colors; a multilayer")
    print("gives a narrower, brighter peak.")


if __name__ == "__main__":
    main()
