"""Generate assets/contribution.svg: GitHub-style contribution calendar over a
pixel-bohemian scene chosen by Bengaluru time of day + current weather.

Run locally (uses `gh auth token`) or in GitHub Actions (uses GITHUB_TOKEN).
Stdlib only.
"""
import json, os, random, subprocess, sys, urllib.request
from datetime import datetime, date
from pathlib import Path
from zoneinfo import ZoneInfo

USERNAME = "v1r4t"
OUT = Path(__file__).resolve().parent.parent / "assets" / "contribution.svg"
IST = ZoneInfo("Asia/Kolkata")
W, H = 1200, 440

SEGMENTS = {
    "dawn": ["#E9D8A6", "#EBC08F", "#D99A7C", "#C98A7D", "#B5838D", "#8A5A68"],
    "day": ["#9DBEB4", "#C9D6A8", "#E9D8A6", "#EBC08F", "#D99A7C", "#C96F4A"],
    "dusk": ["#5B4A68", "#8A5A68", "#B5838D", "#C96F4A", "#D9825F", "#8A4B3A"],
    "night": ["#141126", "#1D1B36", "#2B2440", "#3A2E4A", "#241C33", "#17110D"],
}
LEVELS = ["#6B5744", "#7D8471", "#2A9D8F", "#C96F4A", "#E0B36A"]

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

def fetch_weather():
    try:
        req = urllib.request.Request(
            "https://wttr.in/Bengaluru?format=j1",
            headers={"User-Agent": "curl/8"})
        cur = json.loads(urllib.request.urlopen(req, timeout=15).read())["current_condition"][0]
        desc = cur["weatherDesc"][0]["value"].strip()
        return desc, cur.get("temp_C", "?")
    except Exception:
        return "Clear", "?"

def weather_kind(desc):
    d = desc.lower()
    if any(k in d for k in ("rain", "drizzle", "thunder", "shower")): return "rain"
    if any(k in d for k in ("cloud", "overcast", "mist", "fog")): return "cloudy"
    return "clear"

def segment_for(hour):
    if 5 <= hour < 8: return "dawn"
    if 8 <= hour < 17: return "day"
    if 17 <= hour < 20: return "dusk"
    return "night"

def rect(x, y, w, h, fill, rx=0, op=None):
    o = f' opacity="{op}"' if op else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{o}/>'

def pixel_disc(parts, cx, cy, r, fill, skip=None):
    u = 10
    for gy in range(cy - r, cy + r + 1, u):
        for gx in range(cx - r, cx + r + 1, u):
            if (gx - cx) ** 2 + (gy - cy) ** 2 <= r * r and (skip is None or (gx - skip[0]) ** 2 + (gy - skip[1]) ** 2 > (r * 0.82) ** 2):
                parts.append(rect(gx, gy, u, u, fill))

def cloud(parts, cx, cy, fill="#FFF3D6", op="0.92"):
    for dx, dy, w, h in [(-52, 6, 104, 20), (-34, -8, 68, 22), (6, -4, 52, 16)]:
        parts.append(rect(cx + dx, cy + dy, w, h, fill, rx=10, op=op))

def build():
    total, weeks = fetch_calendar()
    now = datetime.now(IST)
    seg = segment_for(now.hour)
    desc, temp = fetch_weather()
    kind = weather_kind(desc)
    sky = SEGMENTS[seg]
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
    # sky bands
    for i, c in enumerate(sky):
        p.append(rect(0, i * 44, W, 44, c))
    rng = random.Random(42)
    # stars (dawn/night)
    if seg in ("dawn", "night"):
        for _ in range(46):
            x, y = rng.randrange(20, 1180), rng.randrange(8, 78)
            p.append(rect(x, y, 4, 4, "#FFF3D6", op="0.85"))
    # sun / moon (sitting on the panel's top edge so the scene stays visible)
    if seg == "night":
        pixel_disc(p, 1030, 48, 30, "#FFF3D6", skip=(1046, 42))
    else:
        sun_y = {"dawn": 64, "day": 44, "dusk": 62}[seg]
        pixel_disc(p, 1030, sun_y, 36, "#FFF3D6")
        pixel_disc(p, 1030, sun_y, 24, "#E0B36A")
        if seg != "day":
            pixel_disc(p, 1030, sun_y, 13, "#C96F4A")
    # clouds (+ weather)
    cloud(p, 230, 36)
    cloud(p, 560, 62, op="0.8")
    if kind == "cloudy":
        p.append(rect(0, 0, W, 264, "#6B7280", op="0.30"))
        cloud(p, 390, 36, "#D8DDE3"); cloud(p, 760, 70, "#D8DDE3"); cloud(p, 120, 84, "#D8DDE3", "0.85")
    # rain is drawn after the panel (below) so it falls over the whole scene
    # hills + ground
    hill_fill = "#1D1712" if seg == "night" else "#4A3A2E"
    pts = "0,440 0,330 " + " ".join(
        f"{x},{326 - int(abs((x % 400) - 200) / 200 * 26)}" for x in range(100, 1201, 100)) + " 1200,440"
    p.append(f'<polygon points="{pts}" fill="{hill_fill}"/>')
    p.append(rect(0, 396, W, 44, "#120E0A"))
    # panel
    p.append(rect(48, 92, 1104, 292, "#120E0A", rx=18, op="0.86"))
    p.append(f'<rect x="48" y="92" width="1104" height="292" rx="18" fill="none" stroke="#E9D8A6" stroke-opacity="0.35"/>')
    if kind == "rain":
        for i in range(90):
            x = (i * 97) % 1150 + 25; y = (i * 53) % 390 + 6
            p.append(f'<line x1="{x}" y1="{y}" x2="{x-6}" y2="{y+18}" stroke="#CFE8E2" stroke-width="3" opacity="0.40"/>')
    p.append(f'<text x="84" y="134" font-family="monospace" font-size="27" fill="#FFF3D6">{total} contributions in the last year</text>')
    sub = f"Bengaluru · {seg} · {desc} · {temp}°C · {now.strftime('%a %d %b · %H:%M IST')}"
    p.append(f'<text x="84" y="162" font-family="monospace" font-size="17" fill="#CBB98F">{sub}</text>')
    # grid
    cell, gap, gx0, gy0 = 14, 4, 100, 200
    pitch = cell + gap
    prev_month = None
    for wi, wk in enumerate(weeks):
        for day in wk["contributionDays"]:
            d0 = date.fromisoformat(day["date"])
            if d0.month != prev_month:
                prev_month = d0.month
                p.append(f'<text x="{gx0 + wi * pitch}" y="190" font-family="monospace" font-size="15" fill="#CBB98F">{d0.strftime("%b")}</text>')
                break
        for di, day in enumerate(wk["contributionDays"]):
            c = LEVELS[level(day["contributionCount"])]
            p.append(rect(gx0 + wi * pitch, gy0 + di * pitch, cell, cell, c, rx=3))
    for label, row in (("Mon", 1), ("Wed", 3), ("Fri", 5)):
        p.append(f'<text x="52" y="{gy0 + row * pitch + 12}" font-family="monospace" font-size="14" fill="#CBB98F">{label}</text>')
    # legend
    lx = 930
    p.append(f'<text x="{lx - 52}" y="364" font-family="monospace" font-size="15" fill="#CBB98F">Less</text>')
    for i, c in enumerate(LEVELS):
        p.append(rect(lx + i * (cell + gap), 352, cell, cell, c, rx=3))
    p.append(f'<text x="{lx + 5 * (cell + gap) + 6}" y="364" font-family="monospace" font-size="15" fill="#CBB98F">More</text>')
    p.append("</svg>")
    OUT.write_text("".join(p), encoding="utf-8")
    print(f"segment={seg} weather={desc!r} ({kind}) temp={temp}C total={total} weeks={len(weeks)} -> {OUT}")

if __name__ == "__main__":
    build()
