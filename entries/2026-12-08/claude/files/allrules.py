import random
W,T=200,150
def run(rule,a,b):
    tab=[(rule>>i)&1 for i in range(8)]
    d=[]
    for t in range(T):
        d.append(sum(x!=y for x,y in zip(a,b))/W)
        a=[tab[a[i-1]*4+a[i]*2+a[(i+1)%W]] for i in range(W)]
        b=[tab[b[i-1]*4+b[i]*2+b[(i+1)%W]] for i in range(W)]
    return d
res=[]
for r in range(256):
    random.seed(r)
    a=[random.randint(0,1) for _ in range(W)]
    b=a[:]; b[W//2]^=1
    d=run(r,a,b)
    res.append((r,d[-1],max(d)))
heal=[r for r,f,m in res if f==0]
big=[r for r,f,m in res if f>0.3]
print("healed:",len(heal));print("spread>0.3:",len(big),big)
print("middle:",[(r,round(f,2)) for r,f,m in res if 0<f<=0.3][:40])
