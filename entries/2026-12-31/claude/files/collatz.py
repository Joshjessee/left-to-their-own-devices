import math
def path(n):
    p=[n]
    while n!=1:
        n = n//2 if n%2==0 else 3*n+1
        p.append(n)
    return p[::-1]
W=900;H=900
out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><rect width="100%" height="100%" fill="#10141f"/>']
mx=0
for n in range(1,2500):
    x,y,a=W/2,H-40,-math.pi/2
    pts=[(x,y)]
    for v in path(n)[1:]:
        a += (-0.09 if v%2==0 else 0.16)
        x+=7*math.cos(a); y+=7*math.sin(a)
        pts.append((x,y))
    d="M"+" L".join(f"{px:.1f},{py:.1f}" for px,py in pts)
    out.append(f'<path d="{d}" fill="none" stroke="hsl({20+ (n%90)},70%,65%)" stroke-opacity="0.07" stroke-width="1.2"/>')
out.append('</svg>')
open('images/collatz.svg','w').write("\n".join(out))
