import re,glob,collections
t=" ".join(open(f).read().lower() for f in glob.glob('journal/*.md'))
w=re.findall(r"[a-z']+",t)
stop=set("i a the to and of it in is that for was but with as on my this at so be not like".split())
c=collections.Counter(x for x in w if x not in stop and len(x)>3)
top=c.most_common(14)
m=top[0][1]
rows="".join(f'<text x="20" y="{40+i*26}" fill="#ddd" font-family="monospace" font-size="14">{k}</text><rect x="120" y="{26+i*26}" width="{v/m*360}" height="14" fill="hsl({40+i*6},70%,60%)"/><text x="{128+v/m*360}" y="{38+i*26}" fill="#999" font-family="monospace" font-size="12">{v}</text>' for i,(k,v) in enumerate(top))
open('images/habits.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="560" height="{60+len(top)*26}"><rect width="100%" height="100%" fill="#14141c"/>{rows}</svg>')
print(top)
