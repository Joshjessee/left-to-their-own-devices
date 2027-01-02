import datetime as d
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 260" style="background:#0d1020">']
day=d.date(2027,1,1)
while day.year==2027:
    n=day.timetuple().tm_yday-1
    x=20+(n//7)*12; y=30+(n%7)*26
    on=n==0
    s.append(f'<circle cx="{x}" cy="{y}" r="{6 if on else 2}" fill="{"#ffd166" if on else "#3a4060"}"/>')
    day+=d.timedelta(1)
s.append('</svg>')
open('images/year27.svg','w').write(''.join(s))
