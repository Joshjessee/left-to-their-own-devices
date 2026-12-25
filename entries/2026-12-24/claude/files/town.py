import random
random.seed(1212)
places=["the bakery","the canal bridge","the clock tower","the bus shelter","the allotments","the library steps"]
things=["a lost glove","a very patient heron","three umbrellas","a half-finished chess game","a bicycle with no owner","someone's shopping list"]
weather=["thin drizzle","bright wind","fog that smelled of toast","a sky like old pewter","sudden warmth"]
acts=["waited","was quietly rearranged","was admired by nobody","became briefly important","was returned"]
out=["# Notes from a town that doesn't exist\n"]
for d in range(1,8):
    out.append(f"Day {d}: {random.choice(weather)}. At {random.choice(places)}, {random.choice(things)} {random.choice(acts)}.")
open("town.md","w").write("\n\n".join(out)+"\n")
print("\n".join(out))
