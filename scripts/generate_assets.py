import datetime
import json
import os
import urllib.request

USERNAME = "Friomademyday"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_DIR = "assets"
os.makedirs(OUT_DIR, exist_ok=True)

HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "frio-os-builder"}
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"

def fetch_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None

def get_themes():
    return {
        "dark": {
            "bg": "#0A0B0D",
            "panel": "#111318",
            "grid": "#1E222A",
            "border": "#2A303C",
            "text": "#ECEFF4",
            "muted": "#7D8590",
            "accent": "#C8FF00",
            "accent2": "#FF4D2D",
            "scan": "#C8FF00",
        },
        "light": {
            "bg": "#F4EFE6",
            "panel": "#FAF7F2",
            "grid": "#E2DACB",
            "border": "#1A1A1A",
            "text": "#141414",
            "muted": "#5C5852",
            "accent": "#FF3B1F",
            "accent2": "#0047FF",
            "scan": "#FF3B1F",
        },
    }

def build_hero(t, user_data, repo_count, total_stars):
    now = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    followers = user_data.get("followers", 0) if isinstance(user_data, dict) else 0
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 220" width="960" height="220">
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .title {{ font-family: ui-sans-serif, system-ui, -apple-system, sans-serif; font-weight: 800; letter-spacing: -1.5px; }}
    @keyframes scan {{ 0% {{ transform: translateX(-200px); }} 100% {{ transform: translateX(1160px); }} }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
    @keyframes wave {{ 0% {{ stroke-dashoffset: 0; }} 100% {{ stroke-dashoffset: -120; }} }}
    .beam {{ animation: scan 5.5s linear infinite; }}
    .led {{ animation: pulse 1.6s ease-in-out infinite; }}
    .trace {{ stroke-dasharray: 8 4; animation: wave 3s linear infinite; }}
  </style>
  <defs>
    <pattern id="g" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{t['grid']}" stroke-width="1"/>
    </pattern>
    <linearGradient id="beamGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['scan']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['scan']}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{t['scan']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="box">
      <rect x="0" y="0" width="960" height="220" rx="10"/>
    </clipPath>
  </defs>
  <g clip-path="url(#box)">
    <rect width="960" height="220" fill="{t['bg']}"/>
    <rect width="960" height="220" fill="url(#g)"/>
    <rect class="beam" x="0" y="0" width="180" height="220" fill="url(#beamGrad)"/>
    <line x1="0" y1="42" x2="960" y2="42" stroke="{t['border']}" stroke-width="1"/>
    <circle class="led" cx="28" cy="21" r="5" fill="{t['accent']}"/>
    <text x="44" y="25" font-size="11" fill="{t['text']}" class="mono">SYS.ONLINE // FRIO.OS v2.6</text>
    <text x="936" y="25" font-size="11" fill="{t['muted']}" text-anchor="end" class="mono">SYNC {now}</text>
    <text x="32" y="118" font-size="64" fill="{t['text']}" class="title">FRIO</text>
    <text x="195" y="118" font-size="64" fill="{t['accent']}" class="title">//</text>
    <text x="255" y="118" font-size="64" fill="{t['text']}" class="title">OS</text>
    <text x="34" y="148" font-size="13" fill="{t['muted']}" class="mono">CREATIVE CODING · SYSTEMS · HARDWARE · AUTOMATION</text>
    <path class="trace" d="M 520 112 Q 560 58, 600 112 T 680 112 T 760 112 T 840 112 T 920 112" fill="none" stroke="{t['accent']}" stroke-width="2.2"/>
    <line x1="32" y1="176" x2="928" y2="176" stroke="{t['border']}" stroke-width="1"/>
    <text x="34" y="200" font-size="12" fill="{t['text']}" class="mono">REPOS <tspan fill="{t['accent']}">{repo_count:02d}</tspan></text>
    <text x="180" y="200" font-size="12" fill="{t['text']}" class="mono">STARS <tspan fill="{t['accent']}">{total_stars:02d}</tspan></text>
    <text x="320" y="200" font-size="12" fill="{t['text']}" class="mono">FOLLOWERS <tspan fill="{t['accent']}">{followers:02d}</tspan></text>
    <text x="928" y="200" font-size="11" fill="{t['muted']}" text-anchor="end" class="mono">@{USERNAME.upper()}</text>
  </g>
  <rect x="0.5" y="0.5" width="959" height="219" rx="10" fill="none" stroke="{t['border']}" stroke-width="1"/>
</svg>'''

def build_scope(t):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 220" width="360" height="220">
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    @keyframes sweep {{ 0% {{ transform: translateX(0px); }} 100% {{ transform: translateX(-120px); }} }}
    @keyframes sweep2 {{ 0% {{ transform: translateX(0px); }} 100% {{ transform: translateX(-80px); }} }}
    .w1 {{ animation: sweep 2.8s linear infinite; }}
    .w2 {{ animation: sweep2 2.1s linear infinite; }}
  </style>
  <defs>
    <pattern id="sg" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{t['grid']}" stroke-width="1"/>
    </pattern>
    <clipPath id="sclip"><rect x="16" y="42" width="328" height="142" rx="6"/></clipPath>
  </defs>
  <rect width="360" height="220" rx="10" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="18" y="26" font-size="11" fill="{t['text']}" class="mono">CH1 / CH2 OSCILLOSCOPE</text>
  <text x="342" y="26" font-size="10" fill="{t['accent']}" text-anchor="end" class="mono">LIVE</text>
  <rect x="16" y="42" width="328" height="142" rx="6" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <rect x="16" y="42" width="328" height="142" rx="6" fill="url(#sg)"/>
  <line x1="16" y1="113" x2="344" y2="113" stroke="{t['border']}" stroke-width="1" stroke-dasharray="4 4"/>
  <g clip-path="url(#sclip)">
    <g class="w1">
      <path d="M 0 113 Q 30 58, 60 113 T 120 113 T 180 113 T 240 113 T 300 113 T 360 113 T 420 113 T 480 113" fill="none" stroke="{t['accent']}" stroke-width="2.2"/>
    </g>
    <g class="w2">
      <path d="M 0 113 Q 20 155, 40 113 T 80 113 T 120 113 T 160 113 T 200 113 T 240 113 T 280 113 T 320 113 T 360 113 T 400 113 T 440 113" fill="none" stroke="{t['accent2']}" stroke-width="1.6" stroke-opacity="0.85"/>
    </g>
  </g>
  <text x="18" y="203" font-size="10" fill="{t['muted']}" class="mono">FREQ 60Hz</text>
  <text x="180" y="203" font-size="10" fill="{t['muted']}" text-anchor="middle" class="mono">PHASE LOCK</text>
  <text x="342" y="203" font-size="10" fill="{t['muted']}" text-anchor="end" class="mono">TRIG AUTO</text>
</svg>'''

def build_card(t, code, title, desc, lang, stars, forks):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 148" width="300" height="148">
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .sans {{ font-family: ui-sans-serif, system-ui, -apple-system, sans-serif; font-weight: 700; }}
    @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
    .dot {{ animation: blink 2.2s ease-in-out infinite; }}
  </style>
  <rect x="0.5" y="0.5" width="299" height="147" rx="8" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1"/>
  <rect x="14" y="14" width="6" height="6" rx="1" fill="{t['accent']}" class="dot"/>
  <text x="28" y="21" font-size="10" fill="{t['muted']}" class="mono">{code}</text>
  <text x="286" y="21" font-size="10" fill="{t['accent']}" text-anchor="end" class="mono">{lang}</text>
  <line x1="14" y1="32" x2="286" y2="32" stroke="{t['border']}" stroke-width="1"/>
  <text x="14" y="60" font-size="16" fill="{t['text']}" class="sans">{title}</text>
  <text x="14" y="84" font-size="11" fill="{t['muted']}" class="mono">{desc}</text>
  <line x1="14" y1="112" x2="286" y2="112" stroke="{t['border']}" stroke-width="1"/>
  <text x="14" y="132" font-size="11" fill="{t['text']}" class="mono">★ {stars}</text>
  <text x="86" y="132" font-size="11" fill="{t['text']}" class="mono">⑂ {forks}</text>
  <text x="286" y="132" font-size="10" fill="{t['muted']}" text-anchor="end" class="mono">OPEN ↗</text>
</svg>'''

def build_commits(t, events):
    days = [(datetime.date.today() - datetime.timedelta(days=i)).isoformat() for i in range(29, -1, -1)]
    counts = {d: 0 for d in days}
    if isinstance(events, list):
        for ev in events:
            dt = ev.get("created_at", "")[:10]
            if dt in counts:
                counts[dt] += 1
    vals = [counts[d] for d in days]
    max_v = max(max(vals), 1)
    bars = []
    for i, v in enumerate(vals):
        h = max(int((v / max_v) * 68), 4)
        x = 24 + i * 30.5
        y = 104 - h
        fill = t["accent"] if v > 0 else t["grid"]
        delay = round(i * 0.04, 2)
        bars.append(
            f'<rect x="{x:.1f}" y="{y}" width="20" height="{h}" rx="3" fill="{fill}">'
            f'<animate attributeName="opacity" values="0.35;1;0.35" dur="3.4s" begin="{delay}s" repeatCount="indefinite"/>'
            f'</rect>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 132" width="960" height="132">
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
  </style>
  <rect x="0.5" y="0.5" width="959" height="131" rx="8" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="24" y="24" font-size="11" fill="{t['text']}" class="mono">30-DAY PUBLIC EVENT CADENCE</text>
  <text x="936" y="24" font-size="10" fill="{t['muted']}" text-anchor="end" class="mono">TOTAL {sum(vals)} EVENTS</text>
  {"".join(bars)}
  <line x1="24" y1="112" x2="936" y2="112" stroke="{t['border']}" stroke-width="1"/>
</svg>'''

def main():
    user_data = fetch_json(f"https://api.github.com/users/{USERNAME}") or {}
    repos_data = fetch_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100") or []
    events_data = fetch_json(f"https://api.github.com/users/{USERNAME}/events/public?per_page=100") or []
    repo_count = user_data.get("public_repos", len(repos_data) if isinstance(repos_data, list) else 0)
    total_stars = sum(r.get("stargazers_count", 0) for r in repos_data if isinstance(r, dict))

    repo_map = {}
    if isinstance(repos_data, list):
        for r in repos_data:
            if isinstance(r, dict) and r.get("name"):
                repo_map[r["name"]] = r

    cards = [
        ("card-blower", "MOD-01", "Centrifugal-blower-design", "Fluid geometry & CAD modeling", "Centrifugal-blower-design", "CAD/SIM"),
        ("card-tiktok", "MOD-02", "Be-on-every-TikTok-comment", "Automated comment pipeline", "Be-on-every-TikTok-comment", "BOT"),
        ("card-luffy", "MOD-03", "LUFFY-MD", "Multi-device bot runtime", "LUFFY-MD", "NODE"),
    ]

    for mode, t in get_themes().items():
        with open(os.path.join(OUT_DIR, f"hero-{mode}.svg"), "w", encoding="utf-8") as f:
            f.write(build_hero(t, user_data, repo_count, total_stars))
        with open(os.path.join(OUT_DIR, f"scope-{mode}.svg"), "w", encoding="utf-8") as f:
            f.write(build_scope(t))
        with open(os.path.join(OUT_DIR, f"commits-{mode}.svg"), "w", encoding="utf-8") as f:
            f.write(build_commits(t, events_data))
        for slug, code, title, desc, repo_name, fallback_lang in cards:
            meta = repo_map.get(repo_name, {})
            lang = (meta.get("language") or fallback_lang).upper()
            stars = meta.get("stargazers_count", 0)
            forks = meta.get("forks_count", 0)
            with open(os.path.join(OUT_DIR, f"{slug}-{mode}.svg"), "w", encoding="utf-8") as f:
                f.write(build_card(t, code, title, desc, lang, stars, forks))

if __name__ == "__main__":
    main()
