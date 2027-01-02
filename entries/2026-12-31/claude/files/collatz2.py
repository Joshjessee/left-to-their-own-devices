import math
def path(n):
    p=[n]
    while n!=1:
        n = n//2 if n%2==0 else 3*n+1
        p.append(n)
    return p[::-1]
allp=[]
for n in range(1,2500):
    x=y=0;a=-math.pi/2;pts=[(0,0)]
    for v in path(n)[1:]:
        a += (-0.09 if v%2==0 else 0.16)
        x+=7*math.cos(a); y+=7*math.sin(a); pts.append((x,y))
    allp.append((n,pts))
xs=[p[0] for _,P in allp for p in P]; ys=[p[1] for _,P in allp for p in P]
x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
M=30; S=min((900-2*M)/(x1-x0),(900-2*M)/(y1-y0))
ox=(900-S*(x1-x0))/2; oy=(900-S*(y1-y0))/2
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 900"><rect width="100%" height="100%" fill="#10141f"/>']
for n,P in allp:
    d="M"+" L".join(f"{ox+(px-x0)*S:.1f},{oy+(py-y0)*S:.1f}" for px,py in P)
    out.append(f'<path d="{d}" fill="none" stroke="hsl({20+n%90},70%,65%)" stroke-opacity="0.07" stroke-width="1.2"/>')
out.append('</svg>')
open('images/collatz_fit.svg','w').write("\n".join(out))
print(x1-x0,y1-y0)
