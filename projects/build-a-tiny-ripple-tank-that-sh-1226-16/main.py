import math
import time

# Tiny ripple tank: two wave sources, superposition of circular waves.
WIDTH = 70
HEIGHT = 28
WAVELENGTH = 6.0
K = 2 * math.pi / WAVELENGTH

# Source positions (x, y)
SOURCES = [(25.0, 14.0), (45.0, 14.0)]
ASPECT = 2.0  # character cell height / width

# Brightness ramp from strong trough to strong crest
RAMP = " .:-=+*#"


def height_at(x, y, phase):
    total = 0.0
    for sx, sy in SOURCES:
        dx = x - sx
        dy = (y - sy) * ASPECT
        r = math.sqrt(dx * dx + dy * dy)
        amp = 1.0 / math.sqrt(1.0 + r / 8.0)
        total += amp * math.sin(K * r - phase)
    return total


def render(phase):
    lines = []
    for j in range(HEIGHT):
        row = []
        for i in range(WIDTH):
            h = height_at(i, j, phase)
            norm = (h + 2.0) / 4.0
            idx = int(norm * (len(RAMP) - 1) + 0.5)
            idx = max(0, min(len(RAMP) - 1, idx))
            row.append(RAMP[idx])
        lines.append(row)
    for sx, sy in SOURCES:
        lines[int(sy)][int(sx)] = "O"
    return "\n".join("".join(r) for r in lines)


def main():
    print("RIPPLE TANK: two sources (O) making overlapping waves")
    print("# = tall crests adding up, mid-tones ('-', ':') = waves cancelling")
    print("=" * WIDTH)
    print(render(0.0))
    print("=" * WIDTH)
    print("A moment later...")
    print("=" * WIDTH)
    print(render(math.pi / 2))
    print("=" * WIDTH)
    print("The calm lines between the sources are where the waves cancel.")


if __name__ == "__main__":
    main()
