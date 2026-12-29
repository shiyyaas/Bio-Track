"""Sample-size planning for validating BioTrack proportions and rare failures.

No third-party dependencies. Writes:
  sample-size.csv   required independent trials per expected proportion and target 95% Wilson half-width
  zero-failure.csv  one-sided 95% upper bound on failure rate for n trials with zero failures
  sample-size.svg   chart of required trials against expected proportion

Run from an empty scratch directory; the script writes files into the cwd.
    python3 sample_size.py
then compare the outputs with the committed copies.
"""
from __future__ import annotations

import math

Z = 1.959963985  # two-sided 95% normal quantile


def wilson_half_width(p: float, n: int) -> float:
    """Half-width of the Wilson score interval for x = round(n*p) successes, as a fraction."""
    x = round(p * n)
    p_hat = x / n
    denom = 1.0 + Z * Z / n
    centre = (p_hat + Z * Z / (2 * n)) / denom
    half = (Z / denom) * math.sqrt(p_hat * (1 - p_hat) / n + Z * Z / (4 * n * n))
    lo, hi = max(0.0, centre - half), min(1.0, centre + half)
    return (hi - lo) / 2.0


def required_n(p: float, half_width: float) -> int:
    """Smallest n whose Wilson half-width at expected p does not exceed the target."""
    n = 1
    while wilson_half_width(p, n) > half_width:
        n += 1
    return n


def main() -> None:
    proportions = [0.50, 0.70, 0.80, 0.90, 0.95, 0.98]
    widths = [0.02, 0.03, 0.05, 0.10]

    rows = ["expected_proportion,half_width,n_required,n_conservative_p05,n_satisfies_at_expected"]
    for p in proportions:
        for w in widths:
            n = required_n(p, w)
            n_cons = required_n(0.5, w)
            # self-check: the chosen n must meet the width at the expected proportion
            assert wilson_half_width(p, n) <= w + 1e-12
            assert wilson_half_width(p, n - 1) > w
            rows.append(f"{p:.2f},{w:.2f},{n},{n_cons},{wilson_half_width(p, n):.4f}")
    with open("sample-size.csv", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(rows) + "\n")

    # Zero-failure upper bound: 1 - alpha**(1/n), alpha = 0.05 (one-sided 95%).
    zf = ["n_trials,upper95_failure_rate,n_needed_for_2pct,n_needed_for_1pct"]
    n_2 = math.ceil(math.log(0.05) / math.log(1 - 0.02))
    n_1 = math.ceil(math.log(0.05) / math.log(1 - 0.01))
    for n in [30, 50, 100, 149, 299, 500]:
        ub = 1 - 0.05 ** (1 / n)
        zf.append(f"{n},{ub:.4f},{n_2},{n_1}")
    with open("zero-failure.csv", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(zf) + "\n")

    write_svg(proportions, widths)

    print(f"n for <=2% miss (zero observed): {n_2}")
    print(f"n for <=1% miss (zero observed): {n_1}")
    print(f"n at p=0.5, w=0.05: {required_n(0.5, 0.05)}")


def write_svg(proportions, widths) -> None:
    W, H = 820, 460
    ml, mr, mt, mb = 78, 150, 34, 56
    pw, ph = W - ml - mr, H - mt - mb
    ymax = 2600.0
    colours = {0.02: "#1b4965", 0.03: "#2a7f9e", 0.05: "#5fa8d3", 0.10: "#c0d6e4"}

    def sx(p):
        return ml + (p - 0.5) / (0.98 - 0.5) * pw

    def sy(n):
        return mt + ph - min(n, ymax) / ymax * ph

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}"><title>Independent trials needed for a 95% Wilson half-width</title>',
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
    ]
    for n in range(0, int(ymax) + 1, 500):
        y = sy(n)
        parts.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{ml + pw}" y2="{y:.1f}" stroke="#e6e6e6"/>')
        parts.append(f'<text x="{ml - 8}" y="{y + 4:.1f}" font-family="sans-serif" font-size="11" '
                     f'text-anchor="end" fill="#444">{n}</text>')
    parts.append(f'<line x1="{ml}" y1="{mt + ph}" x2="{ml + pw}" y2="{mt + ph}" stroke="#333"/>')
    parts.append(f'<line x1="{ml}" y1="{mt}" x2="{ml}" y2="{mt + ph}" stroke="#333"/>')
    for p in [0.5, 0.6, 0.7, 0.8, 0.9, 0.98]:
        x = sx(p)
        parts.append(f'<text x="{x:.1f}" y="{mt + ph + 20}" font-family="sans-serif" font-size="11" '
                     f'text-anchor="middle" fill="#444">{p:.2f}</text>')
    parts.append(f'<text x="{ml + pw / 2:.1f}" y="{H - 14}" font-family="sans-serif" font-size="13" '
                 f'text-anchor="middle" fill="#222">Expected proportion (e.g. recall or task success)</text>')
    parts.append(f'<text transform="translate(20,{mt + ph / 2:.1f}) rotate(-90)" font-family="sans-serif" '
                 f'font-size="13" text-anchor="middle" fill="#222">Independent trials required</text>')
    parts.append(f'<text x="{ml + 6}" y="{mt - 10}" font-family="sans-serif" font-size="13" fill="#111">'
                 f'Trials for a 95% Wilson half-width, by width</text>')
    for w in widths:
        pts = " ".join(f"{sx(p):.1f},{sy(required_n(p, w)):.1f}" for p in proportions)
        cx, cy = sx(0.98) + 12, sy(required_n(0.98, w))
        parts.append(f'<polyline points="{pts}" fill="none" stroke="{colours[w]}" stroke-width="2.4"/>')
        parts.append(f'<text x="{cx}" y="{cy + 4:.1f}" font-family="sans-serif" font-size="12" '
                     f'fill="{colours[w]}">&#177;{w:.2f}</text>')
    parts.append("</svg>")
    with open("sample-size.svg", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(parts) + "\n")


if __name__ == "__main__":
    main()
