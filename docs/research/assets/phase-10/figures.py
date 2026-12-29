"""Draw two original charts from the summaries in the working directory."""
import csv
from pathlib import Path

def rows(name):
    with open(name+'.csv') as f:
        return list(csv.DictReader(f))
def title(t,sub):
    global parts
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="472" viewBox="0 0 940 472">',
           f'<title>{t}</title><rect width="940" height="472" fill="#f6f9f8"/><g font-family="sans-serif">']
    label(28,38,t,24)
    label(28,67,sub)
def label(x,y,t,sz=15,c='#153647'):
    parts.append(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}">{t}</text>')
def rect(x,y,w,h,c):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
def save(name):
    Path(name+'.svg').write_text('\n'.join(parts+['</g></svg>','']))
palette=['#076959','#a34b23','#3d5da3']
regions=['Wayanad','Munnar','Periyar']
title('Seasonal solar resource   /   Kerala reference areas',
      '2020–2024   •   Mean daily horizontal solar energy by month (kWh/m²/day)')
for v in range(8):
    y=382-v*37
    label(36,y+4,v,13)
    rect(56,y,850,1,'#cbd8d8')
for i,m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()):
    label(79+i*71,404,m,14)
for j,r in enumerate(regions):
    rect([60,414,650][j],88,15,15,palette[j])
    label([84,438,674][j],101,r if j else 'Wayanad and Silent Valley')
    for a in rows('months'):
        if a['reference']==r:
            h=float(a['mean_kwh_m2_day'])*37
            rect(67+(int(a['month'])-1)*71+16*j,382-h,14,h,palette[j])
label(28,443,'NASA POWER Daily API v2.10.6   •   Regional samples only. Canopy shade and panel orientation require site checks.',14)
save('season')
title('When average sunlight hides a power shortage',
      'Illustration   •   8 W constant load, 125 Wp panel, 50% solar access, 70% conversion, 1,827 days')
for j,r in enumerate(regions):
    label(30,155+j*96,r if j else 'Wayanad*',17)
    for i,n in enumerate([1,3,5]):
        a=next(a for a in rows('energy') if a['reference']==r and a['load_w']=='8' and a['panel_wp']=='125' and a['access']=='0.5' and int(a['usable_days'])==n)
        count=int(a['days_short'])
        x,y=203,110+96*j+24*i
        label(135,y+14,f'{n} d',14)
        rect(x,y,1.85*count,18,['#ae4c21','#35738a','#126151'][i])
        label(x+1.85*count+8,y+14,count,14)
label(28,407,'Bars count days with any unmet demand. Stored energy covers 1, 3 or 5 days at the stated load.')
label(28,442,'* Silent Valley returned the same POWER series. These are simulated shortfalls, not observed camera outages.',14)
save('shortfall')
