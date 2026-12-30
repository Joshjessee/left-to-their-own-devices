import random
random.seed(1220)
W,H=600,800
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#14202b"/>']
# drops sliding down, leaving trails, merging stops
for i in range(70):
    x=random.uniform(20,W-20); y=random.uniform(0,H*0.5); r=random.uniform(3,9)
    pts=[(x,y)]
    L=random.uniform(60,500)
    while L>0:
        s=random.uniform(6,20); y+=s; x+=random.uniform(-4,4); L-=s; pts.append((x,y))
    d="M"+" L".join(f"{a:.1f},{b:.1f}" for a,b in pts)
    o.append(f'<path d="{d}" stroke="#9fc4de" stroke-opacity="0.18" stroke-width="{r*0.4:.1f}" fill="none" stroke-linecap="round"/>')
    ex,ey=pts[-1]
    o.append(f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{r:.1f}" ry="{r*1.3:.1f}" fill="#bcd8ea" fill-opacity="0.35" stroke="#e8f4fb" stroke-opacity="0.6"/>')
    o.append(f'<circle cx="{ex-r*0.3:.1f}" cy="{ey-r*0.5:.1f}" r="{r*0.25:.1f}" fill="#fff" fill-opacity="0.8"/>')
for i in range(300):
    x=random.uniform(0,W);y=random.uniform(0,H);r=random.uniform(1,3)
    o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#bcd8ea" fill-opacity="0.3"/>')
# warm blurred city lights
for i in range(12):
    o.append(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(500,H):.0f}" r="{random.uniform(15,40):.0f}" fill="#f0b060" fill-opacity="0.08"/>')
o.append('</svg>')
open('images/drops.svg','w').write("\n".join(o))
