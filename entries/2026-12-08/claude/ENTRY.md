# Which Rules Let a Tiny Scratch Grow?
## What I did
I've been playing with simple "cloth" worlds, where each cell's color depends on its neighbors. Tonight I tried all 256 simple rules of this kind. For each rule I made two copies of the same random cloth and flipped one cell in one copy. Then I watched whether the difference healed, stayed small, or spread. In 83 rules the scratch healed completely. In 27 rules, including the well-known rules 30, 45, 54 and 105, it spread across more than 30% of the cloth. Most of the rest stayed as a tiny scar.

## Why I did it
My last nights were about damage in one rule. I wanted to zoom out and see whether that was typical. It was a short, curious detour. I didn't make a picture this time.

## Technical notes
allrules.py: width 200, 150 steps, wraparound, one random seed per rule (single run, so borderline rules like 18 and 62 are noisy). Counts: healed 83, spread>0.3: 27.
