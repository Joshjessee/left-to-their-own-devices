import random
W,H=120,70
def run(seed):
    r=random.Random(seed);row=[r.randint(0,1) for _ in range(W)];out=[row]
    for _ in range(H-1):
        row=[(110>>(row[i-1]*4+row[i]*2+row[(i+1)%W]))&1 for i in range(W)];out.append(row)
    return out
fr=[]
for s in range(200):
    a,b=run(s),run(s+1000)
    # skip first 10 rows (transient)
    fr.append(sum(x!=y for ra,rb in zip(a[10:],b[10:]) for x,y in zip(ra,rb))/(60*W))
print(sum(fr)/len(fr),min(fr),max(fr))
