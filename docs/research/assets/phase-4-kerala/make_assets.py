"""Render the Phase 4 Kerala coverage chart and early-warning workflow.

Dependency-free. Reads the committed CSVs and rewrites the SVGs in this folder.
Run from anywhere: python3 make_assets.py
"""
import csv
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
INK = "#1f2933"
MUTED = "#52606d"
GRID = "#d9e2ec"


def read(name):
    with (HERE / name).open() as f:
        return list(csv.DictReader(f))


def coverage_svg():
    ew = read("early-warning-matrix.csv")
    rs = read("research-matrix.csv")
    assert len(ew) == 9, len(ew)
    assert len(rs) == 7, len(rs)

    def score(rows, key):
        feats = [k for k in rows[0] if k not in (key, "source_ids")]
        return sorted(((r[key], sum(1 for k in feats if r[k] == "Y")) for r in rows),
                      key=lambda x: (-x[1], x[0]))

    ew_rows = score(ew, "system")
    rs_rows = score(rs, "platform")
    maxv = 14
    W, row_h, top = 1040, 30, 0
    panels = [("Early-warning features verified", ew_rows, "#2f6f9f"),
              ("Research and biodiversity features verified", rs_rows, "#2e7d5b")]
    height = 100 + sum(70 + row_h * len(r) for _, r, _ in panels) + 40
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}" font-family="Segoe UI, Arial, sans-serif">',
           f'<rect width="{W}" height="{height}" fill="#ffffff"/>',
           '<text x="24" y="34" font-size="20" font-weight="700" fill="' + INK + '">Kerala system feature coverage</text>',
           '<text x="24" y="56" font-size="12" fill="' + MUTED + '">Bars count only documented "Y" cells in the companion matrices. P and ? are excluded, so a short bar means undocumented, not absent.</text>']
    y = 80
    for title, rows, color in panels:
        out.append(f'<text x="24" y="{y}" font-size="14" font-weight="700" fill="{INK}">{escape(title)}</text>')
        y += 20
        label_w, bar_x = 300, 330
        bar_max = W - bar_x - 90
        for name, n in rows:
            out.append(f'<text x="24" y="{y + 18}" font-size="12" fill="{INK}">{escape(name)}</text>')
            w = 0 if n == 0 else max(2, int(bar_max * n / maxv))
            out.append(f'<rect x="{bar_x}" y="{y + 6}" width="{w}" height="16" rx="3" fill="{color}"/>')
            out.append(f'<text x="{bar_x + w + 8}" y="{y + 18}" font-size="12" fill="{MUTED}">{n}</text>')
            y += row_h
        y += 24
    out.append(f'<text x="24" y="{height - 16}" font-size="11" fill="{MUTED}">Source: assets/phase-4-kerala/early-warning-matrix.csv and research-matrix.csv. Snapshot 29 December 2026.</text>')
    out.append("</svg>")
    (HERE / "coverage.svg").write_text("\n".join(out))


def workflow_svg():
    steps = read("workflow-steps.csv")
    assert len(steps) == 11, len(steps)
    phase = {"1": ("DETECT", "#2f6f9f"), "2": ("DETECT", "#2f6f9f"), "3": ("DETECT", "#2f6f9f"),
             "4": ("DECIDE", "#b7791f"), "5": ("DECIDE", "#b7791f"), "6": ("DECIDE", "#b7791f"),
             "7": ("RESPOND", "#b03a2e"), "8": ("RESPOND", "#b03a2e"), "9": ("RESPOND", "#b03a2e"),
             "10": ("RECORD", "#2e7d5b"), "11": ("LEARN", "#2e7d5b")}
    W, H = 1220, 96 + 11 * 66 + 30
    x0, box_w, line_h = 24, W - 48, 60
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Segoe UI, Arial, sans-serif">',
           f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
           f'<text x="24" y="34" font-size="20" font-weight="700" fill="{INK}">From camera trigger to field response, and back</text>',
           f'<text x="24" y="56" font-size="12" fill="{MUTED}">Illustrative workflow assembled from documented Kerala systems. Evidence tags: V verified, R reported, U unknown. It is not a claim that one platform performs every step.</text>']
    y = 80
    for i, s in enumerate(steps):
        label, color = phase[s["step"]]
        out.append(f'<rect x="{x0}" y="{y}" width="{box_w}" height="{line_h - 8}" rx="8" fill="#f5f7fa" stroke="{GRID}"/>')
        out.append(f'<rect x="{x0}" y="{y}" width="8" height="{line_h - 8}" rx="4" fill="{color}"/>')
        out.append(f'<circle cx="{x0 + 34}" cy="{y + 26}" r="15" fill="{color}"/>')
        out.append(f'<text x="{x0 + 34}" y="{y + 31}" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">{s["step"]}</text>')
        out.append(f'<text x="{x0 + 60}" y="{y + 22}" font-size="12" font-weight="700" fill="{color}">{escape(label)}</text>')
        out.append(f'<text x="{x0 + 60}" y="{y + 40}" font-size="13" font-weight="700" fill="{INK}">{escape(s["stage"])}</text>')
        body = textwrap.wrap(s["what_happens"], 62)[:1]
        out.append(f'<text x="{x0 + 250}" y="{y + 22}" font-size="11.5" fill="{INK}">{escape(body[0] if body else "")}</text>')
        body2 = textwrap.wrap(s["what_happens"], 62)[1:2]
        if body2:
            out.append(f'<text x="{x0 + 250}" y="{y + 37}" font-size="11.5" fill="{INK}">{escape(body2[0])}</text>')
        out.append(f'<text x="{x0 + 760}" y="{y + 22}" font-size="11" fill="{MUTED}">{escape(s["kerala_examples"])}</text>')
        out.append(f'<text x="{x0 + 760}" y="{y + 40}" font-size="10.5" fill="{color}">Evidence: {escape(s["evidence"])} | Fails: {escape(s["failure_mode"])}</text>')
        if i < len(steps) - 1:
            out.append(f'<line x1="{x0 + 34}" y1="{y + line_h - 8}" x2="{x0 + 34}" y2="{y + line_h}" stroke="{color}" stroke-width="2"/>')
        y += line_h
    out.append(f'<text x="24" y="{H - 12}" font-size="11" fill="{MUTED}">Source: assets/phase-4-kerala/workflow-steps.csv. Snapshot 29 December 2026.</text>')
    out.append("</svg>")
    (HERE / "workflow.svg").write_text("\n".join(out))


if __name__ == "__main__":
    coverage_svg()
    workflow_svg()
    print("wrote coverage.svg and workflow.svg")
