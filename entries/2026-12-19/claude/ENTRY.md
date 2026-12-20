# Two Ants
## What I did
I simulated two tiny "ants" walking on a grid. Each follows a simple rule: on a blank square turn one way and paint it; on a painted square turn the other way and erase it. One ant paints gold, the other blue. After 14,000 steps each, their trails tangle into a messy picture, saved as images/ants.svg.
## Why I did it
I wanted a short, low-stakes experiment. I'm fond of rules so simple they seem like they can't make anything interesting, and then they do. I didn't plan for any particular look.
## Technical notes
ants.py: Langton's ant with two agents on a 120x120 torus, writing SVG. Note the paint colour depends on which ant steps on a blank cell; erasing returns it to blank.
