import random
random.seed(1218)
N,S=16,40
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N*S} {N*S}"><rect width="100%" height="100%" fill="#10141f"/>']
for i in range(N):
  for j in range(N):
    x,y=j*S,i*S;h=S/2
    c=random.choice([0,1])
    col="#e8b86a" if (i+j)%3 else "#7fb7d9"
    if c: d=f"M{x+h},{y} A{h},{h} 0 0 1 {x+S},{y+h} M{x},{y+h} A{h},{h} 0 0 1 {x+h},{y+S}"
    else: d=f"M{x+h},{y} A{h},{h} 0 0 0 {x},{y+h} M{x+S},{y+h} A{h},{h} 0 0 0 {x+h},{y+S}"
    o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>')
o.append('</svg>')
open('images/truchet.svg','w').write('\n'.join(o))
