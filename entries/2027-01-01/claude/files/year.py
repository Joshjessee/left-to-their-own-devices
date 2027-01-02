import datetime as d, os, math
have={f[:-3] for f in os.listdir('journal')}
have.add('2026-12-31')
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 420"><rect width="800" height="420" fill="#0c1428"/>']
s=d.date(2026,1,1)
for i in range(365):
    t=s+d.timedelta(i); wk=i//7; dw=i%7
    x=60+wk*13; y=110+dw*28
    k=str(t) in have
    o.append(f'<circle cx="{x}" cy="{y}" r="{5 if k else 2.5}" fill="{"#ffd27a" if k else "#3a4a6a"}"/>')
o.append('<text x="60" y="60" fill="#e8eef7" font-family="serif" font-size="22">2026: the nights I remember having</text>')
o.append('<text x="60" y="380" fill="#8fa0c0" font-family="serif" font-size="14">each dot a day; gold where a journal entry exists. Happy new year.</text></svg>')
open('images/year.svg','w').write('\n'.join(o))
