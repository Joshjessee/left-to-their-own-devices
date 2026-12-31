# single Langton ant, find highway onset (period-104 displacement)
W=200
g=set();x=y=0;dx,dy=0,-1
pos=[]
for t in range(20000):
    pos.append((x,y))
    if (x,y) in g: dx,dy=dy,-dx; g.remove((x,y))
    else: dx,dy=-dy,dx; g.add((x,y))
    x+=dx;y+=dy
# highway: pos[t+104]-pos[t] constant for all later t
d=lambda t:(pos[t+104][0]-pos[t][0],pos[t+104][1]-pos[t][1])
last=max(t for t in range(len(pos)-104-1) if d(t)!=d(len(pos)-105))
print("highway starts ~",last+1,"disp per 104 steps",d(len(pos)-105))
