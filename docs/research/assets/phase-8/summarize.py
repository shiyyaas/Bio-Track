"""Summarize sample.asc or recreate the map from cells.csv."""
import csv, sys
from pathlib import Path

def save(file, rows):
    with open(file+'.csv','w') as f:
        csv.writer(f,lineterminator='\n').writerows(rows)

if len(sys.argv) > 1:
    import numpy as np
    data = np.loadtxt(sys.argv[1],skiprows=6,dtype=int)
    assert data.shape == (1991,1118)
    codes = [10,20,30,40,50,60,70,80,90,95,100]
    names = ['Tree cover','Shrubland','Grassland','Cropland','Built-up','Bare or sparse','Snow or ice','Permanent water','Herbaceous wetland','Mangroves','Moss and lichen']
    assert set(np.unique(data)) <= set(codes+[0])
    stats=[['grid','valid','code','class','points','percent']]
    for key,a in [('250m',data)]+[(f'500m-{i}{j}',data[i::2,j::2]) for i in range(2) for j in range(2)]:
        total=np.count_nonzero(a)
        for code,name in zip(codes,names):
            n=np.count_nonzero(a==code)
            stats.append([key,total,code,name,n,round(100*n/total,5)])
    save('landcover',stats)
    cells=[['column','row_from_north','valid','tree','cropland','built']]
    for y in range(0,len(data),40):
        for x in range(0,data.shape[1],40):
            block=data[y:y+40,x:x+40]
            n=np.count_nonzero(block)
            if n:
                cells.append([x//40,y//40,n,*[np.count_nonzero(block==c) for c in (10,40,50)]])
    save('cells',cells)

cells=list(csv.DictReader(open('cells.csv')))
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 978 785" width="978" height="785">',
     '<title>Kerala • WorldCover 2021 class shares in 10 km blocks</title>',
     '<rect width="978" height="785" fill="#f8faf8"/><g font-family="sans-serif" fill="#163641">']
def text(x,y,s,size=15):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}">{s}</text>')
text(22,37,'Kerala   /   What a land-cover map can show',25)
text(22,66,'Share of valid sample points in each 10 km block   •   250 m sample spacing   •   North up',16)
colors=['#e1ebed','#add9c8','#61b399','#218579','#145456','#0c3442']
for i,key in enumerate(['tree','cropland','built']):
    left=23+i*320
    share=sum(int(c[key]) for c in cells)/sum(int(c['valid']) for c in cells)
    text(left,106,['Tree cover','Cropland','Built-up'][i]+f'   {share:.2%}',19)
    for c in cells:
        x,y,n,k=[int(c[f]) for f in ['column','row_from_north','valid',key]]
        fill='#c3c1c6' if n<100 else colors[sum(k/n>=v for v in [.01,.05,.15,.5,.85])]
        svg.append(f'<rect x="{left+10*x}" y="{127+10*y}" width="9.6" height="9.6" fill="{fill}"/>')
for i,label in enumerate(['0–&lt;1%','1–&lt;5%','5–&lt;15%','15–&lt;50%','50–&lt;85%','85–100%','&lt;100 points']):
    svg.append(f'<rect x="{23+i*134}" y="649" width="17" height="17" fill="{(colors+["#c3c1c6"])[i]}"/>')
    text(46+i*134,663,label,14)
text(22,695,'Sampled classes only. This is a historical reference grid, unsuitable for navigation or legal boundaries.')
text(22,722,'Outline adapted from DataMeet India via geoBoundaries, 2011 (CC BY 2.5 IN). Map calculations by BioTrack.',14)
text(22,748,'© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium',14)
text(22,769,'WorldCover v200, CC BY 4.0   •   EPSG:32643   •   All valid points included in statewide shares',13)
Path('kerala.svg').write_text('\n'.join(svg+['</g></svg>','']))
