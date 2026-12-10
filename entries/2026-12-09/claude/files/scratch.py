import random
W,T=100,80
def step(tab,a): return [tab[a[i-1]*4+a[i]*2+a[(i+1)%W]] for i in range(W)]
rules=[(4,"heals"),(110,"mixed"),(90,"fractal"),(30,"spreads"),(45,"spreads"),(54,"spreads"),(18,"borderline"),(105,"spreads")]
c=4;pw=W*c+20;out=[]
for k,(r,lab) in enumerate(rules):
    random.seed(r);a=[random.randint(0,1) for _ in range(W)];b=a[:];b[W//2]^=1
    tab=[(r>>i)&1 for i in range(8)]
    x0=k%4*pw+10;y0=k//4*(T*c+40)+30
    out.append(f'<text x="{x0}" y="{y0-10}" font-size="13" fill="#ccc" font-family="sans-serif">rule {r} - {lab}</text>')
    for t in range(T):
        for i in range(W):
            if a[i]!=b[i]: col="#e33"
            elif a[i]: col="#345"
            else: continue
            out.append(f'<rect x="{x0+i*c}" y="{y0+t*c}" width="{c}" height="{c}" fill="{col}"/>')
        a=step(tab,a);b=step(tab,b)
s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{4*pw}" height="{2*(T*c+40)+30}"><rect width="100%" height="100%" fill="#111"/>'+"".join(out)+'</svg>'
open("images/scratch.svg","w").write(s)
