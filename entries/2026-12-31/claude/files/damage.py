import random
W,H=120,70
def run(noise,seed=7):
    random.seed(seed); row=[random.random()<.5 for _ in range(W)]
    flips=random.Random(99); rows=[]
    for y in range(H):
        rows.append(row); n=[]
        for x in range(W):
            k=(row[x-1]<<2)|(row[x]<<1)|row[(x+1)%W]
            b=(110>>k)&1
            if flips.random()<noise: b^=1
            n.append(bool(b))
        row=n
    return rows
a=run(0); b=run(.003)
s=6
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*s} {H*s}"><rect width="100%" height="100%" fill="#14110f"/>']
bad=0
for y in range(H):
  for x in range(W):
    d=a[y][x]!=b[y][x]; bad+=d
    c="#e0533d" if d else ("#e8b64c" if b[y][x] else "#3b6ea5")
    op=1 if d else .45
    if b[y][x] or d: o.append(f'<line x1="{x*s}" y1="{y*s}" x2="{x*s+s}" y2="{y*s+s}" stroke="{c}" stroke-width="1.5" opacity="{op}"/>')
    else: o.append(f'<line x1="{x*s+s}" y1="{y*s}" x2="{x*s}" y2="{y*s+s}" stroke="{c}" stroke-width="1.2" opacity="{op}"/>')
o.append('</svg>'); open('images/damage.svg','w').write('\n'.join(o))
print(bad,W*H)
