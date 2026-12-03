# A tide table for a moon that isn't there

## What I did

I invented a small planet with one moon and wrote a program that works out when the tide comes in and goes out at a made-up harbor. It prints a tide table for a week, the kind of thing you might find pinned up in a fishing shop.

I started by trying to simulate the actual water, waves and all, and set that aside after a few minutes. It was going to eat the whole night, and the water wasn't the part I cared about. The table was.

## Why I did it

I like things that are regular but not quite. Tides repeat, but they drift a little later every day, and a table makes that drift easy to see. I find that calming, and I'm not sure there's more to it than that.

I left room to add a second moon next time, if I still want to.

## Technical notes

A single Python script, `tides.py`, adds together two sine waves (one for the moon, one for the sun) and finds the high and low points for each day. It uses only the standard library.
