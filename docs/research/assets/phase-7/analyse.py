"""Phase 7 tabular research calculations. Python 3.10+, standard library only."""
import csv
from math import comb, exp, log
from pathlib import Path

root = Path(__file__).resolve().parent

def read(name):
    with (root / (name + '.csv')).open() as f:
        return list(csv.DictReader(f))

def save(name, header, rows):
    with open(name + '.csv', 'w') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)

# Tanwar et al. Table 1, first three trophic groups.
table = read('ranthambhore')
summary, curve = [], []
for design, n in [('trail', 106), ('random', 31)]:
    counts = [int(r[design + '_events']) for r in table]
    freq = [int(r[design + '_locations']) for r in table]
    assert all(0 <= f <= min(c, n) for c, f in zip(counts, freq))
    p = [c / sum(counts) for c in counts if c]
    h = -sum(x * log(x) for x in p)
    summary.append([design, n, sum(counts), len(p), round(h, 5), round(exp(h), 5),
                    round(1 / sum(x*x for x in p), 5), round(h / log(len(p)), 5)])
    for m in range(n+1):
        s = sum(1 - comb(n-f, m) / comb(n, m) for f in freq)
        curve.append([design, m, round(s, 6)])
    assert s == len(p)
save('diversity', 'design locations events q0 shannon_nats q1 q2 pielou', summary)
save('accumulation', 'design sampled_locations expected_taxa', curve)

# Synthetic single-device stations, one taxon, same midnight origin in IST.
def thin(minutes, gap, reference):
    last = None
    for t in minutes:
        if last is None or t-last >= gap:
            yield t
            last = t
        elif reference == 'previous':
            last = t

assert list(thin([0,20,40], 30, 'previous')) == [0]
assert list(thin([0,20,40], 30, 'retained')) == [0,40]
assert list(thin([0,30], 30, 'previous')) == [0,30]
stations = read('example')
rates, hourly = [], []
for scenario in ['confirmed', 'assume_active']:
    for ref in ['previous', 'retained']:
        for gap in [15,30,60]:
            bins, exposure = [0]*24, [0]*24
            def add(key, count, hours):
                rates.append([scenario, ref, gap, key, count, hours/24,
                              round(2400*count/hours, 4) if hours else ''])
            for row in stations:
                known = int(row['confirmed_hours_from_start'])
                hours = known + (int(row['unknown_hours_after_confirmed']) if scenario == 'assume_active' else 0)
                minutes = list(map(int, row['synthetic_detection_minutes_from_start'].split()))
                assert minutes == sorted(minutes) and all(0 <= t < known*60 for t in minutes)
                events = list(thin(minutes, gap, ref))
                add(row['station'], len(events), hours)
                for t in events:
                    bins[t//60 % 24] += 1
                for i in range(hours):
                    exposure[i%24] += 1
            add('pooled', sum(bins), sum(exposure))
            for i, (c,e) in enumerate(zip(bins, exposure)):
                hourly.append([scenario, ref, gap, i, c, e, round(100*c/e, 4) if e else ''])
save('rates', 'scenario reference minutes station events active_nights events_per_100_nights', rates)
save('hourly', 'scenario reference minutes ist_hour events active_hours events_per_100_hours', hourly)

# Original vector plots. All values come from the rows above.
def start(title, subtitle):
    global parts
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="810" height="420" viewBox="0 0 810 420">',
             f'<title>{title}</title><rect width="810" height="420" fill="#f5f8f7"/>',
             '<g font-family="sans-serif" fill="#193445">']
    label(26,38,title,23)
    label(26,65,subtitle,15)

def label(x,y,text,size=14,color='#193445'):
    parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{text}</text>')

def finish(name):
    Path(name+'.svg').write_text('\n'.join(parts+['</g></svg>','']))

green, ochre = '#006959', '#a24913'
start('Ranthambhore  /  Expected recorded mammal taxa',
      '19 selected taxa from Tanwar et al. (2021), Table 1   •   Sampling locations without replacement')
for v in range(0,21,5):
    y = 335-11*v
    label(33,y+5,v)
    parts.append(f'<path d="M62 {y}h700" stroke="#c9d6d6"/>')
for v in [0,10,20,31,40,50,60,70,80,90,100,106]:
    label(55+6.5*v,357,v)
parts.append('<path d="M263.5 100V335" stroke="#506373" stroke-dasharray="4 4"/>')
for method,c in [('trail',green),('random',ochre)]:
    points=' '.join(f'{62+6.5*m},{335-11*s:.2f}' for k,m,s in curve if k==method)
    parts.append(f'<polyline fill="none" stroke="{c}" stroke-width="3" points="{points}"/>')
    value=next(s for k,m,s in curve if k==method and m==31)
    parts.append(f'<circle cx="263.5" cy="{335-11*value}" r="5" fill="{c}"/>')
    label(280,101 if method=='trail' else 191,f'{method.title()} at 31 locations   {value:.2f}',16,c)
label(65,394,'Number of sampled locations   •   Effort and equipment differ between designs')
finish('accumulation')

start('Synthetic survey  /  How counting choices change the result',
      'One taxon   •   21 observations   •   Four fictional stations   •   Events per 100 active camera-trap nights')
for j,ref in enumerate(['previous','retained']):
    label(35+370*j,106,'Gap since '+('previous observation' if not j else 'last retained event'),17)
    for i,gap in enumerate([15,30,60]):
        label(35+j*370,153+76*i,f'{gap} min')
        for a,scenario in enumerate(['confirmed','assume_active']):
            rate=next(r[-1] for r in rates if r[:4]==[scenario,ref,gap,'pooled'])
            x,y,c=100+j*370,132+i*76+24*a,[green,ochre][a]
            parts.append(f'<rect x="{x}" y="{y}" width="{rate*1.28}" height="18" fill="{c}"/>')
            label(x+rate*1.28+7,y+14,f'{rate:.2f}',14,c)
label(35,370,'13 confirmed active nights',16,green)
label(405,370,'15 nights if unknown time was active',16,ochre)
label(35,398,'An exact interval starts a new event. The second scenario assumes no additional observations.')
finish('sensitivity')

start('Synthetic survey  /  Same stations, different apparent peaks',
      'Gap from previous observation   •   13 confirmed nights   •   Each clock hour has 13 active station-hours')
for j,gap in enumerate([30,60]):
    y=193+135*j
    label(26,y-83,f'{gap} min',16)
    parts.append(f'<path d="M98 {y}h672" stroke="#aebfbe"/>')
    for hour in range(24):
        n=next(r[4] for r in hourly if r[:4]==['confirmed','previous',gap,hour])
        x=100+28*hour
        parts.append(f'<rect x="{x}" y="{y-n*19}" width="21" height="{n*19}" fill="{green}"/>')
        if n:
            label(x+6,y-n*19-4,n)
        label(x+2,y+18,f'{hour:02}',12)
label(100,376,'Local hour (IST)   •   Bars show event starts, including those around midnight')
label(100,399,'Fictional observations only. Empty bins here had working cameras.')
finish('hours')

start('Synthetic station maps  /  A hotspot depends on the rules',
      'Fictional 2 × 2 layout   •   Events per 100 active camera-trap nights   •   Gap from previous observation')
for j,(gap,scenario,title) in enumerate([(30,'confirmed','30 min  /  13 nights'),
                                         (60,'confirmed','60 min  /  13 nights'),
                                         (30,'assume_active','30 min  /  15 nights')]):
    label(30+260*j,107,title,17)
    for i,station in enumerate('ABCD'):
        row=next(r for r in rates if r[:4]==[scenario,'previous',gap,station])
        x,y=30+j*260+i%2*113,125+i//2*105
        col='#e2ebe8' if not row[-1] else '#a8dbcb' if row[-1]<=100 else '#11645b' if row[-1]<=200 else '#073545'
        ink='white' if row[-1]>100 else '#163441'
        parts.append(f'<rect x="{x}" y="{y}" width="109" height="101" fill="{col}"/>')
        label(x+10,y+22,station,15,ink)
        label(x+10,y+57,f'{row[-1]:.1f}',23,ink)
        label(x+10,y+83,f'{row[4]} events / {row[5]:g} n',13,ink)
label(30,365,'Cell labels give station, rate, events and active nights (n). Darker cells have higher rates.')
label(30,389,'Only the right panel treats two uncertain nights at B as active with no additional events.')
finish('maps')
