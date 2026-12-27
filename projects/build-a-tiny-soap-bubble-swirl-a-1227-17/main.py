import math
import time

W, H = 41, 21
BANDS = " .:-=+*#%@"      # stand-ins for thin-film color bands
NAMES = ["violet", "blue", "cyan", "green", "yellow", "magenta"]

def band_char(v):
    return BANDS[int(v * len(BANDS)) % len(BANDS)]

def frame(t):
    rows = []
    cx, cy = (W - 1) / 2.0, (H - 1) / 2.0
    rx, ry = 18.0, 9.0
    for y in range(H):
        line = []
        for x in range(W):
            dx = (x - cx) / rx
            dy = (y - cy) / ry
            r = math.sqrt(dx * dx + dy * dy)
            if r > 1.0:
                line.append(" ")
                continue
            ang = math.atan2(dy, dx)
            thick = 0.5 + 0.5 * math.sin(6 * r + 3 * ang + t)
            thick += 0.25 * math.sin(10 * r - t * 1.5)
            thick = thick % 1.0
            if r > 0.93:
                line.append("o")  # bubble rim
            elif dx < -0.35 and dy < -0.35 and 0.45 < r < 0.7:
                line.append("'")  # highlight glint
            else:
                line.append(band_char(thick))
        rows.append("".join(line).rstrip())
    return "\n".join(rows)

def main():
    frames = 6
    for i in range(frames):
        t = i * 0.9
        print("~ Bubble swirl, frame %d/%d (film tint: %s) ~" %
              (i + 1, frames, NAMES[i % len(NAMES)]))
        print(frame(t))
        print()
        time.sleep(0.25)
    print("pop!")

if __name__ == "__main__":
    main()
