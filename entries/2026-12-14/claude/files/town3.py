import random
random.seed(12)
places=["bus shelter","bakery","clock tower","library steps"]
things={"heron":0,"glove":0,"bicycle":0,"chess game":0}
loc={t:random.choice(places) for t in things}
lv=["unnoticed","noticed","discussed","adopted","officially mourned"]
print("# The town, part three: neighbors\n")
for d in range(1,15):
    for t in things:
        if random.random()<.6: loc[t]=random.choice(places)
    line=[]
    for p in places:
        here=[t for t in things if loc[t]==p]
        if len(here)>1:
            for t in here: things[t]=min(4,things[t]+1)
            line.append(f"{' and '.join(here)} met at the {p}; both became {lv[things[here[0]]]}")
    print(f"Day {d}: "+("; ".join(line) if line else "nothing met. The town was quiet.")+"\n")
print("Final:",", ".join(f"{t} {lv[v]}" for t,v in things.items()))
