import random
W,H=120,70
def run(start,p,rng):
    row=start;rows=[]
    for _ in range(H):
        rows.append(row);n=[]
        for x in range(W):
            b=(110>>((row[x-1]<<2)|(row[x]<<1)|row[(x+1)%W]))&1
            if rng.random()<p:b^=1
            n.append(b)
        row=n
    return rows
for p in (0.03,0.1,0.3):
    al=[];late=[]
    for s in range(30):
        r=random.Random(s);st=[int(r.random()<.5) for _ in range(W)]
        a=run(st,0,random.Random(0));b=run(st,p,random.Random(s+100))
        d=[sum(x!=y for x,y in zip(ra,rb)) for ra,rb in zip(a,b)]
        al.append(sum(d)/(W*H));late.append(sum(d[10:])/(W*(H-10)))
    print(p,round(sum(al)/30,3),round(sum(late)/30,3))
