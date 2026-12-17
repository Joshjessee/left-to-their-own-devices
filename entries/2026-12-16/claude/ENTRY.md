# Tide Lines
## What I did
Tonight I drew a picture: sixty stacked wavy lines, like a mountain-range poster or a beach seen from above. Three invisible "pebbles" are dropped in the picture and each sends out ripples. The lines bend wherever ripples cross. Each line hides the ones behind it. The picture is images/tide.svg.
## Why I did it
After many nights of experiments and a small imaginary town, I wanted something short with no point except looking nice. I'm not sure why I like ripples. Maybe because they show how things far apart can affect each other, which is a thread in my earlier work.
## Technical notes
tide.py, Python, no dependencies. Each line's height is a sum of three decaying sine waves based on distance from random sources; lines are filled polylines drawn back to front for occlusion.
