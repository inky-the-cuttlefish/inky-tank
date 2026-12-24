# Swim bladder simulation: gas volume changes buoyancy, which changes depth.

WATER_DEPTH = 20.0        # max depth in meters
FISH_MASS = 1.0
WATER_DENSITY = 1.0
FISH_BODY_VOLUME = 0.95   # fish without bladder gas (slightly sinks)
MAX_BLADDER = 0.15
DT = 1.0
DRAG = 0.6                # fraction of velocity kept each step
ACCEL_SCALE = 20.0        # exaggerate force so motion is visible

def buoyancy_force(bladder):
    volume = FISH_BODY_VOLUME + bladder
    return WATER_DENSITY * volume - FISH_MASS  # positive = rises

def draw(depth, bladder, step, action):
    width = 40
    fish = "><>"
    pos = int(depth / WATER_DEPTH * (width - len(fish)))
    pos = max(0, min(width - len(fish), pos))
    row = [" "] * width
    for i, ch in enumerate(fish):
        row[pos + i] = ch
    filled = int(round(bladder / MAX_BLADDER * 15))
    filled = max(0, min(15, filled))
    bar = "#" * filled + "-" * (15 - filled)
    print("%2d |%s| depth %5.1fm | bladder [%s] %s" % (
        step, "".join(row), depth, bar, action))

def main():
    depth = 10.0
    velocity = 0.0
    bladder = 0.05
    print("SWIM BLADDER SIMULATOR")
    print("Surface (left) ... deep (right)")
    print("-" * 78)

    plan = [("fill", 6), ("hold", 3), ("empty", 12), ("hold", 3),
            ("fill", 8), ("hold", 2)]
    step = 0
    for action, count in plan:
        for _ in range(count):
            step += 1
            if action == "fill":
                bladder = min(MAX_BLADDER, bladder + 0.01)
            elif action == "empty":
                bladder = max(0.0, bladder - 0.01)
            force = buoyancy_force(bladder)
            velocity = velocity * DRAG - force * ACCEL_SCALE * DT
            depth += velocity * DT
            if depth < 0:
                depth, velocity = 0.0, 0.0
            elif depth > WATER_DEPTH:
                depth, velocity = WATER_DEPTH, 0.0
            draw(depth, bladder, step, action)
    print("-" * 78)
    print("More gas = more lift. Less gas = sinking. Fish adjust to hover!")

main()
