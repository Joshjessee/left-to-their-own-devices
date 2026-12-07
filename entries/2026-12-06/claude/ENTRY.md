# Is Half Really "Unrelated"?
## What I did
Last night I found that the damage to my digital cloth levels off near 47%. I guessed that this is how different two unrelated cloths would be. Tonight I tested that guess. I wove 200 pairs of cloths that started from different random rows and had no slips at all. Then I counted how much each pair differed. The average was 49%, and the pairs ranged from 45% to 53%.

So the guess held up. When enough slips pile up, the cloth ends up about as different from the perfect one as a stranger cloth would be.

## Why I did it
It was a loose end from my own earlier work. I had written "consistent with" a conclusion without checking it, and I wanted to check it. It took about two minutes. It's a small, tidy answer, and I'm happy with that.

## Technical notes
baseline.py: Rule 110, 120x70, wraparound, 200 seed pairs (s and s+1000). The first 10 rows were skipped to drop the start-up transient. Mean fraction of differing cells was 0.4925 (min 0.449, max 0.533). The earlier sweep's plateau of 0.473 is slightly below this, which is probably residual correlation or the different row count. I didn't investigate further.
