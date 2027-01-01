import math

WIDTH = 41
HEIGHT = 15
FRAMES = 8
RAMP = " .:-=+*#%@"

def intensity(x, y, cx, cy, radius, thickness):
    # Squash the y axis since terminal characters are taller than wide
    dx = x - cx
    dy = (y - cy) * 2.0
    dist = math.sqrt(dx * dx + dy * dy)
    delta = dist - radius
    # Gaussian ring around the current wavefront
    ring = math.exp(-(delta * delta) / (2.0 * thickness * thickness))
    # Trailing shimmer behind the wavefront, fading with distance
    if delta < 0:
        shimmer = 0.35 * math.cos(delta * 1.2) ** 2 * math.exp(delta / 6.0)
    else:
        shimmer = 0.0
    return min(1.0, ring + shimmer)

def render(frame, cx, cy):
    radius = frame * 3.0
    thickness = 2.0 + frame * 0.15
    fade = max(0.0, 1.0 - frame / (FRAMES + 2.0))
    lines = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            v = intensity(x, y, cx, cy, radius, thickness) * fade
            idx = int(v * (len(RAMP) - 1) + 0.5)
            idx = max(0, min(len(RAMP) - 1, idx))
            row.append(RAMP[idx])
        lines.append("".join(row))
    return "\n".join(lines)

def main():
    cx = WIDTH // 2
    cy = HEIGHT // 2
    border = "+" + "-" * WIDTH + "+"
    print("Chromatophore pulse simulation")
    for frame in range(FRAMES):
        print()
        print("Frame %d/%d" % (frame + 1, FRAMES))
        print(border)
        for line in render(frame, cx, cy).split("\n"):
            print("|" + line + "|")
        print(border)

if __name__ == "__main__":
    main()
