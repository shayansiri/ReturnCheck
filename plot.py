import csv
from math import isfinite
from pathlib import Path

root = Path(__file__).parent


def read_samples():
    with (root / "torque.csv").open() as source:
        for row in csv.DictReader(source):
            start, end = (abs(float(row[key])) for key in ("StartJ2", "EndJ2"))
            if not all(map(isfinite, (start, end))):
                raise ValueError("Invalid torque")
            yield int(row["Mission"]), start, end


def chart(samples):
    scale = lambda value: 144 + (value - 145) * 11
    rows = []
    for mission, start, end in samples:
        peak = max(start, end)
        blocked = peak / 180 - 1 > 1e-8
        color = "#c54d24" if blocked else "#087564"
        label = "Over" if blocked else "Clear"
        left, right = sorted([scale(start), scale(end)])
        rows.append(f"""
        <g transform="translate(0 {mission * 56 + 62})" fill="{color}">
          <text x="12" y="7" fill="#23374a">{mission:02}</text>
          <path d="M{left} 0 H{right}" stroke="currentColor" color="{color}" stroke-width="4"/>
          <circle cx="{scale(start)}" r="8" fill="white" stroke="{color}" stroke-width="4"/>
          <circle cx="{scale(end)}" r="10"/>
          <text x="912" y="7" text-anchor="end">{round(peak)}</text>
          <text x="955" y="7">{label}</text>
        </g>""")
    grid = "".join(f'<path d="M{scale(x)} 75 V655" stroke="#d7dee2"/><text x="{scale(x)}" y="51" text-anchor="middle">{x}</text>' for x in range(150, 201, 10))
    return f"""<!doctype html>
<meta charset="utf-8">
<title>ReturnCheck</title>
<style>
body{{margin:0 auto;width:1060px;padding:55px 70px;background:#fcfcfa;color:#172c40;font:22px Arial}}
header,footer{{display:flex;justify-content:space-between;align-items:center}}
header{{font:bold 20px monospace;letter-spacing:2px;color:#087564}}
h1{{font-size:57px;letter-spacing:-2px;margin:35px 0 10px}}
p{{margin:0 0 26px;color:#476070;font-size:25px}}
svg{{font:bold 22px Arial;fill:#46596a;border-top:2px solid #172c40}}
footer{{border-top:2px solid #172c40;padding-top:24px}}
i{{display:inline-block;width:13px;height:13px;border:3px solid;border-radius:100%;margin-right:10px}}
</style>
<header><span>RETURN CHECK</span><span>STANFORD ARM</span></header>
<h1>Eight returns over the torque limit</h1>
<p>Joint two at each end of the return path in newton meters</p>
<svg viewBox="0 0 1060 665" width="1060" role="img" aria-label="Only missions two and six clear the endpoint limit">
<rect x="{scale(180)}" y="75" width="294" height="580" fill="#fcf1ea"/>
{grid}
<text x="0" y="51">Mission</text>
<text x="912" y="51" text-anchor="end">Peak</text>
<text x="955" y="51">Check</text>
<path d="M{scale(180)} 75 V655" stroke="#172c40" stroke-width="3" stroke-dasharray="6 6"/>
{''.join(rows)}
</svg>
<footer><span><i></i>Start</span><span><i style="background:#172c40"></i>End</span><b>Limit 180 Nm</b><span>Rounded torque magnitudes</span></footer>"""


if __name__ == "__main__":
    (root / "results.html").write_text(chart(read_samples()), encoding="utf8")
