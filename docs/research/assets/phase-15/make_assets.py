import csv, html
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK = "#1f2933"
MUTED = "#52606d"
GRID = "#d9e2ec"
KIND = {
    "reuse": ("#2e7d5b", "#e8f5ee"),
    "host": ("#1f5f8b", "#e6f0f7"),
    "modify": ("#b7791f", "#fdf3e0"),
    "build": ("#b03a2e", "#fbe9e7"),
    "optional": ("#6b7280", "#f3f4f6"),
}
COLOR = {"Reuse directly": KIND["reuse"], "Self-host": KIND["host"],
         "Modify and integrate": KIND["modify"], "Build independently": KIND["build"],
         "Defer": KIND["optional"], "Reject": KIND["build"]}

def head(w, h):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Segoe UI, Arial, sans-serif">',
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
            '<defs><marker id="a" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">'
            '<path d="M0,0 L0,6 L9,3 z" fill="#52606d"/></marker></defs>']

def box(x, y, w, h, title, sub, kind):
    stroke, fill = KIND[kind]
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>',
           f'<text x="{x+12}" y="{y+24}" font-size="13" font-weight="700" fill="{INK}">{html.escape(title)}</text>']
    for i, line in enumerate(sub):
        out.append(f'<text x="{x+12}" y="{y+44+i*15}" font-size="10.5" fill="{MUTED}">{html.escape(line)}</text>')
    return out

def band_label(y, text):
    return [f'<text x="24" y="{y-12}" font-size="11" font-weight="700" fill="{MUTED}" letter-spacing="1.4">{html.escape(text.upper())}</text>']

def arrow(x1, y1, x2, y2):
    return [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#52606d" stroke-width="1.4" marker-end="url(#a)"/>']

def licence_summary():
    rows = list(csv.DictReader((HERE / "components.csv").open()))
    counts = {}
    for r in rows:
        counts[r["recommendation"]] = counts.get(r["recommendation"], 0) + 1
    order = ["Reuse directly", "Self-host", "Modify and integrate", "Build independently", "Defer", "Reject"]
    W, H = 1080, 520
    out = head(W, H)
    out += [f'<text x="24" y="40" font-size="21" font-weight="700" fill="{INK}">Reuse decisions for 64 components</text>',
            f'<text x="24" y="64" font-size="12" fill="{MUTED}">Counts from components.csv. Licence screen: 49 pass, 10 review, 3 blocked, 2 custom builds.</text>']
    x0, maxv, scale = 230, max(counts.values()), 22
    for i, key in enumerate(order):
        y = 110 + i * 58
        stroke, fill = COLOR[key]
        val = counts.get(key, 0)
        out += [f'<text x="24" y="{y+20}" font-size="13" fill="{INK}">{html.escape(key)}</text>',
                f'<rect x="{x0}" y="{y}" width="{val*scale}" height="28" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>',
                f'<text x="{x0+val*scale+10}" y="{y+20}" font-size="13" font-weight="700" fill="{INK}">{val}</text>']
    out += [f'<text x="24" y="{110+6*58+18}" font-size="10.5" fill="{MUTED}">Defer is large because many components are useful later but add no first-release value.</text>']
    out.append("</svg>")
    (HERE / "licence-summary.svg").write_text("\n".join(out))

def architecture():
    W, H = 1240, 900
    out = head(W, H)
    out += [f'<text x="24" y="36" font-size="22" font-weight="700" fill="{INK}">Proposed self-hosted BioTrack architecture</text>',
            f'<text x="24" y="60" font-size="12" fill="{MUTED}">No arrow requires a government portal or a hosted third-party API. Optional pieces are grey.</text>']
    legend = [("Reuse", "reuse"), ("Self-host", "host"), ("Modify", "modify"), ("Build", "build"), ("Optional", "optional")]
    lx = 24
    for label, kind in legend:
        stroke, fill = KIND[kind]
        out += [f'<rect x="{lx}" y="74" width="14" height="14" rx="3" fill="{fill}" stroke="{stroke}"/>',
                f'<text x="{lx+20}" y="86" font-size="11" fill="{MUTED}">{label}</text>']
        lx += 116
    bands = [
        (120, "Field", [("Camera trap (SD card)", ["Burst stills and video"], "reuse"),
                         ("Connected camera (RTSP/ONVIF)", ["Powered post, optional"], "optional"),
                         ("Kerala systems", ["HAWK, WildWatch, REACH: link only"], "optional")]),
        (230, "Edge", [("AddaxAI Desktop", ["Card import and review (MIT)"], "reuse"),
                        ("MediaMTX / Frigate", ["Stream ingest, optional NVR (MIT)"], "host"),
                        ("SQLite WAL journal", ["Offline, resumable (public domain)"], "reuse")]),
        (340, "AI", [("MegaDetector", ["Blank, animal, person (MIT)"], "reuse"),
                      ("SpeciesNet", ["2,000+ labels (Apache-2.0)"], "modify"),
                      ("ONNX Runtime", ["CPU inference (MIT)"], "reuse")]),
        (450, "Store", [("PostgreSQL + PostGIS", ["Records and spatial (GPL-2.0)"], "host"),
                         ("SeaweedFS", ["Private media (Apache-2.0)"], "host"),
                         ("Camtrap DP 1.0.2", ["Exchange contract (MIT)"], "reuse")]),
        (560, "Services", [("FastAPI review", ["Corrections and audit (MIT)"], "reuse"),
                            ("Analytics", ["Python + camtrapR service (GPL)"], "modify"),
                            ("Alerts", ["Apprise + Gotify; queue is custom"], "host")]),
        (670, "Access", [("Keycloak + Casbin", ["Three tiers (Apache-2.0)"], "host"),
                          ("Leaflet + H3", ["Maps and coarsening (BSD/Apache)"], "reuse"),
                          ("Sensitive-location policy", ["Masking and audit (build)"], "build")]),
        (780, "Users", [("Forest administrator", ["Full, logged"], "optional"),
                         ("Approved researcher", ["Project-scoped"], "optional"),
                         ("Student / public", ["Coarsened aggregates"], "optional")]),
    ]
    for y, label, items in bands:
        out += band_label(y, label)
        n = len(items); margin, gap = 60, 30
        bw = (W - 2 * margin - gap * (n - 1)) / n
        for i, (title, sub, kind) in enumerate(items):
            out += box(margin + i * (bw + gap), y, bw, 66, title, sub, kind)
        if y < 780:
            for x in (300, 620, 940):
                out += arrow(x, y + 70, x, y + 104)
    out += [f'<text x="24" y="880" font-size="10.5" fill="{MUTED}">Kerala systems stay at the edge: linked by permit or approved API, never imported as code.</text>']
    out.append("</svg>")
    (HERE / "architecture.svg").write_text("\n".join(out))

def roadmap():
    W, H = 1080, 720
    out = head(W, H)
    out += [f'<text x="24" y="38" font-size="22" font-weight="700" fill="{INK}">Integration order and dependencies</text>',
            f'<text x="24" y="62" font-size="12" fill="{MUTED}">M0 is a gate. M1 and M2 can run in parallel. M6 starts only after M4 and M5.</text>']
    nodes = {
        "M0": (410, 100, "M0 · Licence and standards gate", ["1–2 weeks · freeze Camtrap DP", "legal review of NC and AGPL"], "build"),
        "M1": (150, 220, "M1 · Offline import", ["2–4 weeks · SQLite, AddaxAI", "adapter, duplicate and resume"], "reuse"),
        "M2": (670, 220, "M2 · AI baseline", ["4–8 weeks · MegaDetector,", "SpeciesNet, Kerala test set"], "modify"),
        "M3": (410, 340, "M3 · Storage and API", ["6–10 weeks · PostGIS, SeaweedFS", "FastAPI, review and correction"], "host"),
        "M4": (150, 460, "M4 · Analytics and exports", ["10–14 weeks · effort, RAI,", "diversity, Camtrap DP export"], "reuse"),
        "M5": (670, 460, "M5 · Alerts and incidents", ["12–16 weeks · queue, Apprise,", "acknowledgement, escalation"], "host"),
        "M6": (410, 580, "M6 · Three-tier web and pilot", ["14–20 weeks · Keycloak, Casbin,", "masking, shadow pilot"], "build"),
    }
    for key, (x, y, title, sub, kind) in nodes.items():
        out += box(x, y, 300, 82, title, sub, kind)
    edges = [("M0", "M1"), ("M0", "M2"), ("M1", "M3"), ("M2", "M3"),
             ("M3", "M4"), ("M3", "M5"), ("M4", "M6"), ("M5", "M6")]
    points = {k: (v[0] + 150, v[1]) for k, v in nodes.items()}
    for a, b in edges:
        x1, y1 = points[a]; x2, y2 = points[b]
        if a == "M0" and b == "M1":
            out += [f'<path d="M{x1-60},{y1+82} L{x1-60},{y2-20} L{x2+60},{y2-20}" fill="none" stroke="#52606d" stroke-width="1.4" marker-end="url(#a)"/>']
        elif a == "M0" and b == "M2":
            out += [f'<path d="M{x1+60},{y1+82} L{x1+60},{y2-20} L{x2-60},{y2-20}" fill="none" stroke="#52606d" stroke-width="1.4" marker-end="url(#a)"/>']
        elif a == "M4" and b == "M6":
            out += [f'<path d="M{x1},{y1+82} L{x1},{y2-20} L{x2-60},{y2-20}" fill="none" stroke="#52606d" stroke-width="1.4" marker-end="url(#a)"/>']
        elif a == "M5" and b == "M6":
            out += [f'<path d="M{x2},{y1+82} L{x2},{y2-20} L{x1+60},{y2-20}" fill="none" stroke="#52606d" stroke-width="1.4" marker-end="url(#a)"/>']
        else:
            out += arrow(x1, y1 + 82, x2, y2 - 4)
    out += [f'<text x="24" y="700" font-size="10.5" fill="{MUTED}">Durations are estimates, not commitments. Acceptance measures and stop conditions are in the integration plan.</text>']
    out.append("</svg>")
    (HERE / "roadmap.svg").write_text("\n".join(out))

licence_summary()
architecture()
roadmap()
print("wrote licence-summary.svg, architecture.svg, roadmap.svg")
