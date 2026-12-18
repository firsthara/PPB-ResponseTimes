"""Build the timeline outputs from the coded statements file.

Reads:  data/statements_coded_v1.csv
Writes: outputs/timeline.svg   (lanes = reasoning groups, x = year, dot colour = proposed remedy)
        data/timeline_sorted.csv (all rows sorted by year, undated rows last)

Run from the repository root:  python3 scripts/build_timeline.py
"""
import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "statements_coded_v1.csv"
SVG_OUT = ROOT / "outputs" / "timeline.svg"
CSV_OUT = ROOT / "data" / "timeline_sorted.csv"

LANES = ["Staffing", "Funding", "Demand", "Prioritization", "Diversion",
         "Tactics", "Technology", "Incident", "Geography", "Narrative"]
PALETTE = {
    "None stated": "#9ca3af",
    "Hire or fill staff": "#2563eb",
    "Divert call types": "#16a34a",
    "Change deployment or focus": "#ea580c",
    "Improve communication, data, or technology": "#9333ea",
    "Change dispatch or triage rules": "#dc2626",
    "Expand online reporting": "#0891b2",
}
YEARS = list(range(2018, 2027))


def year_of(date_text):
    m = re.search(r"(19\d\d|20\d\d)", date_text)
    return int(m.group(1)) if m else None


def main():
    with SRC.open(newline="") as f:
        rows = list(csv.DictReader(f))

    X0, X1, Y0, LANE_H = 170, 1110, 60, 46
    W = 1180
    H = Y0 + LANE_H * len(LANES) + 110

    def xs(y):
        return X0 + (y - YEARS[0]) / (YEARS[-1] - YEARS[0]) * (X1 - X0)

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
        'font-family="Arial,sans-serif" font-size="12">',
        f'<rect width="{W}" height="{H}" fill="white"/>',
        '<text x="20" y="28" font-size="16" font-weight="bold">'
        "Reasoning and proposed remedies over time (undated rows at right)</text>",
    ]
    for y in YEARS:
        out.append(f'<line x1="{xs(y)}" y1="{Y0-10}" x2="{xs(y)}" '
                   f'y2="{Y0+LANE_H*len(LANES)}" stroke="#e5e7eb"/>')
        out.append(f'<text x="{xs(y)}" y="{Y0-16}" text-anchor="middle" '
                   f'fill="#374151">{y}</text>')
    for i, lane in enumerate(LANES):
        y = Y0 + i * LANE_H + LANE_H / 2
        out.append(f'<text x="10" y="{y+4}" fill="#111827">{lane}</text>')
        out.append(f'<line x1="{X0}" y1="{y}" x2="{X1}" y2="{y}" stroke="#f3f4f6"/>')

    undated = []
    slot = defaultdict(int)
    for r in rows:
        y = year_of(r["Date"])
        if r["Reasoning"] not in LANES:
            raise SystemExit(f"Unknown Reasoning value {r['Reasoning']!r} in {r['ID']}")
        lane = LANES.index(r["Reasoning"])
        colour = PALETTE.get(r["Remedy_proposed"], "#000000")
        if y is None:
            undated.append((lane, r, colour))
            continue
        k = slot[(r["Reasoning"], y)]
        slot[(r["Reasoning"], y)] += 1
        cx = xs(y) + (k % 3 - 1) * 9
        cy = Y0 + lane * LANE_H + LANE_H / 2
        title = f'{r["ID"]} | {r["Speaker"]} | {r["Date"]} | {r["Content"]}'
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6" fill="{colour}" '
                   f'stroke="white"><title>{title}</title></circle>')

    ux = X1 + 40
    out.append(f'<text x="{ux}" y="{Y0-16}" fill="#374151">Undated</text>')
    for j, (lane, r, colour) in enumerate(undated):
        cy = Y0 + lane * LANE_H + LANE_H / 2
        title = f'{r["ID"]} | {r["Speaker"]} | {r["Date"]}'
        out.append(f'<circle cx="{ux + (j % 2) * 14}" cy="{cy:.1f}" r="6" fill="{colour}" '
                   f'stroke="white"><title>{title}</title></circle>')

    ly = Y0 + LANE_H * len(LANES) + 30
    out.append(f'<text x="20" y="{ly-8}" font-weight="bold">Proposed remedy (dot colour)</text>')
    for i, (label, colour) in enumerate(PALETTE.items()):
        x = 20 + (i % 4) * 270
        y = ly + (i // 4) * 22
        out.append(f'<circle cx="{x+6}" cy="{y+4}" r="6" fill="{colour}"/>'
                   f'<text x="{x+18}" y="{y+8}">{label}</text>')
    out.append("</svg>")
    SVG_OUT.write_text("\n".join(out), encoding="utf-8")

    def sort_key(r):
        y = year_of(r["Date"])
        return (9999 if y is None else y, r["Date"])

    fields = ["Year", "ID", "Date", "Speaker", "Reasoning", "Remedy_proposed",
              "Remedy_basis", "Predicted_effect", "Content"]
    with CSV_OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, quoting=csv.QUOTE_ALL, extrasaction="ignore")
        w.writeheader()
        for r in sorted(rows, key=sort_key):
            y = year_of(r["Date"])
            r["Year"] = y if y is not None else "Undated"
            w.writerow(r)

    print(f"Wrote {SVG_OUT.relative_to(ROOT)} and {CSV_OUT.relative_to(ROOT)} "
          f"({len(rows)} rows, {len(undated)} undated)")


if __name__ == "__main__":
    main()
