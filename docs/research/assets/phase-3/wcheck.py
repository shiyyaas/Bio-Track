import json,zipfile,collections,csv
with zipfile.ZipFile('labels.zip') as z:
 data=json.load(z.open('wcs_camera_traps.json'))
print(len(data['images']),len(data['annotations']),collections.Counter(x['country_code'] for x in data['images']))
names={r['id']:r['name'] for r in data['categories']}
targets=set(open('targets.txt').read().splitlines())
by_image=collections.defaultdict(set)
for a in data['annotations']:
 n=names[a['category_id']]
 if n in targets:by_image[a['image_id']].add(n)
groups=collections.defaultdict(list)
for r in data['images']:
 for n in by_image.get(r['id'],[]):groups[n].append(r)
with open('wcs-summary.csv','w') as out:
 w=csv.writer(out,lineterminator='\n')
 w.writerow(['label','images','sequences','locations','country_codes','flagged_corrupt'])
 for n,rows in sorted(groups.items()):
  w.writerow([n,len(rows),len({r['seq_id'] for r in rows}),len({r['location'] for r in rows}),' '.join(sorted({r['country_code'] for r in rows})),sum(bool(r['corrupt']) for r in rows)])
