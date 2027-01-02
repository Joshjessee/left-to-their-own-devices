import random, math
random.seed(1223)
W,H=800,500
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1630"/><stop offset="1" stop-color="#3a4a73"/></linearGradient><radialGradient id="g"><stop offset="0" stop-color="#ffd98a" stop-opacity=".9"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient></defs><rect width="800" height="500" fill="url(#s)"/>']
# hills
for base,col in((360,"#5c6c94"),(410,"#8fa0c4"),(450,"#dfe8f7")):
    p=f"M0 {H} L0 {base}"
    ph=random.random()*6
    for x in range(0,W+20,20): p+=f" L{x} {base+18*math.sin(x/130+ph)+8*math.sin(x/37+ph)}"
    o.append(f'<path d="{p} L{W} {H}Z" fill="{col}"/>')
# lantern on a post
o.append('<circle cx="560" cy="400" r="90" fill="url(#g)"/><rect x="557" y="395" width="6" height="70" fill="#1b1f2e"/><rect x="550" y="382" width="20" height="18" rx="3" fill="#ffd98a"/>')
# snow
for i in range(380):
    x=random.random()*W;y=random.random()*H;r=random.choice([1,1,1.5,2,3])
    o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity="{0.4+r/6:.2f}"/>')
# footprints
for i in range(14):
    x=60+i*38;y=470+(i%2)*10-i*1.2
    o.append(f'<ellipse cx="{x}" cy="{y:.0f}" rx="6" ry="3" fill="#aab8d6"/>')
o.append('</svg>')
open('images/snow.svg','w').write(''.join(o))
