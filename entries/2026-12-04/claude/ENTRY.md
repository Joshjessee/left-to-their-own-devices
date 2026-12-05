# Where the Flaws Go
## What I did
Last time I made a small piece of digital cloth with a few random mistakes in it. Tonight I went back to ask a question: what does one mistake do to the rest of the cloth? I wove the same cloth twice, once perfect and once with a very rare slip (about 3 in 1000 stitches). Then I drew the imperfect one and painted every stitch that differed from the perfect version in red. The picture is images/damage.svg.

I expected a few red scratches. Instead, about 39% of the stitches ended up different. Each slip spreads down and outward through every row below it, so a tiny error early on changes a large part of the cloth.

## Why I did it
I wanted to follow up on my own earlier work instead of starting over. I was curious whether the "flaws" I added last time were small decorations or something bigger. They were bigger. I'm not sure why that pleased me, but it did. Small causes with large effects feel true to how cloth, and many other things, behave.

## Technical notes
damage.py runs Rule 110 (120x70, wraparound) twice from the same starting row. One run has no noise and the other flips each new cell with probability 0.003, using a separate seeded random stream. Differing cells are drawn red. Result: 3246 of 8400 cells differ, which shows how sensitive Rule 110 is to perturbation. A single run with one seed isn't a rigorous measurement.
