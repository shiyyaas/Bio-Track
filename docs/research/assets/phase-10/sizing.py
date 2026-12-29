"""Public POWER data + explicit planning assumptions. Python 3.10+, no network."""
import csv
import hashlib
import json
import sys
from datetime import date, timedelta
from itertools import product
from pathlib import Path
from statistics import mean

root=Path(__file__).resolve().parent
def save(name,cols,rows):
    with open(name+'.csv','w',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(cols.split())
        w.writerows(rows)

days=[(date(2020,1,1)+timedelta(i)).strftime('%Y%m%d') for i in range(1827)]
series={}
for row in csv.DictReader((root/'solar-inputs.csv').open()):
    obj=json.loads((Path(sys.argv[1])/row['file']).read_bytes())
    data=obj['properties']['parameter']['ALLSKY_SFC_SW_DWN']
    raw=json.dumps(data,sort_keys=True,separators=(',',':')).encode()
    assert hashlib.sha256(raw).hexdigest()==row['daily_series_sha256']
    assert sorted(data)==days and min(data.values())>=0
    series[row['area']]=[data[k] for k in days]
assert series.pop('Silent Valley')==series['Wayanad']
monthly=[]
for region,v in series.items():
    for m in range(1,13):
        vals=[x for k,x in zip(days,v) if int(k[4:6])==m]
        monthly.append([region,m,len(vals),round(mean(vals),4),min(vals)])
save('months','reference month days mean_kwh_m2_day min_kwh_m2_day',monthly)

def balance(values,load,panel,access,days_storage):
    # Usable storage and harvested energy in load-side Wh.
    capacity=24*load*days_storage
    soc=capacity
    unmet=spill=harvest=0
    affected=run=longest=0
    for h in values:
        gain=panel*h*access*.70
        harvest+=gain
        deficit=0
        for incoming in [gain,0]:
            level=soc+incoming-12*load
            deficit+=max(0,-level)
            spill+=max(0,level-capacity)
            soc=min(capacity,max(0,level))
        if deficit>1e-8:
            affected+=1
            run+=1
            longest=max(run,longest)
        else:
            run=0
        unmet+=deficit
    need=24*load*len(values)
    assert abs(capacity+harvest-(need-unmet)-spill-soc)<1e-4
    return [round(harvest/len(values),3),affected,longest,round(unmet,2),round(100*unmet/need,3)]

assert balance([0]*5,8,100,1,3)[1:]==[2,2,384,40]
assert balance([6]*5,8,100,1,3)[1]==0
results=[]
for area,load,panel,access,storage in product(series,[1,4,8,15],[50,100,125,200,400],[.25,.5,1],[1,3,5]):
    results.append([area,load,panel,access,storage,24*load*storage,*balance(series[area],load,panel,access,storage)])
save('energy','reference load_w panel_wp access usable_days usable_wh mean_harvest_wh_day days_short longest_run_days unmet_wh unmet_pct',results)

rows=[]
for n,night,mode in product([50,500,2000],[.25,.75],['stills','clip']):
    # Synthetic node. Wake energy includes capture and inference above sleep.
    wh=.15*24+n*(30+night*12+.10*20)/3600
    mb=n*(3*.6 if mode=='stills' else 12*4/8)
    rows.append([n,night,mode,round(wh,3) if mode=='stills' else '',round(mb,2),
                 round(mb*30/1000/.8,3),round(128000*.8/mb,2),round(n*.1*.03*30,2)])
save('load','triggers_day night_share mode illustrative_still_wh_day original_mb_day nominal_gb_30d days_on_128gb preview_mb_30d',rows)
