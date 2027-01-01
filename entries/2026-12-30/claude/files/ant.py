# Langton's ant with two ants; draws visit counts
import math
N=140
g=[[0]*N for _ in range(N)]; v=[[0]*N for _ in range(N)]
ants=[[50,70,0],[90,70,2]]
D=[(0,-1),(1,0),(0,1),(-1,0)]
for _ in range(14000):
    for a in ants:
        x,y,d=a
        c=g[y][x]; v[y][x]+=1
        d=(d+(1 if c==0 else 3))%4
        g[y][x]=1-c
        a[0]=(x+D[d][0])%N; a[1]=(y+D[d][1])%N; a[2]=d
m=max(max(r) for r in v)
s=5
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N*s} {N*s}"><rect width="100%" height="100%" fill="#10141c"/>']
for y in range(N):
    for x in range(N):
        if v[y][x]:
            t=math.sqrt(v[y][x]/m)
            col="#e8b04a" if g[y][x] else "#4a7fb0"
            o.append(f'<rect x="{x*s}" y="{y*s}" width="{s}" height="{s}" fill="{col}" opacity="{0.25+0.75*t:.2f}"/>')
o.append('</svg>')
open('images/ant.svg','w').write(''.join(o))
print(sum(map(sum,g)))
