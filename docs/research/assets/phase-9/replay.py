"""Offline arithmetic for Phase 9. No network, provider, real incident or recipient."""
from math import ceil
import csv
from pathlib import Path

def save(key, header, rows):
    with open(key+'.csv','w',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)

def p95(v):
    return sorted(v)[ceil(.95*len(v))-1] if v else ''

# Independent synthetic positives at a shared gateway. No competing archive transfer.
# Each time step covers [t, t+1). Partial transfers resume without extra cost.
def replay(kbps, outage, payload, policy, ttl):
    end=900+outage
    queue=[]
    outcomes={}
    for t in range(3600+ttl+10):
        if t>=5 and (t-5)%60==0 and t-5<3600:
            queue.append([t-5,payload])
        if 900<=t<end:
            continue
        if policy=='expire':
            while queue and t-queue[0][0]+40>=ttl:
                outcomes[queue.pop(0)[0]]=('pruned',None)
        if not queue:
            continue
        queue[0][1]-=kbps*1000//8
        if queue[0][1]<=0:
            capture=queue.pop(0)[0]
            age=t+1-capture
            result='expired' if age>=ttl else 'late' if age+40>=ttl else 'useful'
            outcomes[capture]=(result,age)
        if len(outcomes)==60:
            break
    for capture,_ in queue:
        outcomes[capture]=('backlog',None)
    assert set(outcomes)==set(range(0,3600,60))
    return outcomes

profiles=[('image_FIFO',300000,'fifo'),('image_expire',300000,'expire'),
          ('preview_expire',30000,'expire'),('metadata_expire',500,'expire')]
rows=[]
traces=[]
for ttl in [120,300]:
    for speed in [32,128]:
        for outage in [0,180,600]:
            for name,size,mode in profiles:
                result=replay(speed,outage,size,mode,ttl)
                counts=[sum(state==v for state,_ in result.values())
                        for v in ['useful','late','expired','pruned','backlog']]
                assert sum(counts)==60
                ages=[age for _,age in result.values() if age is not None]
                rows.append([ttl,speed,outage,name,size,*counts,p95(ages)])
                if ttl==120 and outage==600:
                    traces.extend([speed,name,t,s,age] for t,(s,age) in sorted(result.items()))
save('scenarios','deadline_s uplink_kbps outage_s policy bytes useful late expired pruned backlog p95_ingest_s',rows)
save('trace','uplink_kbps policy capture_s outcome ingest_age_s',traces)

# Transport-independent decision examples. No notification side effects.
def gate(origin,age,error,zone,approved,duplicate,changed):
    if origin=='archive': return 'survey'
    if origin!='live' or error is None or age<0: return 'clock_or_origin_review'
    if age+error>=120: return 'expired_or_uncertain'
    if zone=='outside': return 'survey'
    if zone!='inside' or not approved: return 'restricted_review'
    if changed: return 'reassess'
    if duplicate: return 'update_only'
    return 'test_candidate'

cases=[
('archive',2,1,'inside',1,0,0,'survey'),
('live',-5,1,'inside',1,0,0,'clock_or_origin_review'),
('live',15,None,'inside',1,0,0,'clock_or_origin_review'),
('unknown',15,1,'inside',1,0,0,'clock_or_origin_review'),
('live',118,2,'inside',1,0,0,'expired_or_uncertain'),
('live',600,2,'inside',1,0,0,'expired_or_uncertain'),
('live',12,1,'edge',1,0,0,'restricted_review'),
('live',12,1,'outside',1,0,0,'survey'),
('live',12,1,'inside',0,0,0,'restricted_review'),
('live',12,1,'inside',1,1,0,'update_only'),
('live',12,1,'inside',1,1,1,'reassess'),
('live',12,1,'inside',1,0,0,'test_candidate')]
for *args,expected in cases:
    assert gate(*args)==expected
save('gates','origin age_s uncertainty_s zone approved repeat changed expected',cases)

# Illustrative SMS text. English uses only single-septet GSM basic characters.
texts=['TEST B14. Possible elephant. Zone C. Seen 18:05 IST. Expires 18:07 IST. Acknowledge B14 in test app.',
       'പരീക്ഷണം B14. ആനയെ കണ്ടതായി സൂചന. മേഖല C. സമയം 18:05 IST. കാലാവധി 18:07 IST. ടെസ്റ്റ് ആപ്പിൽ B14 സ്ഥിരീകരിക്കുക.']
lengths=[]
for i,text in enumerate(texts):
    n=len(text.encode('utf-16-be'))//2 if i else len(text)
    cap,part=(70,67) if i else (160,153)
    lengths.append(['ml' if i else 'en',text,n,1 if n<=cap else ceil(n/part)])
save('messages','language illustrative_text units estimated_segments',lengths)

# Exact illustrative comparison of common-cause failure vs a naive independence model.
# Residual channel misses conditional on no common outage are independent.
common=[]
for outage_pct in [0,5,10,20,40]:
    q=outage_pct/100
    a,b=.10,.20
    ma,mb=q+(1-q)*a,q+(1-q)*b
    common.append([outage_pct,*[round(100*v,3) for v in (ma,mb,ma*mb,q+(1-q)*a*b)]])
save('shared','shared_outage_pct a_miss_pct b_miss_pct naive_joint_miss_pct conditional_joint_miss_pct',common)

def start(title,subtitle):
    global body
    body=['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="440" viewBox="0 0 920 440">',
          f'<title>{title}</title><rect width="920" height="440" fill="#f5f9f8"/><g font-family="sans-serif">']
    text(26,38,title,24)
    text(26,67,subtitle)
def text(x,y,t,size=15,c='#153544'):
    body.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}">{t}</text>')
def rect(x,y,w,h,c):
    body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
def finish(name):
    Path(name+'.svg').write_text('\n'.join(body+['</g></svg>','']))
start('Which events still have time for a decision?',
      'Synthetic 128 kb/s link   •   600 s outage   •   120 s deadline   •   40 s downstream allowance')
palette=['#11665b','#d3812a','#9e3e32','#708498']
labels=['300 kB in order','300 kB with expiry','30 kB preview','500 B metadata']
rect(200+15*10.5,107,105,210,'#d8e0e6')
text(356,100,'Link down',14)
for j,(key,size,mode) in enumerate(profiles):
    result=replay(128,600,size,mode,120)
    y=119+52*j
    text(20,y+21,labels[j])
    for t,(outcome,_) in result.items():
        rect(200+t/60*10.5,y,9,31,palette[['useful','late','expired','pruned'].index(outcome)])
    text(840,y+21,str(sum(s=='useful' for s,_ in result.values()))+'/60')
for m in range(0,61,10):text(196+m*10.5,342,m,13)
text(20,342,'Capture minute',14)
for i,name in enumerate(['Time left','Too little time','Expired on arrival','Removed from live queue']):
    x=[20,158,338,560][i]
    rect(x,363,15,15,palette[i])
    text(x+21,376,name,14)
text(20,411,'One tile per capture. Timeliness alone cannot establish correct identification, delivery or response.',15)
finish('queue')
start('Two channels can share the same outage',
      'Illustration   •   When the shared link works, A misses 10% and B misses 20% independently')
for j,r in enumerate(common):
    y=100+54*j
    text(30,y+21,f'{r[0]}% shared outage')
    for i,c in enumerate(['#406689','#a34c26']):
        w=r[3+i]*14
        rect(220,y+i*20,w,16,c)
        text(227+w,y+13+i*20,f'{r[3+i]:g}%',14,c)
text(28,391,'Blue   /   Multiply marginal miss rates',16,'#406689')
text(400,391,'Orange   /   Account for the shared link',16,'#a34c26')
text(28,419,'Bars show the probability that both paths miss the deadline. These are hypothetical probabilities.')
finish('shared')
