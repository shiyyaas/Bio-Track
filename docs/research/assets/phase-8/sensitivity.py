"""Invented coordinates in metres. No reference to any real deployment."""
import csv
from math import radians,sin,cos,sqrt
from pathlib import Path

def write(name,columns,rows):
    with open(name+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(columns.split())
        w.writerows(rows)

# Six rows of single-camera stations with complete review during active nights.
# One species, 30 min since previous station detection, equality begins an event.
data=[[(0,20),(2,20),(1,15),(1,30),(1,10),(0,10)],
      [(1,20),(8,40),(9,40),(1,30),(1,15),(0,10)],
      [(2,20),(7,40),(8,40),(0,30),(3,10),(0,10)],
      [(0,10),(0,20),(0,20),(2,20),(4,10),(3,10)],
      [(0,10),(1,10),(0,20),(2,20),(4,10),(4,10)],
      [(1,10),(1,10),(1,20),(1,20),(2,10),(2,10)]]
rows=[(x*500+250,y*500+250,n,t) for y,row in enumerate(data) for x,(n,t) in enumerate(row)]
write('stations','east_m north_m events active_nights',rows)
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="934" height="429" viewBox="0 0 934 429"><title>Fictional station aggregation</title>',
     '<rect width="934" height="429" fill="#f6f9f7"/><g fill="#153441" font-family="sans-serif">']
def text(x,y,t,size=15,color='#153441'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{t}</text>')
text(24,34,'One fictional network   /   Three different map summaries',23)
text(24,61,'36 stations   •   30 min gap since previous detection   •   1 km cells   •   North up')
table=[]
for i,(title,shift) in enumerate([('Event counts',0),('Rate per 100 nights',0),('Same rate, grid shifted 500 m',500)]):
    left=24+i*302
    text(left,99,title,17)
    groups={}
    for x,y,n,t in rows:
        key=((x+shift)//1000,(y+shift)//1000)
        a=groups.setdefault(key,[0,0,0])
        a[0]+=n
        a[1]+=t
        a[2]+=1
    for (x,y),(n,t,k) in sorted(groups.items()):
        rate=100*n/t
        if i:
            table.append([shift,x,y,k,n,t,round(rate,5)])
        value=rate if i else n
        scale=66
        X=left+x*scale+(33 if not shift else 0)
        Y=116+(3-y)*scale-(33 if not shift else 0)
        color=('#913e1e' if i==0 else '#126557') if value>=(12 if not i else 25) else ('#f4dac4' if not i else '#c6e3da')
        ink='white' if value>=(12 if not i else 25) else '#153441'
        svg.append(f'<rect x="{X}" y="{Y}" width="64" height="64" fill="{color}"/>')
        text(X+8,Y+28,f'{value:.1f}' if i else n,18,ink)
        text(X+8,Y+49,f'{t} n',13,ink)
text(24,413,'Dark cells show ≥12 events or ≥25 events per 100 active nights (n). Illustrative thresholds only.',15)
Path('grids.svg').write_text('\n'.join(svg+['</g></svg>','']))
write('grids','shift_m col row stations events active_nights rate',table)
# Signed distance to a straight boundary, positive inside. Conservative sum of assumed bounds.
out=[]
for d in [-41,-40,-6,0,25,40,41]:
    status='inside' if d>40 else 'outside' if d< -40 else 'review'
    out.append([d,10,10,20,d-40,d+40,status])
write('edge','signed_m station_m boundary_m footprint_m low_m high_m decision',out)
# Local east-west Web Mercator scale relative to WGS84 ellipsoid.
def length(lat):
    phi=radians(lat)
    return round(1000*cos(phi)/sqrt(1-0.0066943799901413165*sin(phi)**2),2)
write('scale','latitude_deg map_m parallel_ground_m',[[p,1000,length(p)] for p in [8.5,10,11.5,12.5]])
