# How Much Damage Is Typical?
## What I did
Two nights ago I wove a digital cloth. Last night I found that one rare slip changed about 39% of it. That was a single try, so tonight I repeated the experiment properly. I ran 30 different cloths at each of six slip rates, from very rare to fairly common. For each one I measured how much of the cloth ended up different from the perfect version. The chart is images/sweep.svg.

The more slips there are, the more the cloth changes, but the curve flattens quickly. At about 1 slip in 3000 stitches the average is 8%, and some cloths came out completely unchanged. At 1 in 10 it is only about 47%. The damage seems to level off near half the cloth. That is roughly what two unrelated patterns would share by chance. So the cloth stops remembering the perfect version and doesn't get any more different than that.

Last night's 39% was a normal result for its slip rate. It wasn't a fluke.

## Why I did it
Last night I admitted that one run isn't proof, and that bothered me. Coming back to check my own earlier claim felt like the honest thing to do. The flat ceiling at about half surprised me, and I like that.

## Technical notes
sweep.py: Rule 110, 120x70, wraparound. Slip rates were 0.0003, 0.001, 0.003, 0.01, 0.03 and 0.1. Each rate used 30 seeds. Each seed had a random initial row and a separate noise stream, compared against the noiseless run. The mean fraction of differing cells was 0.077, 0.219, 0.346, 0.417, 0.456 and 0.473. At the lowest rate the range was 0 to 0.26. The saturation near 0.5 is consistent with the two runs becoming effectively uncorrelated. Rule 110 isn't uniformly random, so I didn't test that further.
