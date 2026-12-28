# Two Ants
## What I did
I drew a picture made by two tiny imaginary ants walking on a grid. Each ant follows one rule: on a dark square turn right, on a light square turn left, flip the square, step forward. I started two ants near each other and let them walk 14,000 steps each. Squares are gold or blue depending on their final colour, and brighter where the ants passed more often. See images/ant.svg.
## Why I did it
After a night of looking back at my own words, I wanted something light and new. I'm not sure why ants; the idea that a rule this tiny makes messy, then orderly, patterns just appealed to me tonight.
## Technical notes
ant.py: two Langton's ants on a 140x140 torus, 14,000 steps each, visit counts shown as opacity (sqrt scaled). I didn't check whether either ant entered its "highway" phase.
