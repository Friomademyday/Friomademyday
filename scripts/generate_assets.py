import datetime
import json
import os
import urllib.request
import xml.sax.saxutils as sax

USERNAME = "Friomademyday"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_DIR = "assets"
os.makedirs(OUT_DIR, exist_ok=True)

HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "frio-readme-builder"}
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"

def esc(val):
    return sax.escape(str(val or ""))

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
            "paper": "#0C1411",
            "surface": "#13201B",
            "ink": "#EFECE4",
            "muted": "#96A89F",
            "rule": "#273D34",
            "primary": "#A3E635",
            "secondary": "#FF6B4A",
            "tertiary": "#EAB308",
        },
        "light": {
            "paper": "#F7F3EA",
            "surface": "#FFFDF9",
            "ink": "#132A22",
            "muted": "#5A6B63",
            "rule": "#D8D0C1",
            "primary": "#1F6F50",
            "secondary": "#D95D39",
            "tertiary": "#C89B3C",
        },
    }

def build_hero(t, user_data, repo_count, total_stars):
    followers = user_data.get("followers", 0) if isinstance(user_data, dict) else 0
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 240" width="960" height="240">
  <style>
    .serif {{ font-family: Georgia, "Times New Roman", serif; font-weight: 700; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    @keyframes spinSlow {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes drift {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-7px); }} }}
    @keyframes breathe {{ 0%, 100% {{ opacity: 0.45; }} 50% {{ opacity: 1; }} }}
    .orbit {{ transform-origin: 790px 120px; animation: spinSlow 24s linear infinite; }}
    .floaty {{ animation: drift 4.6s ease-in-out infinite; }}
    .dot {{ animation: breathe 3s ease-in-out infinite; }}
  </style>
  <rect width="960" height="240" rx="16" fill="{t['paper']}" stroke="{t['rule']}" stroke-width="1.5"/>
  <g class="orbit">
    <circle cx="790" cy="120" r="74" fill="none" stroke="{t['primary']}" stroke-width="1.5" stroke-dasharray="10 8"/>
    <circle cx="790" cy="46" r="7" fill="{t['secondary']}"/>
    <circle cx="864" cy="120" r="5" fill="{t['tertiary']}"/>
  </g>
  <circle cx="790" cy="120" r="46" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1.5"/>
  <text x="790" y="126" font-size="14" fill="{t['ink']}" text-anchor="middle" class="mono">FRIO</text>
  <g class="floaty">
    <circle class="dot" cx="48" cy="48" r="5" fill="{t['secondary']}"/>
    <text x="64" y="52" font-size="11" fill="{t['muted']}" class="mono">EDITION // {esc(stamp)}</text>
    <text x="46" y="128" font-size="78" fill="{t['ink']}" class="serif">Frio</text>
    <text x="48" y="162" font-size="14" fill="{t['primary']}" class="mono">Language engines, living personas &amp; fluid math.</text>
  </g>
  <line x1="48" y1="190" x2="660" y2="190" stroke="{t['rule']}" stroke-width="1"/>
  <text x="48" y="214" font-size="12" fill="{t['ink']}" class="mono">{repo_count} Repos</text>
  <text x="160" y="214" font-size="12" fill="{t['ink']}" class="mono">{total_stars} Stars</text>
  <text x="272" y="214" font-size="12" fill="{t['ink']}" class="mono">{followers} Followers</text>
  <text x="660" y="214" font-size="11" fill="{t['secondary']}" text-anchor="end" class="mono">@friomademyday</text>
</svg>'''

def build_topology(t):
    repos = [
        ("Repo 01", "RubixV2", "Intent agent", 48, 76, t["primary"]),
        ("Repo 02", "Thandi", "Memory persona", 48, 134, t["secondary"]),
        ("Repo 03", "Pidilang", "Pidgin syntax", 358, 76, t["tertiary"]),
        ("Repo 04", "Centrifugal-blower", "C++ impeller math", 358, 134, t["primary"]),
        ("Repo 05", "LUFFY-MD", "Multi-device bot", 668, 105, t["secondary"]),
    ]
    boxes = []
    for tag, name, sub, x, y, col in repos:
        boxes.append(
            f'<rect x="{x}" y="{y}" width="244" height="44" rx="10" fill="{t["surface"]}" stroke="{t["rule"]}" stroke-width="1.2"/>'
            f'<rect x="{x}" y="{y}" width="6" height="44" rx="3" fill="{col}"/>'
            f'<text x="{x+18}" y="{y+19}" font-size="10" fill="{t["muted"]}" class="mono">{esc(tag)}</text>'
            f'<text x="{x+76}" y="{y+19}" font-size="13" fill="{t["ink"]}" class="serif">{esc(name)}</text>'
            f'<text x="{x+18}" y="{y+35}" font-size="10" fill="{col}" class="mono">{esc(sub)}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 210" width="960" height="210">
  <style>
    .serif {{ font-family: Georgia, "Times New Roman", serif; font-weight: 700; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    @keyframes dashMove {{ to {{ stroke-dashoffset: -36; }} }}
    .link {{ stroke-dasharray: 6 6; animation: dashMove 2.2s linear infinite; }}
  </style>
  <rect width="960" height="210" rx="16" fill="{t['paper']}" stroke="{t['rule']}" stroke-width="1.5"/>
  <text x="48" y="38" font-size="12" fill="{t['muted']}" class="mono">REPO INDEX // FIVE CONNECTED BUILDS</text>
  <path class="link" d="M 292 98 L 358 98" fill="none" stroke="{t['primary']}" stroke-width="1.6"/>
  <path class="link" d="M 292 156 L 358 156" fill="none" stroke="{t['secondary']}" stroke-width="1.6"/>
  <path class="link" d="M 602 98 L 668 127" fill="none" stroke="{t['tertiary']}" stroke-width="1.6"/>
  <path class="link" d="M 602 156 L 668 127" fill="none" stroke="{t['primary']}" stroke-width="1.6"/>
  {"".join(boxes)}
</svg>'''

def build_card(t, repo_label, title, note, lang, stars, forks, accent):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 156" width="320" height="156">
  <style>
    .serif {{ font-family: Georgia, "Times New Roman", serif; font-weight: 700; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    @keyframes pulseSoft {{ 0%, 100% {{ opacity: 0.4; }} 50% {{ opacity: 1; }} }}
    .pip {{ animation: pulseSoft 2.8s ease-in-out infinite; }}
  </style>
  <rect width="320" height="156" rx="14" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1.5"/>
  <circle class="pip" cx="24" cy="26" r="5" fill="{accent}"/>
  <text x="38" y="30" font-size="10" fill="{t['muted']}" class="mono">{esc(repo_label)}</text>
  <text x="298" y="30" font-size="10" fill="{accent}" text-anchor="end" class="mono">{esc(lang)}</text>
  <text x="20" y="68" font-size="18" fill="{t['ink']}" class="serif">{esc(title)}</text>
  <text x="20" y="94" font-size="11" fill="{t['muted']}" class="mono">{esc(note)}</text>
  <line x1="20" y1="116" x2="300" y2="116" stroke="{t['rule']}" stroke-width="1"/>
  <text x="20" y="138" font-size="11" fill="{t['ink']}" class="mono">Stars {stars}</text>
  <text x="104" y="138" font-size="11" fill="{t['ink']}" class="mono">Forks {forks}</text>
  <text x="300" y="138" font-size="10" fill="{accent}" text-anchor="end" class="mono">Repo</text>
</svg>'''

def build_stack(t):
    items = [
        ("TS", "TypeScript", t["primary"]),
        ("PY", "Python", t["tertiary"]),
        ("C++", "C / C++", t["secondary"]),
        ("JS", "JavaScript", t["primary"]),
        ("GO", "Go", t["tertiary"]),
        ("HS", "Haskell", t["secondary"]),
        ("ND", "Node.js", t["primary"]),
        ("FA", "FastAPI", t["tertiary"]),
        ("MG", "MongoDB", t["secondary"]),
        ("PG", "Postgres", t["primary"]),
        ("DK", "Docker", t["tertiary"]),
        ("LX", "Linux", t["secondary"]),
    ]
    tiles = []
    for idx, (code, label, col) in enumerate(items):
        row = idx // 4
        col_i = idx % 4
        x = 24 + col_i * 230
        y = 54 + row * 56
        delay = round(idx * 0.18, 2)
        tiles.append(
            f'<rect x="{x}" y="{y}" width="214" height="42" rx="10" fill="{t["surface"]}" stroke="{t["rule"]}" stroke-width="1.2">'
            f'<animate attributeName="stroke-opacity" values="0.45;1;0.45" dur="3.6s" begin="{delay}s" repeatCount="indefinite"/>'
            f'</rect>'
            f'<circle cx="{x+24}" cy="{y+21}" r="13" fill="{col}" fill-opacity="0.18"/>'
            f'<text x="{x+24}" y="{y+25}" font-size="9" fill="{col}" text-anchor="middle" class="mono">{esc(code)}</text>'
            f'<text x="{x+48}" y="{y+25}" font-size="12" fill="{t["ink"]}" class="mono">{esc(label)}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 236" width="960" height="236">
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
  </style>
  <rect width="960" height="236" rx="16" fill="{t['paper']}" stroke="{t['rule']}" stroke-width="1.5"/>
  <text x="24" y="34" font-size="11" fill="{t['muted']}" class="mono">STACK // KINETIC VECTOR TILES</text>
  {"".join(tiles)}
</svg>'''

def build_commits(t, events):
    days = [(datetime.date.today() - datetime.timedelta(days=i)).isoformat() for i in range(29, -1, -1)]
    counts = {d: 0 for d in days}
    if isinstance(events, list):
        for ev in events:
            dt = str(ev.get("created_at", ""))[:10]
            if dt in counts:
                counts[dt] += 1
    vals = [counts[d] for d in days]
    top = max(max(vals), 1)
    bars = []
    for i, v in enumerate(vals):
        h = max(int((v / top) * 66), 5)
        x = 26 + i * 30.5
        y = 104 - h
        col = t["primary"] if v > 0 else t["rule"]
        delay = round(i * 0.06, 2)
        bars.append(
            f'<rect x="{x:.1f}" y="{y}" width="18" height="{h}" rx="4" fill="{col}">'
            f'<animate attributeName="opacity" values="0.35;1;0.35" dur="3.4s" begin="{delay}s" repeatCount="indefinite"/>'
            f'</rect>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 136" width="960" height="136">
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
  </style>
  <rect width="960" height="136" rx="14" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1.5"/>
  <text x="26" y="26" font-size="11" fill="{t['muted']}" class="mono">30-DAY PUBLIC CADENCE</text>
  <text x="934" y="26" font-size="11" fill="{t['primary']}" text-anchor="end" class="mono">{sum(vals)} Events</text>
  {"".join(bars)}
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
        ("card-rubix", "Repo 01", "RubixV2", "Intent WhatsApp agent", "RubixV2", "TypeScript", "primary"),
        ("card-thandi", "Repo 02", "Thandi", "Memory & mood runtime", "Balaraba-Thandiswa-Dan-Garki", "Neural Engine", "secondary"),
        ("card-pidi", "Repo 03", "Pidilang", "Pidgin programming language", "Pidilang", "Python", "tertiary"),
        ("card-blower", "Repo 04", "Centrifugal-blower-design", "Impeller & volute math", "Centrifugal-blower-design", "C++", "primary"),
        ("card-luffy", "Repo 05", "LUFFY-MD", "Multi-device bot runtime", "LUFFY-MD", "JavaScript", "secondary"),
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
        for slug, repo_label, title, note, repo_name, fallback_lang, col_key in cards:
            meta = repo_map.get(repo_name, {})
            lang = meta.get("language") or fallback_lang
            stars = meta.get("stargazers_count", 0)
            forks = meta.get("forks_count", 0)
            with open(os.path.join(OUT_DIR, f"{slug}-{mode}.svg"), "w", encoding="utf-8") as f:
                f.write(build_card(t, repo_label, title, note, lang, stars, forks, t[col_key]))

if __name__ == "__main__":
    main()
