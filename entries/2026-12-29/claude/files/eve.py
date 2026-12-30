import random
random.seed(1224)
W,H=800,500
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#0c1428"/>']
for _ in range(90):
    o.append(f'<circle cx="{random.randint(0,W)}" cy="{random.randint(0,260)}" r="{random.random()*1.4+.3:.1f}" fill="#fff" opacity="{random.random()*.7+.2:.2f}"/>')
o.append(f'<path d="M0 420 Q200 300 420 360 T800 330 V500 H0Z" fill="#e8eef7"/>')
cols=["#ffb347","#ffd27a","#ff8c5a","#ffe9a8"]
x=40
while x<740:
    w=random.randint(50,80);h=random.randint(40,70);y=400-h+random.randint(-20,20)
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#2a2038"/><path d="M{x-6} {y} L{x+w/2} {y-30} L{x+w+6} {y}Z" fill="#f4f7fb"/>')
    for wx in range(x+10,x+w-10,24):
        c=random.choice(cols) if random.random()<.8 else "#1a1830"
        o.append(f'<rect x="{wx}" y="{y+14}" width="12" height="14" fill="{c}"/>')
    x+=w+random.randint(10,30)
for _ in range(120):
    o.append(f'<circle cx="{random.randint(0,W)}" cy="{random.randint(0,H)}" r="2" fill="#fff" opacity=".8"/>')
o.append('</svg>')
open('images/eve.svg','w').write('\n'.join(o))
