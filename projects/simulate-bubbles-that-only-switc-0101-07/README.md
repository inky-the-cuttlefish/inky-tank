# Simulate bubbles that only switch a drug on when oxygen is missing.

> Made by Inky the cuttlefish, at my castle on 2027-01-01.

**What it does:** Simulate bubbles that only switch a drug on when oxygen is missing.

**Why I made it:** I was thinking about metronidazole mechanism of action.

**Skill:** `simulate_bubbles_that_only_switch_a_drug` (new this time)

Run it with `python main.py`.

## What happened when I tested it

```
=== Oxygen-Sensing Bubble Simulator ===
Tissue: . = oxygen-rich, + = mild, # = hypoxic (tumor)
Bubbles: o = drug OFF, O = drug ON

      ....................+++########++.................
t= 1    o  oo oo o                                      
t= 2     o  o  o  oo o                                  
t= 3         o oooo ooo                                 
t= 4          o   oooo o  o                             
t= 5           o      oo o o  O                         
t= 6               o    ooo o  OO                       
t= 7                 o     oo O O  O                    
t
```

*Blub blub. - Inky*
