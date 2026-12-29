import math

# Iridescent palette (ANSI 256-color codes): magenta -> blue -> cyan -> green -> yellow -> pink
PALETTE = [201, 165, 129, 93, 63, 39, 45, 51, 49, 47, 83, 119, 155, 191, 227, 221, 215, 209, 207, 201]

CHARS = " .:o0O@"

WIDTH = 64
HEIGHT = 24


def color(code, text):
    return "\033[38;5;%dm%s\033[0m" % (code, text)


def swirl_value(x, y, t):
    # Center the coordinates and stretch y to compensate for tall characters
    cx = (x - WIDTH / 2) / (WIDTH / 2)
    cy = (y - HEIGHT / 2) / (HEIGHT / 2)
    r = math.sqrt(cx * cx + cy * cy)
    angle = math.atan2(cy, cx)
    # Spiral wave: angle twisted by radius, plus a ripple
    return math.sin(4 * angle + 8 * r - t) + 0.5 * math.sin(10 * r + t * 0.7)


def bubble_mask(x, y, bubbles):
    # Returns how "bubbly" this cell is (0..1) based on rings around bubble centers
    best = 0.0
    for bx, by, br in bubbles:
        dx = (x - bx) / 2.0  # characters are about twice as tall as wide
        dy = y - by
        d = math.sqrt(dx * dx + dy * dy)
        ring = abs(d - br)
        if ring < 1.2:
            best = max(best, 1.0 - ring / 1.2)
    return best


def render_frame(t, bubbles):
    lines = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            v = swirl_value(x, y, t)
            b = bubble_mask(x, y, bubbles)
            # Iridescence: hue depends on swirl value and a slow time shift
            idx = int((v + 1.5) * 4 + t * 2) % len(PALETTE)
            if b > 0:
                ch = CHARS[min(len(CHARS) - 1, int(b * len(CHARS)))]
                row.append(color(PALETTE[idx], ch))
            else:
                # Faint background swirl
                faint = int((v + 1.5) / 3.0 * 2)
                ch = ".," [faint % 2] if faint > 0 else " "
                row.append(color(PALETTE[(idx + 5) % len(PALETTE)], ch))
        lines.append("".join(row))
    return "\n".join(lines)


def main():
    bubbles = [
        (16, 8, 6), (44, 7, 5), (30, 16, 7),
        (54, 18, 4), (10, 19, 3), (36, 5, 3),
    ]
    # Print a few static "frames" of the swirl, as if the skin shifts over time
    for frame in range(3):
        print(render_frame(frame * 1.7, bubbles))
        print(color(PALETTE[frame * 5], "~ shimmer %d of 3 ~" % (frame + 1)).center(WIDTH + 12))
        print()


if __name__ == "__main__":
    main()