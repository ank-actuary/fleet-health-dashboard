"""Build a single-file HTML fleet dashboard (inline SVG, no JS, no dependencies)."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def colour(v): return "#d1495b" if v >= 90 else "#edae49" if v >= 75 else "#2e8b8b"

def bars(rows, key):
    h = 26; out = [f'<svg width="520" height="{h*len(rows)+10}" font-family="sans-serif" font-size="12">']
    for i, r in enumerate(rows):
        y = i * h + 4
        out.append(f'<text x="0" y="{y+14}">{r["host"]}</text><rect x="110" y="{y}" width="{r[key]*3.5:.0f}" height="18" rx="3" fill="{colour(r[key])}"/>'
                   f'<text x="{115+r[key]*3.5:.0f}" y="{y+14}">{r[key]}%</text>')
    return "".join(out) + "</svg>"

def build(rows):
    hot = [r for r in rows if max(r["cpu"], r["mem"], r["disk"]) >= 90]
    sections = "".join(f"<h2>{k.upper()}</h2>{bars(rows, k)}" for k in ("cpu", "mem", "disk"))
    alert = "".join(f"<li><b>{r['host']}</b> ({r['os']}) needs attention</li>" for r in hot) or "<li>All clear</li>"
    return (f"<!doctype html><meta charset=utf-8><title>Fleet health</title>"
            f"<body style='font-family:sans-serif;max-width:700px;margin:2rem auto'><h1>Fleet health (sample data)</h1>"
            f"<h2>Attention</h2><ul>{alert}</ul>{sections}</body>")

if __name__ == "__main__":
    rows = json.loads((ROOT / "data" / "fleet.sample.json").read_text())
    (ROOT / "docs" / "dashboard.html").write_text(build(rows), encoding="utf-8"); print("wrote docs/dashboard.html")
