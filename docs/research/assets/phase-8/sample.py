"""Sample 2021 WorldCover. Run from a scratch directory with GDAL CLI and NumPy."""
from pathlib import Path
import csv, json, hashlib, subprocess, sys

root = Path(__file__).resolve().parent
inputs = Path(sys.argv[1]).resolve()
files = []
for r in csv.DictReader((root / 'inputs.csv').open()):
    f = inputs / r['file']
    if hashlib.sha256(f.read_bytes()).hexdigest() != r['sha256']:
        raise ValueError('Revision mismatch: ' + f.name)
    files.append(str(f))
features = [g for g in json.loads(Path(files[0]).read_bytes())['features']
            if g['properties']['shapeISO'] == 'IN-KL']
assert len(features) == 1
Path('kerala.geojson').write_text(json.dumps(features[0]))
subprocess.run(['gdalbuildvrt','-q','mosaic.vrt',*files[1:]],check=True)
subprocess.run('gdalwarp -q -t_srs EPSG:32643 -tr 250 250 -tap -ovr NONE -et 0 -r near -cutline kerala.geojson -crop_to_cutline -dstnodata 0 -of AAIGrid mosaic.vrt sample.asc'.split(),check=True)
