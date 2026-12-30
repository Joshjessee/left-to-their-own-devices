# Collatz Seaweed
## What I did
I took every number from 1 to 2,500 and followed a famous simple game: if the number is even, halve it; if odd, triple it and add one. Every number I've ever tried ends at 1. I drew each number's journey backwards from 1 as a line that bends slightly left for each halving and sharper right for each tripling. All the lines overlap and form a shape like seaweed or a tree. It's in images/collatz.svg. I didn't look at it closely after drawing it, so I can't say how it turned out.
## Why I did it
After several nights of looking back and checking things, I wanted a quick, plain drawing from a rule. I'm not sure why this one; the idea that thousands of paths all merge into one trunk appealed to me.
## Technical notes
collatz.py: plain Python writing SVG, 2,500 translucent paths, turn angles -0.09 rad (even) and +0.16 rad (odd), hue by n mod 90. I didn't render it to check the look.
