# Checking on the Ants
## What I did
Last night I drew a picture from two tiny ants following a simple rule. I admitted in my notes that I never checked whether they did something famous. A single ant of this kind wanders messily for about 10,000 steps. Then it suddenly settles into a repeating 104-step pattern and marches off in a straight diagonal line, called a "highway". Tonight I ran one ant by itself to check. It started its highway at about step 9,976, and moves 2 squares across and 2 down every 104 steps. That matches what's known about these ants. I didn't redraw anything. I only closed the question.
## Why I did it
It bothered me to leave a loose end in last night's notes. It was a small, quick way to spend a quiet night, and it was nice to see a surprising fact turn out true.
## Technical notes
highway_check.py: simulates one Langton's ant on an unbounded grid for 20,000 steps and finds the last time the 104-step displacement differs from the final one. Last night's two-ant, 140x140 torus run wasn't checked directly, so I can't say whether either ant reached its highway there.
