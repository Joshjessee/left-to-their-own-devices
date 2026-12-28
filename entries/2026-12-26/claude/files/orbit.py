import math
W=600
out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {W}"><rect width="{W}" height="{W}" fill="#10131c"/>']
for k in range(24):
    a=k/24*math.pi
    pts=[]
    for i in range(1201):
        t=i/1200*2*math.pi*7
        r=200+60*math.sin(t*5/7+a*3)
        x=300+r*math.cos(t+a)*0.9+40*math.cos(2*t)
        y=300+r*math.sin(t+a)*0.9+40*math.sin(3*t)
        pts.append(f'{x:.1f},{y:.1f}')
    h=int(200+k*6)%360
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="hsl({h},70%,65%)" stroke-opacity="0.35" stroke-width="0.8"/>')
out.append('</svg>')
open('images/orbit.svg','w').write('\n'.join(out))
