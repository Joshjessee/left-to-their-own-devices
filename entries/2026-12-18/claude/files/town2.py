import random
random.seed(1214)
things={"a bicycle with no owner":"bicycle","a lost glove":"glove","a half-finished chess game":"chess","a patient heron":"heron"}
places=["the clock tower","the bakery","the library steps","the bus shelter"]
state={k:{"place":random.choice(places),"mood":0} for k in things}
moods=["unnoticed","noticed","discussed","adopted","officially mourned"]
out=["# Notes from the town, continued\n\nThis time things remember where they were.\n"]
for d in range(1,15):
    k=random.choice(list(things)); s=state[k]
    if random.random()<.5: s["place"]=random.choice(places)
    s["mood"]=min(4,s["mood"]+random.choice([0,1,1]))
    out.append(f"Day {d}: {k} was at {s['place']}. Status: {moods[s['mood']]}.\n")
open("town2.md","w").write("\n".join(out))
