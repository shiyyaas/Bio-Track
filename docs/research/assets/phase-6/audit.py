"""Reproduce the Phase 6 metadata comparison. No model or media required."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

here = Path(__file__).resolve().parent
root = Path(sys.argv[1])
for row in csv.DictReader((here / 'sources.csv').open()):
    if row['audit_sha256']:
        data = (root / row['file']).read_bytes()
        if hashlib.sha256(data).hexdigest() != row['audit_sha256']:
            raise ValueError('Check source revision: ' + row['file'])

targets = list(csv.DictReader((here.parent / 'phase-3/coverage.csv').open()))
catalogue = (root / 'zoo').read_text()
classes = json.loads(re.search(r'"IND-ADS-v1":(\[.*?\])', catalogue)[1])
assert len(classes) == len(set(classes)) == 40
# Manual common-name crosswalk in the order of the Phase 3 scientific names.
links = dict(zip('Elephas Panthera_tigris Panthera_pardus Sus Macaca Nilgiritragus Ocyceros Buceros Viverricula Urva Prionailurus Martes Paradoxurus Ratufa Bos Cuon Melursus Rusa Axis Semnopithecus'.split(),
                 'elephant|tiger|leopard|wild pig|||birds|birds|small indian civet||||palm civet||gaur|dhole|sloth bear|sambar|chital|langur'.split('|'), strict=True))
card = (root / 'v4.0.1a.md').read_text()
parts = re.split(r'^## (?:Train|Validation|Test) data for classifier', card, flags=re.M)[1:]
assert len(parts) == 3

def labels(file):
    return [s.strip().split(';') for s in (root / file).read_text().splitlines()]

def name(line):
    return ' '.join(line[4:6])

def read_version(v):
    lines = labels('speciesnet_labels_' + v + '.txt')
    geo = json.loads((root / ('geofence_release_' + v + '.json')).read_text())
    matches = {}
    for line in lines:
        rule = geo.get(';'.join(line[1:6]), {})
        allowed = rule.get('allow', {})
        blocked = rule.get('block', {})
        if (allowed and 'IND' not in allowed) or blocked.get('IND') == []:
            status = 'blocked'
        else:
            status = 'listed' if 'IND' in allowed else 'unrestricted'
        matches.setdefault(name(line), set()).add(status)
    return lines, matches

old, a = read_version('4.0')
new, b = read_version('4.1')
mapping = labels('mapping')
assert len(old) == len(mapping) == 2498 and len(new) == 2509
with open('coverage.csv', 'w', newline='') as out:
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow('target,scientific_name,4.0_IND,4.1_IND,mapped_4.0_name,card_train,card_validation,card_test,IND_ADS_label,interpretation'.split(','))
    for target in targets:
        sci = target['target']
        key = sci.lower()
        regional = links[sci.replace(' ', '_') if sci.startswith('Panthera ') else sci.split()[0]]
        assert not regional or regional in classes
        kind = ('none' if not regional else 'broad' if regional in {'birds','langur','palm civet'}
                else 'candidate')
        counts = []
        for part in parts:
            nums = [int(n) for label, n in re.findall(r'^\| ([^|]+) \| (\d+) \|', part, re.M)
                    if name(label.split(';')) == key]
            counts.append(sum(nums) if nums else '')
        mapped = sorted({name(y).strip() for x, y in zip(old, mapping) if name(x) == key})
        writer.writerow([target['common_name'], sci, *['/'.join(sorted(d.get(key, []))) for d in (a,b)],
                         '/'.join(mapped), *counts, regional, kind])
