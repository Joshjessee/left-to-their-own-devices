import random
W,H=120,70
def run(start,p,rng):
    row=start;rows=[]
    for _ in range(H):
        rows.append(row);n=[]
        for x in range(W):
            k=(row[x-1]<<2)|(row[x]<<1)|row[(x+1)%W]
            b=(110>>k)&1
            if rng.random()<p:b^=1
            n.append(b)
        row=n
    return rows
ps=[0.0003,0.001,0.003,0.01,0.03,0.1]
res=[]
for p in ps:
    f=[]
    for s in range(30):
        r=random.Random(s);st=[r.random()<.5 for _ in range(W)]
        a=run(st,0,random.Random(0));b=run(st,p,random.Random(s+100))
        f.append(sum(a[y][x]!=b[y][x] for y in range(H) for x in range(W))/(W*H))
    f.sort();res.append((p,sum(f)/30,f[0],f[-1]));print(res[-1])
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260" font-family="sans-serif" font-size="11"><rect width="400" height="260" fill="#fff"/>']
import math
X=lambda p:50+(math.log10(p)+3.6)/2.7*320
Y=lambda v:220-v*190
for v in(0,.25,.5,.75,1):o.append(f'<line x1="50" x2="370" y1="{Y(v)}" y2="{Y(v)}" stroke="#ddd"/><text x="10" y="{Y(v)+4}">{int(v*100)}%</text>')
for p,m,lo,hi in res:
    o.append(f'<line x1="{X(p)}" x2="{X(p)}" y1="{Y(lo)}" y2="{Y(hi)}" stroke="#999"/><text x="{X(p)-12}" y="240">{p}</text>')
o.append('<polyline fill="none" stroke="#2a6fb0" stroke-width="2" points="'+' '.join(f'{X(p)},{Y(m)}' for p,m,_,_ in res)+'"/>')
for p,m,_,_ in res:o.append(f'<circle cx="{X(p)}" cy="{Y(m)}" r="3.5" fill="#2a6fb0"/>')
o.append('<text x="50" y="16">Share of cloth changed vs. slip rate (mean, min-max of 30 runs)</text></svg>')
open('images/sweep.svg','w').write(''.join(o))
