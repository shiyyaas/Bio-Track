"""Compare routing from two published archives. Read metadata only, never fetch media."""
import csv
import hashlib
import json
from pathlib import Path
import sys
from zipfile import ZipFile

HASHES = {
    'a.zip': '35ae11adf913a42ca2afb2da17ac8b45034bc5cd0d0a2244e5ee1243d715efe1',
    'b.zip': 'ad5cf28384921f9138f812f9e5a383cdf74c598815ba87506f632ad2a1fa2266',
    'labels.zip': 'bf5f1591fcb16c9fb7627e3cb6579fd791a9923a0ecee5d0e3d18097877a513d',
}


def load(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != HASHES[path.name]:
        raise ValueError('Unexpected input version ' + path.name)
    with ZipFile(path) as archive:
        member, = archive.namelist()
        with archive.open(member) as stream:
            return json.load(stream)


def scores(path):
    data = load(path)
    assert data['detection_categories']['1'] == 'animal'
    result = {}
    for item in data['images']:
        if item.get('failure') or item.get('detections') is None:
            continue
        name = item['file']
        assert name not in result
        result[name] = max((box['conf'] for box in item['detections']
                            if box['category'] == '1'), default=0)
    print(path.name, len(data['images']), 'rows,', len(result), 'readable')
    return result


def compare(unit, pairs):
    for threshold in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 0.9):
        cells = [0] * 4
        for a, b in pairs:
            cells[2 * (a >= threshold) + (b >= threshold)] += 1
        neither, only_b, only_a, both = cells
        yield [unit, threshold, len(pairs), both, only_a, only_b, neither,
               both + only_a, both + only_b, only_a + only_b]


def main(root):
    a, b = scores(root / 'a.zip'), scores(root / 'b.zip')
    common = a.keys() & b.keys()
    groups = {}
    for image in load(root / 'labels.zip')['images']:
        name = image['file_name']
        if name not in common:
            continue
        assert image['seq_id'] is not None
        pair = groups.setdefault((image['location'], image['seq_id']), [0, 0])
        pair[0] = max(pair[0], a[name])
        pair[1] = max(pair[1], b[name])
        common.remove(name)
    assert not common, 'Unmatched WCS names'
    with open('routing.csv', 'w', newline='') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow('unit threshold total both only_a only_b neither selected_a selected_b disagreement'.split())
        writer.writerows(compare('image', [(a[k], b[k]) for k in a.keys() & b.keys()]))
        writer.writerows(compare('sequence', groups.values()))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
