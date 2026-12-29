"""Export coarse grid summaries only. Requires GDAL gdaltransform and cells.csv."""
import csv,json,subprocess
from pathlib import Path

cells=list(csv.DictReader(open('cells.csv')))
points=[]
for cell in cells:
    x=485500+10000*int(cell['column'])
    y=917000+1991*250-10000*int(cell['row_from_north'])
    points.extend([(x,y),(x,y-10000),(x+10000,y-10000),(x+10000,y),(x,y)])
r=subprocess.run(['gdaltransform','-s_srs','EPSG:32643','-t_srs','EPSG:4326'],
                 input=''.join(f'{x} {y}\n' for x,y in points),text=True,capture_output=True,check=True)
coords=[[round(float(v),6) for v in line.split()[:2]] for line in r.stdout.splitlines()]
assert len(coords)==len(points) and all(74<x<78 and 8<y<13 for x,y in coords)
out={'type':'FeatureCollection','name':'Kerala WorldCover sample blocks 2021',
     'description':'Full grid cells, not boundaries. DataMeet India via geoBoundaries 2011 CC BY 2.5 IN. © ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium. CC BY 4.0. Sampled and aggregated by BioTrack.',
     'features':[]}
for i,row in enumerate(cells):
    p={k:int(v) for k,v in row.items()}
    for key in ['tree','cropland','built']:
        p[key+'_pct']=round(100*p[key]/p['valid'],3) if p['valid']>=100 else None
    out['features'].append({'type':'Feature','properties':p,
                            'geometry':{'type':'Polygon','coordinates':[coords[i*5:i*5+5]]}})
Path('kerala-grid.geojson').write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n')
