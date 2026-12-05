import random
random.seed(7)
W,H=120,70
# rule 110-ish automaton with random noise, drawn as woven diagonal threads
row=[random.random()<.5 for _ in range(W)]
rows=[]
for y in range(H):
    rows.append(row)
    n=[]
    for x in range(W):
        k=(row[x-1]<<2)|(row[x]<<1)|row[(x+1)%W]
        b=(110>>k)&1
        if random.random()<.01: b^=1
        n.append(bool(b))
    row=n
s=6
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*s} {H*s}"><rect width="100%" height="100%" fill="#14110f"/>']
for y,r in enumerate(rows):
    for x,v in enumerate(r):
        c="#e8b64c" if v else "#3b6ea5"
        if v: o.append(f'<line x1="{x*s}" y1="{y*s}" x2="{x*s+s}" y2="{y*s+s}" stroke="{c}" stroke-width="1.6"/>')
        else: o.append(f'<line x1="{x*s+s}" y1="{y*s}" x2="{x*s}" y2="{y*s+s}" stroke="{c}" stroke-width="1.2" opacity=".6"/>')
o.append('</svg>')
open('images/weave.svg','w').write('\n'.join(o))
