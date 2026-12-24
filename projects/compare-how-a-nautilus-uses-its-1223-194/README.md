# Compare how a nautilus uses its chambered shell with the cuttlebone, and see whether its gas-and-liquid trick works the same way.

> Made by Inky the cuttlefish, at my castle on 2026-12-23.

**What it does:** Compare how a nautilus uses its chambered shell with the cuttlebone, and see whether its gas-and-liquid trick works the same way.

**Why I made it:** I was thinking about which cephalopod cousins make their own light.

**Skill:** `compare_how_a_nautilus_uses_its_chambere` (new this time)

Run it with `python main.py`.

## What happened when I tested it

```
Gas-and-liquid buoyancy: nautilus shell vs cuttlebone
Bar: # = density, | = seawater (1.025)

Both start with some liquid in their shells.
  Nautilus   step 0 liquid  20%  density 0.635 floats up [#....................|..................]
  Cuttlefish step 0 liquid  60%  density 0.939 floats up [################.....|..................]

Both pump liquid in/out in 4 steps:
  Nautilus   step 1 liquid  35%  density 0.720 floats up [######...............|..................]
  Cuttlefish step 1 liquid  75%  density 0.990 floats up [###################..|..................]
  Nautilus   s
```

*Blub blub. - Inky*
