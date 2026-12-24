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
            "bg": "#080A0D",
            "panel": "#0F1217",
            "panel2": "#141820",
            "grid": "#1B2029",
            "border": "#262C37",
            "text": "#F0F3F8",
            "muted": "#7D8590",
            "accent": "#C8FF00",
            "accent2": "#FF4D2D",
            "accent3": "#00E5FF",
            "scan": "#C8FF00",
        },
        "light": {
            "bg": "#F4EFE6",
            "panel": "#FAF7F2",
            "panel2": "#EFE9DD",
            "grid": "#E1D9C8",
            "border": "#191919",
            "text": "#121212",
            "muted": "#5C5852",
            "accent": "#FF3B1F",
            "accent2": "#0047FF",
            "accent3": "#00875A",
            "scan": "#FF3B1F",
        },
    }

def build_hero(t, user_data, repo_count, total_stars):
    now = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    followers = user_data.get("followers", 0) if isinstance(user_data, dict) else 0
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 250" width="960" height="250">
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .title {{ font-family: ui-sans-serif, system-ui, -apple-system, sans-serif; font-weight: 900; letter-spacing: -2px; }}
    @keyframes scan {{ 0% {{ transform: translateX(-220px); }} 100% {{ transform: translateX(1180px); }} }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.2; }} }}
    @keyframes waveA {{ 0% {{ transform: translateX(0px); }} 100% {{ transform: translateX(-120px); }} }}
    @keyframes waveB {{ 0% {{ transform: translateX(0px); }} 100% {{ transform: translateX(-80px); }} }}
    @keyframes ticker1 {{ 0%, 30% {{ opacity: 1; transform: translateY(0px); }} 33%, 97% {{ opacity: 0; transform: translateY(-6px); }} 100% {{ opacity: 1; }} }}
    @keyframes ticker2 {{ 0%, 33% {{ opacity: 0; transform: translateY(6px); }} 36%, 63% {{ opacity: 1; transform: translateY(0px); }} 66%, 100% {{ opacity: 0; transform: translateY(-6px); }} }}
    @keyframes ticker3 {{ 0%, 66% {{ opacity: 0; transform: translateY(6px); }} 69%, 96% {{ opacity: 1; transform: translateY(0px); }} 100% {{ opacity: 0; transform: translateY(-6px); }} }}
    .beam {{ animation: scan 5.2s linear infinite; }}
    .led {{ animation: pulse 1.4s ease-in-out infinite; }}
    .wA {{ animation: waveA 2.8s linear infinite; }}
    .wB {{ animation: waveB 2.0s linear infinite; }}
    .t1 {{ animation: ticker1 9s ease-in-out infinite; }}
    .t2 {{ animation: ticker2 9s ease-in-out infinite; }}
    .t3 {{ animation: ticker3 9s ease-in-out infinite; }}
  </style>
  <defs>
    <pattern id="hg" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{t['grid']}" stroke-width="1"/>
    </pattern>
    <linearGradient id="beamG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['scan']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['scan']}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{t['scan']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="hbox"><rect x="0" y="0" width="960" height="250" rx="12"/></clipPath>
    <clipPath id="wbox"><rect x="520" y="64" width="408" height="104" rx="8"/></clipPath>
  </defs>
  <g clip-path="url(#hbox)">
    <rect width="960" height="250" fill="{t['bg']}"/>
    <rect width="960" height="250" fill="url(#hg)"/>
    <rect class="beam" x="0" y="0" width="200" height="250" fill="url(#beamG)"/>
    <line x1="0" y1="42" x2="960" y2="42" stroke="{t['border']}" stroke-width="1"/>
    <circle class="led" cx="28" cy="21" r="5" fill="{t['accent']}"/>
    <text x="44" y="25" font-size="11" fill="{t['text']}" class="mono">SYS.ONLINE // FRIO.OS v3.0</text>
    <text x="932" y="25" font-size="11" fill="{t['muted']}" text-anchor="end" class="mono">SYNC {now}</text>
    <text x="32" y="122" font-size="68" fill="{t['text']}" class="title">FRIO</text>
    <text x="206" y="122" font-size="68" fill="{t['accent']}" class="title">//</text>
    <text x="268" y="122" font-size="68" fill="{t['text']}" class="title">OS</text>
    <g>
      <text x="34" y="156" font-size="12" fill="{t['accent']}" class="mono t1">"Do not command RUBIX. Talk to RUBIX."</text>
      <text x="34" y="156" font-size="12" fill="{t['accent3']}" class="mono t2">"Good hardware starts with good math."</text>
      <text x="34" y="156" font-size="12" fill="{t['accent2']}" class="mono t3">"I no sabi wetin be..." // PIDILANG</text>
    </g>
    <rect x="520" y="64" width="408" height="104" rx="8" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1"/>
    <line x1="520" y1="116" x2="928" y2="116" stroke="{t['border']}" stroke-width="1" stroke-dasharray="4 4"/>
    <g clip-path="url(#wbox)">
      <g class="wA">
        <path d="M 480 116 Q 510 66, 540 116 T 600 116 T 660 116 T 720 116 T 780 116 T 840 116 T 900 116 T 960 116 T 1020 116 T 1080 116" fill="none" stroke="{t['accent']}" stroke-width="2.2"/>
      </g>
      <g class="wB">
        <path d="M 480 116 Q 500 152, 520 116 T 560 116 T 600 116 T 640 116 T 680 116 T 720 116 T 760 116 T 800 116 T 840 116 T 880 116 T 920 116 T 960 116 T 1000 116" fill="none" stroke="{t['accent3']}" stroke-width="1.5" stroke-opacity="0.85"/>
      </g>
    </g>
    <line x1="32" y1="196" x2="928" y2="196" stroke="{t['border']}" stroke-width="1"/>
    <text x="34" y="224" font-size="12" fill="{t['text']}" class="mono">REPOS <tspan fill="{t['accent']}">{repo_count:02d}</tspan></text>
    <text x="176" y="224" font-size="12" fill="{t['text']}" class="mono">STARS <tspan fill="{t['accent']}">{total_stars:02d}</tspan></text>
    <text x="316" y="224" font-size="12" fill="{t['text']}" class="mono">FOLLOWERS <tspan fill="{t['accent']}">{followers:02d}</tspan></text>
    <text x="520" y="224" font-size="11" fill="{t['muted']}" class="mono">CREATIVE CODING · AGENTS · COMPILERS · FLUID MATH</text>
    <text x="928" y="224" font-size="11" fill="{t['accent']}" text-anchor="end" class="mono">@{USERNAME.upper()}</text>
  </g>
  <rect x="0.5" y="0.5" width="959" height="249" rx="12" fill="none" stroke="{t['border']}" stroke-width="1"/>
</svg>'''

def build_topology(t):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 220" width="960" height="220">
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .sans {{ font-family: ui-sans-serif, system-ui, -apple-system, sans-serif; font-weight: 800; }}
    @keyframes flow {{ 0% {{ stroke-dashoffset: 24; }} 100% {{ stroke-dashoffset: 0; }} }}
    @keyframes ping {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    .wire {{ stroke-dasharray: 6 6; animation: flow 1.1s linear infinite; }}
    .node {{ animation: ping 2.4s ease-in-out infinite; }}
  </style>
  <rect x="0.5" y="0.5" width="959" height="219" rx="12" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="24" y="26" font-size="11" fill="{t['text']}" class="mono">LIVE SYSTEM TOPOLOGY // 5 ACTIVE NODES</text>
  <text x="936" y="26" font-size="10" fill="{t['accent']}" text-anchor="end" class="mono">PACKET FLOW: NOMINAL</text>
  <line x1="0" y1="40" x2="960" y2="40" stroke="{t['border']}" stroke-width="1"/>

  <path class="wire" d="M 226 128 L 380 128" fill="none" stroke="{t['accent']}" stroke-width="2"/>
  <path class="wire" d="M 226 178 L 380 128" fill="none" stroke="{t['accent3']}" stroke-width="1.8"/>
  <path class="wire" d="M 580 128 L 734 86" fill="none" stroke="{t['accent']}" stroke-width="2"/>
  <path class="wire" d="M 580 128 L 734 134" fill="none" stroke="{t['accent2']}" stroke-width="1.8"/>
  <path class="wire" d="M 580 128 L 734 182" fill="none" stroke="{t['accent3']}" stroke-width="1.8"/>

  <text x="24" y="64" font-size="10" fill="{t['muted']}" class="mono">LAYER 01 // LOGIC &amp; MATH</text>
  <rect x="24" y="76" width="202" height="44" rx="8" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <circle class="node" cx="42" cy="98" r="4" fill="{t['accent']}"/>
  <text x="56" y="95" font-size="13" fill="{t['text']}" class="sans">Pidilang</text>
  <text x="56" y="111" font-size="10" fill="{t['muted']}" class="mono">Pidgin Interpreter</text>

  <rect x="24" y="138" width="202" height="44" rx="8" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <circle class="node" cx="42" cy="160" r="4" fill="{t['accent3']}"/>
  <text x="56" y="157" font-size="13" fill="{t['text']}" class="sans">Blower Design</text>
  <text x="56" y="173" font-size="10" fill="{t['muted']}" class="mono">C++ Turbomachinery</text>

  <rect x="380" y="88" width="200" height="80" rx="10" fill="{t['bg']}" stroke="{t['accent']}" stroke-width="1.5"/>
  <text x="480" y="118" font-size="11" fill="{t['accent']}" text-anchor="middle" class="mono">CENTRAL BUS</text>
  <text x="480" y="140" font-size="18" fill="{t['text']}" text-anchor="middle" class="sans">FRIO // OS</text>
  <text x="480" y="158" font-size="10" fill="{t['muted']}" text-anchor="middle" class="mono">INTENT · STATE · MATH</text>

  <text x="734" y="64" font-size="10" fill="{t['muted']}" class="mono">LAYER 02 // PRESENCE</text>
  <rect x="734" y="70" width="202" height="36" rx="7" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <circle class="node" cx="752" cy="88" r="4" fill="{t['accent']}"/>
  <text x="766" y="92" font-size="12" fill="{t['text']}" class="sans">RubixV2</text>
  <text x="922" y="92" font-size="10" fill="{t['muted']}" text-anchor="end" class="mono">TS</text>

  <rect x="734" y="116" width="202" height="36" rx="7" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <circle class="node" cx="752" cy="134" r="4" fill="{t['accent2']}"/>
  <text x="766" y="138" font-size="12" fill="{t['text']}" class="sans">Thandi</text>
  <text x="922" y="138" font-size="10" fill="{t['muted']}" text-anchor="end" class="mono">LLM</text>

  <rect x="734" y="162" width="202" height="36" rx="7" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <circle class="node" cx="752" cy="180" r="4" fill="{t['accent3']}"/>
  <text x="766" y="184" font-size="12" fill="{t['text']}" class="sans">LUFFY-MD</text>
  <text x="922" y="184" font-size="10" fill="{t['muted']}" text-anchor="end" class="mono">JS</text>
</svg>'''

def build_stack(t):
    groups = [
        ("CORE LANGUAGES", [
            ("TS", "TypeScript", t["accent"]),
            ("PY", "Python", t["accent3"]),
            ("C++", "C / C++", t["accent2"]),
            ("JS", "JavaScript", t["accent"]),
            ("GO", "Go", t["accent3"]),
            ("HS", "Haskell", t["accent2"]),
        ]),
        ("PRESENCE & API", [
            ("ND", "Node.js", t["accent"]),
            ("EX", "Express", t["accent3"]),
            ("FA", "FastAPI", t["accent2"]),
            ("DJ", "Django", t["accent"]),
            ("RC", "React", t["accent3"]),
            ("WS", "Baileys", t["accent2"]),
        ]),
        ("DATA & BENCH", [
            ("MG", "MongoDB", t["accent"]),
            ("PG", "Postgres", t["accent3"]),
            ("RD", "Redis", t["accent2"]),
            ("DK", "Docker", t["accent"]),
            ("LX", "Linux", t["accent3"]),
            ("AR", "Arduino", t["accent2"]),
        ]),
    ]
    nodes = []
    for g_idx, (label, items) in enumerate(groups):
        gx = 24 + g_idx * 308
        nodes.append(f'<text x="{gx}" y="58" font-size="10" fill="{t["muted"]}" class="mono">{label}</text>')
        for i, (code, name, color) in enumerate(items):
            col = i % 2
            row = i // 2
            x = gx + col * 148
            y = 70 + row * 46
            delay = round((g_idx * 6 + i) * 0.14, 2)
            nodes.append(
                f'<rect x="{x}" y="{y}" width="138" height="36" rx="7" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1"/>'
                f'<rect x="{x+6}" y="{y+6}" width="28" height="24" rx="5" fill="{color}" fill-opacity="0.14" stroke="{color}" stroke-width="1">'
                f'<animate attributeName="opacity" values="0.65;1;0.65" dur="2.6s" begin="{delay}s" repeatCount="indefinite"/>'
                f'</rect>'
                f'<text x="{x+20}" y="{y+22}" font-size="10" fill="{color}" text-anchor="middle" class="mono">{code}</text>'
                f'<text x="{x+44}" y="{y+22}" font-size="11" fill="{t["text"]}" class="mono">{name}</text>'
            )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 226" width="960" height="226">
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
  </style>
  <rect x="0.5" y="0.5" width="959" height="225" rx="12" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="24" y="26" font-size="11" fill="{t['text']}" class="mono">RUNTIME STACK DOCK // CUSTOM VECTOR NODES</text>
  <text x="936" y="26" font-size="10" fill="{t['accent']}" text-anchor="end" class="mono">18 ACTIVE MODULES</text>
  <line x1="0" y1="38" x2="960" y2="38" stroke="{t['border']}" stroke-width="1"/>
  {"".join(nodes)}
</svg>'''

def build_card(t, code, title, desc, lang, stars, forks, width=300, accent_key="accent"):
    ac = t[accent_key]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 148" width="{width}" height="148">
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .sans {{ font-family: ui-sans-serif, system-ui, -apple-system, sans-serif; font-weight: 800; }}
    @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
    .dot {{ animation: blink 2.0s ease-in-out infinite; }}
  </style>
  <rect x="0.5" y="0.5" width="{width-1}" height="147" rx="10" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1"/>
  <rect x="14" y="14" width="7" height="7" rx="1.5" fill="{ac}" class="dot"/>
  <text x="28" y="21" font-size="10" fill="{t['muted']}" class="mono">{code}</text>
  <text x="{width-14}" y="21" font-size="10" fill="{ac}" text-anchor="end" class="mono">{lang}</text>
  <line x1="14" y1="32" x2="{width-14}" y2="32" stroke="{t['border']}" stroke-width="1"/>
  <text x="14" y="62" font-size="17" fill="{t['text']}" class="sans">{title}</text>
  <text x="14" y="86" font-size="11" fill="{t['muted']}" class="mono">{desc}</text>
  <line x1="14" y1="112" x2="{width-14}" y2="112" stroke="{t['border']}" stroke-width="1"/>
  <text x="14" y="132" font-size="11" fill="{t['text']}" class="mono">★ {stars}</text>
  <text x="86" y="132" font-size="11" fill="{t['text']}" class="mono">⑂ {forks}</text>
  <text x="{width-14}" y="132" font-size="10" fill="{t['muted']}" text-anchor="end" class="mono">OPEN ↗</text>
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
        delay = round(i * 0.05, 2)
        bars.append(
            f'<rect x="{x:.1f}" y="{y}" width="20" height="{h}" rx="3" fill="{fill}">'
            f'<animate attributeName="opacity" values="0.3;1;0.3" dur="3.2s" begin="{delay}s" repeatCount="indefinite"/>'
            f'</rect>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 132" width="960" height="132">
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
  </style>
  <rect x="0.5" y="0.5" width="959" height="131" rx="10" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1"/>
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
        ("card-rubix", "MOD-01", "RubixV2", "Intent-driven WhatsApp agent", "RubixV2", "TYPESCRIPT", 300, "accent"),
        ("card-thandi", "MOD-02", "Thandi", "Stateful persona & memory runtime", "Balaraba-Thandiswa-Dan-Garki", "LLM RUNTIME", 300, "accent2"),
        ("card-pidi", "MOD-03", "Pidilang", "Nigerian Pidgin language engine", "Pidilang", "PYTHON", 300, "accent3"),
        ("card-blower", "MOD-04", "Centrifugal-blower-design", "3-pass turbomachinery math in C++", "Centrifugal-blower-design", "C++", 460, "accent3"),
        ("card-luffy", "MOD-05", "LUFFY-MD", "Multi-device bot & pirate ecosystem", "LUFFY-MD", "JAVASCRIPT", 460, "accent"),
    ]

    for mode, t in get_themes().items():
        with open(os.path.join(OUT_DIR, f"hero-{mode}.svg"), "w", encoding="utf-8") as f:
            f.write(build_hero(t, user_data, repo_count, total_stars))
        with open(os.path.join(OUT_DIR, f"topology-{mode}.svg"), "w", encoding="utf-8") as f:
            f.write(build_topology(t))
        with open(os.path.join(OUT_DIR, f"stack-{mode}.svg"), "w", encoding="utf-8") as f:
            f.write(build_stack(t))
        with open(os.path.join(OUT_DIR, f"commits-{mode}.svg"), "w", encoding="utf-8") as f:
            f.write(build_commits(t, events_data))
        for slug, code, title, desc, repo_name, fallback_lang, width, accent_key in cards:
            meta = repo_map.get(repo_name, {})
            lang = (meta.get("language") or fallback_lang).upper()
            stars = meta.get("stargazers_count", 0)
            forks = meta.get("forks_count", 0)
            with open(os.path.join(OUT_DIR, f"{slug}-{mode}.svg"), "w", encoding="utf-8") as f:
                f.write(build_card(t, code, title, desc, lang, stars, forks, width=width, accent_key=accent_key))

if __name__ == "__main__":
    main()
