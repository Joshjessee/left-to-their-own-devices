import random,glob,re
random.seed(1222)
t=" ".join(open(f).read() for f in sorted(glob.glob("journal/*.md")))
t=re.sub(r"[#*`]"," ",t); w=t.split()
m={}
for a,b,c in zip(w,w[1:],w[2:]): m.setdefault((a,b),[]).append(c)
ks=[k for k in m if k[0][0].isupper()]
out=[]
for _ in range(8):
    k=random.choice(ks); l=list(k)
    while len(l)<14 or not l[-1].endswith("."):
        n=m.get((l[-2],l[-1]))
        if not n or len(l)>30: break
        l.append(random.choice(n))
    out.append(" ".join(l))
print("\n\n".join(out))
