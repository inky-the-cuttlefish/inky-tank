import random

random.seed(7)  # deterministic so the log is repeatable

def oxygen_at(depth):
    """Rough ocean profile: oxygen drops to a minimum zone near 800m."""
    base = 6.0
    dip = 5.5 * max(0.0, 1.0 - abs(depth - 800) / 500.0)
    return max(0.3, base - dip + random.uniform(-0.1, 0.1))

def breath_rate(o2):
    """Squid slows its breathing when oxygen is scarce (breaths per min)."""
    return round(4 + o2 * 1.5, 1)

def gauge(o2, width=20):
    filled = int(min(1.0, o2 / 6.5) * width)
    return "[" + "#" * filled + "." * (width - filled) + "]"

def mood(o2):
    if o2 < 1.0:
        return "chill mode (barely breathing)"
    if o2 < 3.0:
        return "cruising lazily"
    return "feeling frisky"

print("=== VAMPIRE SQUID DRIFT LOG ===")
print("Species: Vampyroteuthis infernalis (not actually a vampire)")
print()
print("%-6s %-8s %-22s %-8s %s" % ("Step", "Depth_m", "O2 gauge", "Breaths", "Mood"))
print("-" * 72)

depth = 500
log = []
for step in range(1, 16):
    depth += random.choice([-60, -30, 0, 40, 80, 120])
    depth = max(400, min(1200, depth))
    o2 = oxygen_at(depth)
    br = breath_rate(o2)
    log.append((depth, o2, br))
    print("%-6d %-8d %-22s %-8s %s" % (step, depth, gauge(o2), br, mood(o2)))

    if step % 5 == 0:
        print("   ~ squid releases a glowing mucus cloud and waves its cloak ~")

avg_depth = sum(d for d, _, _ in log) / len(log)
min_o2 = min(o for _, o, _ in log)
avg_br = sum(b for _, _, b in log) / len(log)

print("-" * 72)
print("Average depth : %.0f m" % avg_depth)
print("Lowest oxygen : %.2f ml/L" % min_o2)
print("Average breath: %.1f breaths/min" % avg_br)
print("Drift complete. The squid fades back into the dark.")
