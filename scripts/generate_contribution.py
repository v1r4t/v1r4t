"""Generate assets/contribution.svg: GitHub-style contribution calendar in a
Y2K style (holographic gradient, chrome title, glossy cells, frosted panel).

A small sticker chip shows the current Bengaluru time-of-day segment.
Run locally (uses `gh auth token`) or in GitHub
Actions (uses GITHUB_TOKEN). Stdlib only.
"""
import json, os, subprocess, urllib.request
from datetime import datetime, date
from pathlib import Path
from zoneinfo import ZoneInfo

USERNAME = "v1r4t"
OUT = Path(__file__).resolve().parent.parent / "assets" / "contribution.svg"
IST = ZoneInfo("Asia/Kolkata")
W, H = 1200, 440

def level(count):
    if count == 0: return 0
    if count <= 2: return 1
    if count <= 5: return 2
    if count <= 9: return 3
    return 4

def fetch_calendar():
    token = os.environ.get("GITHUB_TOKEN") or subprocess.check_output(
        ["gh", "auth", "token"], text=True).strip()
    q = {"query": (
        'query { user(login: "' + USERNAME + '") { contributionsCollection {'
        ' contributionCalendar { totalContributions weeks {'
        ' contributionDays { date contributionCount } } } } } }'
    )}
    req = urllib.request.Request(
        "https://api.github.com/graphql", data=json.dumps(q).encode(),
        headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"})
    data = json.loads(urllib.request.urlopen(req, timeout=30).read())
    cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return cal["totalContributions"], cal["weeks"]

def segment_for(hour):
    if 5 <= hour < 8: return "dawn"
    if 8 <= hour < 17: return "day"
    if 17 <= hour < 20: return "dusk"
    return "night"

def rect(x, y, w, h, fill, rx=0, op=None):
    o = f' opacity="{op}"' if op else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{o}/>'

def sparkle(cx, cy, r, fill):
    k = r * 0.18
    pts = (f"{cx},{cy-r} {cx+k},{cy-k} {cx+r},{cy} {cx+k},{cy+k} "
           f"{cx},{cy+r} {cx-k},{cy+k} {cx-r},{cy} {cx-k},{cy-k}")
    return f'<polygon points="{pts}" fill="{fill}"/>'

DEFS = """<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#FF9DE2"/><stop offset="0.32" stop-color="#7DF9FF"/>
<stop offset="0.62" stop-color="#D3FF6B"/><stop offset="1" stop-color="#B8A7FF"/></linearGradient>
<linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#FFFFFF"/><stop offset="0.35" stop-color="#9FB4E8"/>
<stop offset="0.52" stop-color="#FFD6F5"/><stop offset="0.72" stop-color="#6ECFFF"/>
<stop offset="1" stop-color="#E6E9FF"/></linearGradient>
<radialGradient id="blob" cx="0.35" cy="0.3" r="0.9">
<stop offset="0" stop-color="#FFFFFF" stop-opacity="0.95"/>
<stop offset="0.55" stop-color="#C7D2F5" stop-opacity="0.55"/>
<stop offset="1" stop-color="#C7D2F5" stop-opacity="0"/></radialGradient>
<linearGradient id="panel" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#FFFFFF" stop-opacity="0.92"/>
<stop offset="1" stop-color="#F3EFFF" stop-opacity="0.80"/></linearGradient>
<linearGradient id="lvl0" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#F4F1FF"/><stop offset="1" stop-color="#DCD4F2"/></linearGradient>
<linearGradient id="lvl1" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#FF9ED8"/></linearGradient>
<linearGradient id="lvl2" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#54D8FF"/></linearGradient>
<linearGradient id="lvl3" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#B57EDC"/></linearGradient>
<linearGradient id="lvl4" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#FFE3F7"/><stop offset="1" stop-color="#FF2FB3"/></linearGradient>
<clipPath id="panelClip"><rect x="48" y="58" width="1104" height="326" rx="24"/></clipPath>
</defs>"""

def build():
    total, weeks = fetch_calendar()
    now = datetime.now(IST)
    seg = segment_for(now.hour)
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', DEFS]
    # holographic background + chrome blobs + sparkles
    p.append(rect(0, 0, W, H, "url(#bg)"))
    for cx, cy, r in [(80, 410, 90), (1120, 50, 70), (190, 60, 42), (1085, 395, 56)]:
        p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#blob)"/>')
    for cx, cy, r, c in [(92, 48, 15, "#FFFFFF"), (330, 414, 11, "#FFFFFF"), (1110, 150, 13, "#FFF3D6"),
                         (64, 210, 10, "#FFFFFF"), (1160, 330, 12, "#FFFFFF"), (520, 26, 9, "#E0B36A")]:
        p.append(sparkle(cx, cy, r, c))
    # frosted panel + gloss
    p.append(rect(48, 58, 1104, 326, "url(#panel)", rx=24))
    p.append(f'<g clip-path="url(#panelClip)"><ellipse cx="380" cy="52" rx="420" ry="74" fill="#FFFFFF" opacity="0.38"/></g>')
    p.append(f'<rect x="48" y="58" width="1104" height="326" rx="24" fill="none" stroke="#FFFFFF" stroke-opacity="0.9" stroke-width="2"/>')
    # chrome title
    p.append(f'<text x="84" y="106" font-family="Arial Black, Verdana, sans-serif" font-weight="900" font-size="30" letter-spacing="1" fill="url(#chrome)" stroke="#6D5BD0" stroke-width="0.6">{total} contributions in the last year</text>')
    sub = f"Bengaluru · {now.strftime('%a %d %b · %H:%M IST')}"
    p.append(f'<text x="84" y="134" font-family="monospace" font-size="17" fill="#6D5BD0">{sub}</text>')
    # segment sticker chip (time of day only; no weather)
    p.append(rect(922, 76, 196, 38, "url(#chrome)", rx=19))
    p.append(f'<circle cx="946" cy="95" r="7" fill="#FF6BD5"/>')
    p.append(f'<text x="1066" y="101" text-anchor="middle" font-family="monospace" font-weight="bold" font-size="17" letter-spacing="2" fill="#4A3A8A">{seg.upper()}</text>')
    # grid
    cell, gap, gx0, gy0 = 14, 4, 100, 168
    pitch = cell + gap
    prev_month = None
    last_label_x = -999
    for wi, wk in enumerate(weeks):
        for day in wk["contributionDays"]:
            d0 = date.fromisoformat(day["date"])
            if d0.month != prev_month:
                prev_month = d0.month
                lx_ = gx0 + wi * pitch
                if lx_ - last_label_x >= 40:  # avoid Dec/Jan-style label collisions
                    last_label_x = lx_
                    p.append(f'<text x="{lx_}" y="158" font-family="monospace" font-size="15" fill="#6D5BD0">{d0.strftime("%b")}</text>')
                break
        for di, day in enumerate(wk["contributionDays"]):
            c = f"url(#lvl{level(day['contributionCount'])})"
            p.append(rect(gx0 + wi * pitch, gy0 + di * pitch, cell, cell, c, rx=4))
    for label, row in (("Mon", 1), ("Wed", 3), ("Fri", 5)):
        p.append(f'<text x="52" y="{gy0 + row * pitch + 12}" font-family="monospace" font-size="14" fill="#6D5BD0">{label}</text>')
    # legend
    lx = 930
    p.append(f'<text x="{lx - 52}" y="368" font-family="monospace" font-size="15" fill="#6D5BD0">Less</text>')
    for i in range(5):
        p.append(rect(lx + i * (cell + gap), 356, cell, cell, f"url(#lvl{i})", rx=4))
    p.append(f'<text x="{lx + 5 * (cell + gap) + 6}" y="368" font-family="monospace" font-size="15" fill="#6D5BD0">More</text>')
    p.append(sparkle(1130, 84, 13, "#FFFFFF"))
    p.append(sparkle(84, 356, 10, "#FF6BD5"))
    p.append("</svg>")
    OUT.write_text("".join(p), encoding="utf-8")
    print(f"segment={seg} total={total} weeks={len(weeks)} -> {OUT}")

if __name__ == "__main__":
    build()
