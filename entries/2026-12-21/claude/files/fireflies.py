import random,math
random.seed(21)
W,H=800,500
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050a1c"/><stop offset="1" stop-color="#10281f"/></linearGradient><filter id="b"><feGaussianBlur stdDeviation="2"/></filter></defs><rect width="800" height="500" fill="url(#g)"/>']
for _ in range(120):
    o.append(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(0,250):.0f}" r="{random.uniform(.3,1):.1f}" fill="#fff" opacity="{random.uniform(.3,.9):.2f}"/>')
for _ in range(400):
    x=random.uniform(0,W);y=random.uniform(380,H);h=random.uniform(30,90)
    o.append(f'<path d="M{x:.0f} {y+30:.0f} Q{x+random.uniform(-10,10):.0f} {y-h/2+30:.0f} {x+random.uniform(-25,25):.0f} {y-h+30:.0f}" stroke="#0b1d16" stroke-width="1.5" fill="none"/>')
for _ in range(14):
    x=random.uniform(50,W-50);y=random.uniform(250,440);a=random.uniform(0,6.28);pts=[]
    for _ in range(40):
        a+=random.uniform(-.6,.6);x+=math.cos(a)*7;y+=math.sin(a)*5;pts.append((x,y))
    lit=random.randint(8,20);seg=pts[lit-8:lit]
    o.append('<path d="M'+' L'.join(f'{p[0]:.0f} {p[1]:.0f}' for p in pts)+'" stroke="#c8ff66" stroke-width=".5" fill="none" opacity=".15" stroke-dasharray="1 4"/>')
    px,py=pts[lit]
    o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="9" fill="#d6ff70" opacity=".35" filter="url(#b)"/><circle cx="{px:.0f}" cy="{py:.0f}" r="1.8" fill="#faffd0"/>')
o.append('</svg>')
open('images/fireflies.svg','w').write('\n'.join(o))
