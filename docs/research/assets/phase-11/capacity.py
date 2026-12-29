"""Illustrative planning arithmetic. Python 3, standard library. Writes to stdout."""
from itertools import product
import csv
import sys

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow("cameras triggers_per_camera_day triggers_per_second originals_gb_day originals_tb_30d previews_gb_day all_media_mbps load_fraction catchup_hours".split())
for cameras, triggers in product((10, 50, 200), (50, 500, 2000)):
    daily = cameras * triggers
    rate = daily / 86400
    gb = daily * 1.8 / 1000
    service = 2  # triggers/s across the survey pool, hypothetical
    hours = round(12 * rate / (service - rate), 3) if rate < service else "unstable"
    out.writerow([cameras, triggers, round(rate, 5), gb, round(gb * .03, 4),
                  round(daily * .1 * .03 / 1000, 5), round(gb * 8000 / 86400, 4),
                  round(rate / service, 5), hours])
