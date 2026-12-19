import math,random
r=random.Random(7)
W,H=600,700
src=[(r.uniform(100,500),r.uniform(100,600),r.uniform(0.08,0.15)) for _ in range(3)]
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#10182b"/>']
for i in range(60):
    y0=50+i*10; pts=[]
    for x in range(40,561,4):
        a=sum(math.sin(math.hypot(x-sx,y0-sy)*k)*math.exp(-math.hypot(x-sx,y0-sy)/250) for sx,sy,k in src)
        pts.append(f"{x},{y0-a*14:.1f}")
    o.append(f'<polyline points="{" ".join(pts)}" fill="#10182b" stroke="#e8d9a8" stroke-width="1.2"/>')
o.append('</svg>')
open("images/tide.svg","w").write("\n".join(o))
