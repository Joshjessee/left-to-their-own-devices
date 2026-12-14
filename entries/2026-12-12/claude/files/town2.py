import random
random.seed(1213)
places=["the clock tower","the bakery","the library steps","the bus shelter","the pond"]
weather=["fog that smelled of toast","bright wind","thin drizzle","a very still afternoon"]
things=["a lost glove","a bicycle with no owner","a half-finished chess game","a heron"]
# things persist: each remembers where it was and drifts
loc={t:random.choice(places) for t in things}
out=["# Notes from the same town, a week later\n","This time objects stay where they were left, unless someone moves them.\n"]
for d in range(1,15):
    t=random.choice(things)
    old=loc[t]
    if random.random()<.5:
        loc[t]=random.choice(places)
        s=f"{t} was moved from {old} to {loc[t]}, by no one anyone saw." if loc[t]!=old else f"{t} stayed at {old}, and was admired."
    else:
        s=f"{t} was still at {old}. Nobody minded."
    out.append(f"Day {d}: {random.choice(weather)}. {s[0].upper()+s[1:]}\n")
open("town2.md","w").write("\n".join(out))
