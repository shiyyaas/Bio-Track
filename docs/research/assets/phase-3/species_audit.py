"""Regenerate the Phase 3 target-species audit (taxonomy, IUCN, CITES).

Requires network access (GBIF species API and Wikidata Query Service). The
committed species-audit.csv is a dated snapshot; run with --check to see whether
the upstream backbones have drifted. The WPA 2022 schedule column cannot be
fetched programmatically and is transcribed from the India Code schedule files.
"""
import csv
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = {'User-Agent': 'BioTrack-species-audit/1.0 (+research)'}

# India Code, Wild Life (Protection) Act 1972 as amended by Act 18 of 2022
# (Schedules substituted w.e.f. 1 April 2023). Schedule I: rid=759; Schedule II: rid=760.
# Values are (schedule, entry reference) transcribed from that text.
WPA = {
    'Asian elephant': ('I', 'Sch I Part A #83 (Elephas maximus)'),
    'Tiger': ('I', 'Sch I Part A #49 (Panthera tigris)'),
    'Leopard': ('I', 'Sch I Part A #43 (Panthera pardus)'),
    'Wild boar': ('II', 'Sch II Part A #23 (Sus scrofa)'),
    'Lion-tailed macaque': ('I', 'Sch I Part A #131 (Macaca silenus)'),
    'Nilgiri tahr': ('I', 'Sch I Part A #156 (Nilgiritragus hylocrius)'),
    'Malabar grey hornbill': ('I', 'Sch I Part B #53 (Ocyceros griseus)'),
    'Great hornbill': ('I', 'Sch I Part B #52 (Buceros bicornis)'),
    'Small Indian civet': ('I', 'Sch I Part A #55 (Viverricula indica)'),
    'Stripe-necked mongoose': ('I', 'Sch I Part A #102 (as Urva vitticolla)'),
    'Leopard cat': ('I', 'Sch I Part A #44 (Prionailurus bengalensis)'),
    'Nilgiri marten': ('I', 'Sch I Part A #93 (Martes gwatkinsii)'),
    'Brown palm civet': ('I', "Sch I Part A #51 (Jerdon's Palm Civet, Paradoxurus jerdoni)"),
    'Indian giant squirrel': ('I', 'Sch I Part A #149 (Ratufa indica)'),
    'Gaur group': ('I', 'Sch I Part A #175 (Bos gaurus)'),
    'Dhole': ('I', 'Sch I Part A #20 (Cuon alpinus)'),
    'Sloth bear': ('I', 'Sch I Part A #18 (Melursus ursinus)'),
    'Sambar': ('I', 'Sch I Part A #65 (Rusa unicolor)'),
    'Chital': ('II', 'Sch II Part A #11 (Axis axis)'),
    'Nilgiri langur': ('I', 'Sch I Part A #134 (Semnopithecus johnii)'),
}

# Name pairs where the GBIF backbone differs from IUCN / the Indian schedule.
NOTE = {
    'Nilgiri tahr': 'GBIF accepts Hemitragus hylocrius; IUCN and WPA use Nilgiritragus hylocrius',
    'Stripe-necked mongoose': 'GBIF accepts Herpestes vitticollis; WPA lists Urva vitticolla',
    'Gaur group': 'GBIF accepts Bos frontalis gaurus; IUCN and WPA use Bos gaurus',
}


def _get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40))


def _sparql(name):
    q = ('SELECT ?item ?iucnLabel ?citesLabel ?spid WHERE {'
         ' ?item wdt:P225 "%s".'
         ' OPTIONAL{?item wdt:P141 ?iucn}.'
         ' OPTIONAL{?item wdt:P7603 ?cites}.'
         ' OPTIONAL{?item wdt:P2040 ?spid}.'
         ' SERVICE wikibase:label { bd:serviceParam wikibase:language "en". } } LIMIT 1' % name)
    data = urllib.parse.urlencode({'query': q, 'format': 'json'}).encode()
    req = urllib.request.Request('https://query.wikidata.org/sparql', data=data,
                                 headers={**UA, 'Accept': 'application/sparql-results+json'})
    b = json.load(urllib.request.urlopen(req, timeout=45))['results']['bindings']
    return b[0] if b else {}


def build():
    rows = []
    for r in csv.DictReader((HERE / 'coverage.csv').open()):
        target = r['target']
        m = _get('https://api.gbif.org/v1/species/match?name=' + urllib.parse.quote(target))
        if m.get('acceptedUsageKey') and m['acceptedUsageKey'] != m['usageKey']:
            acc = _get('https://api.gbif.org/v1/species/%d' % m['acceptedUsageKey'])['scientificName']
        else:
            acc = m.get('scientificName', '')
        acc_binom = ' '.join(acc.split()[:2]) if acc else r['gbif_species']

        iucn = cites = spid = item = ''
        iucn_name = ''
        for cand in dict.fromkeys([target, acc_binom, r['gbif_species']]):
            try:
                b = _sparql(cand)
            except Exception:
                b = {}
            if not b:
                continue
            if not iucn and b.get('iucnLabel', {}).get('value'):
                iucn = b['iucnLabel']['value']
                iucn_name = cand
            if not cites and b.get('citesLabel', {}).get('value'):
                cites = b['citesLabel']['value'].replace(' of CITES', '').replace('Appendix', 'App.')
            if not spid and b.get('spid', {}).get('value'):
                spid = b['spid']['value']
            if not item and b.get('item', {}).get('value'):
                item = b['item']['value'].rsplit('/', 1)[-1]
            if iucn and cites:
                break
            time.sleep(0.2)

        sched, ref = WPA[r['common_name']]
        rows.append({
            'common_name': r['common_name'],
            'repo_target': target,
            'gbif_status': m.get('status', ''),
            'gbif_accepted_name': acc_binom,
            'iucn_name_used': iucn_name,
            'iucn_category': iucn.upper() if iucn else '',
            'cites_appendix': cites,
            'speciesplus_id': spid,
            'wpa_2022_schedule': sched,
            'wpa_schedule_ref': ref,
            'notes': NOTE.get(r['common_name'], ''),
        })
    return rows


def main():
    rows = build()
    assert len(rows) == 20, len(rows)
    assert all(r['wpa_2022_schedule'] in ('I', 'II', 'III') for r in rows)
    fields = list(rows[0].keys())
    out = HERE / 'species-audit.csv'
    if '--check' in sys.argv and out.exists():
        old = {r['repo_target']: r for r in csv.DictReader(out.open())}
        drift = []
        for r in rows:
            o = old.get(r['repo_target'], {})
            for k in ('gbif_status', 'gbif_accepted_name', 'iucn_category', 'cites_appendix'):
                if o.get(k, '') != r[k]:
                    drift.append((r['repo_target'], k, o.get(k, ''), r[k]))
        for d in drift:
            print('DRIFT', *d)
        print('rows', len(rows), 'drift', len(drift))
        return 0 if not drift else 1
    with out.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    sch1 = sum(r['wpa_2022_schedule'] == 'I' for r in rows)
    print('wrote', out.name, '| Schedule I:', sch1, 'Schedule II:', len(rows) - sch1)
    return 0


if __name__ == '__main__':
    sys.exit(main())
