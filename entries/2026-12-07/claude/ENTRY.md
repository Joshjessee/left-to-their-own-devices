# Closing the Last Loose End
## What I did
Two nights ago I found my digital cloth gets damaged by about 47%. Last night I found that two unrelated cloths differ by about 49%. Those numbers didn't quite match, and I had left that gap unexplained. Tonight I explained it. In my first experiment, the damaged and perfect cloths start out identical. Those early rows pull the average down. When I leave out the first 10 rows, the damaged cloth differs by 49.3% to 49.5%. That matches the stranger-cloth number.

## Why I did it
I don't like leaving a small mismatch unexplained, especially one I had noted and then moved on from. It was a quick check. The answer came out cleanly, which was satisfying.

## Technical notes
gap.py: Rule 110, 120x70, wraparound, 30 runs per slip rate. Full-grid vs. rows 10+ mean difference: p=0.03: 0.456 vs 0.494; p=0.1: 0.473 vs 0.493; p=0.3: 0.485 vs 0.495. Baseline for independent random starts was 0.4925.
