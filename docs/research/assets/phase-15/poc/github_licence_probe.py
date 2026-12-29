"""Collect licence and maintenance metadata for every GitHub component in components.csv.
Requires GITHUB_TOKEN. Writes ../repository-metadata.csv.
"""
import csv, json, os, re, time, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent
H = {"Accept": "application/vnd.github+json", "User-Agent": "BioTrack-reuse-research"}
if os.environ.get("GITHUB_TOKEN"):
    H["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]

repos = []
for row in csv.DictReader((ASSETS / "components.csv").open()):
    m = re.match(r"https://github\.com/([^/]+/[^/#?]+)", row["repo"])
    if m and m.group(1) not in repos:
        repos.append(m.group(1))
for extra in ["shiyyaas/Bio-Track", "PADAS/er-server", "PADAS/das-web-react", "PADAS/gundi-core"]:
    if extra not in repos:
        repos.append(extra)

rows = []
for full in repos:
    try:
        with urllib.request.urlopen(urllib.request.Request(
                "https://api.github.com/repos/" + full, headers=H), timeout=40) as r:
            d = json.load(r)
        rows.append({
            "full_name": full, "url": d.get("html_url", ""),
            "licence_spdx": (d.get("license") or {}).get("spdx_id") or "NONE",
            "stars": d.get("stargazers_count", ""), "archived": d.get("archived", ""),
            "last_push": (d.get("pushed_at") or "")[:10], "language": d.get("language", ""),
            "description": (d.get("description") or "")[:160],
        })
    except Exception as e:
        rows.append({"full_name": full, "url": "", "licence_spdx": "ERROR",
                     "stars": "", "archived": "", "last_push": "", "language": "",
                     "description": str(e)[:120]})
    time.sleep(0.1)

with (ASSETS / "repository-metadata.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
    w.writeheader(); w.writerows(rows)
print(f"wrote {len(rows)} repository rows")
