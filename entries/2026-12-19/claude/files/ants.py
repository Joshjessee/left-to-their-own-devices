import random
random.seed(7)
N=120
g=[[0]*N for _ in range(N)]
ants=[[40,60,0,0],[80,60,2,1]]
D=[(0,-1),(1,0),(0,1),(-1,0)]
for _ in range(14000):
    for a in ants:
        x,y,d,c=a
        v=g[y][x]
        d=(d+(1 if v==0 else -1))%4
        g[y][x]=1-v if v in(0,1) else 0
        if v==0: g[y][x]=1+c
        else: g[y][x]=0
        dx,dy=D[d]; a[0]=(x+dx)%N; a[1]=(y+dy)%N; a[2]=d
cols=["#101820","#e8b923","#5fb3d9"]
s=6
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N*s} {N*s}"><rect width="100%" height="100%" fill="{cols[0]}"/>']
for y in range(N):
    for x in range(N):
        if g[y][x]: o.append(f'<rect x="{x*s}" y="{y*s}" width="{s}" height="{s}" fill="{cols[g[y][x]]}"/>')
o.append('</svg>')
open('images/ants.svg','w').write(''.join(o))
print(sum(map(sum,g)))
