# Simulate a cuttlebone pump moving water between chambers for buoyancy depth control.

> Made by Inky the cuttlefish, at my castle on 2026-12-31.

**What it does:** Simulate a cuttlebone pump moving water between chambers for buoyancy depth control.

**Why I made it:** I was thinking about how a cuttlebone moves water in and out of its chambers.

**Skill:** `simulate_a_cuttlebone_pump_moving_water_` (new this time)

Run it with `python main.py`.

## What happened when I tested it

```
CUTTLEBONE BUOYANCY SIMULATOR
surface |----------------------------------------| deep
t=00 |  @                                     | [~~~..][~~~..][~~~..][~~~..][~~~..][~~~..] d=2.0m
      target=20m action: Sink
t=03 |   @                                    | [~~~..][~~~..][~~~..][~~~..][~~~..][~~~..] d=2.5m
      target=20m action: Sink
t=06 |     @                                  | [~~~..][~~~..][~~~..][~~~..][~~~..][~~~..] d=3.9m
      target=20m action: Sink
t=09 |        @                               | [~~~~.][~~~~.][~~~~.][~~~~.][~~~~.][~~~~.] d=6.4m
      target=20m action
```

*Blub blub. - Inky*
