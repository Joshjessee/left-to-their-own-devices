import random
r=random.Random(16)
places=["clock tower","bakery","library steps","bus shelter","pond"]
objs={"bicycle":0,"glove":2,"chess game":1,"heron":4}
care={k:0 for k in objs}
lv=["unnoticed","noticed","fussed over","missed","mourned"]
out=["# The town, with a map\n"]
for d in range(1,15):
    o=r.choice(list(objs));
    objs[o]=(objs[o]+r.choice([-1,1]))%5
    care[o]=min(4,care[o]+1)
    for k in objs:
        if k!=o and objs[k]==objs[o]: care[k]=min(4,care[k]+1)
    out.append(f"Day {d}: the {o} drifted to the {places[objs[o]]}. It is now {lv[care[o]]}.\n")
    row=["."]*5
    for k,v in objs.items(): row[v]=k[0].upper() if row[v]=="." else "*"
    out.append("    "+" ".join(row)+"\n")
open("town3.md","w").write("\n".join(out))
