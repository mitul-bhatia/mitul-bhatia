N='#0B1F4B';ND='#061230';E='#0F7B5F';EL='#2FB48F';G='#C9A227';GL='#E8C95A';P='#F6F3EC'
SER="Georgia, 'Times New Roman', serif";SAN="'Segoe UI', Helvetica, Arial, sans-serif";MONO="'SFMono-Regular', Consolas, 'Courier New', monospace"
DEFS=f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{ND}"/><stop offset="0.6" stop-color="{N}"/><stop offset="1" stop-color="#0A2A4A"/></linearGradient>
<radialGradient id="ge" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{E}" stop-opacity="0.55"/><stop offset="1" stop-color="{E}" stop-opacity="0"/></radialGradient>
<radialGradient id="gg" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{G}" stop-opacity="0.35"/><stop offset="1" stop-color="{G}" stop-opacity="0"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{G}" stop-opacity="0"/><stop offset="0.2" stop-color="{GL}"/><stop offset="0.8" stop-color="{G}"/><stop offset="1" stop-color="{G}" stop-opacity="0"/></linearGradient>
<linearGradient id="gtext" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GL}"/><stop offset="1" stop-color="{G}"/></linearGradient>
<linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{EL}" stop-opacity="0.9"/><stop offset="0.5" stop-color="{P}" stop-opacity="0.15"/><stop offset="1" stop-color="{G}" stop-opacity="0.9"/></linearGradient>
<linearGradient id="sheen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{P}" stop-opacity="0.10"/><stop offset="0.5" stop-color="{P}" stop-opacity="0.02"/><stop offset="1" stop-color="{P}" stop-opacity="0"/></linearGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{P}" stroke-opacity="0.045" stroke-width="1"/></pattern>
</defs>'''

import json, time, urllib.request, datetime, sys, os
URL = "https://aegis-wpeu.onrender.com/health"
W, H = 1280, 380

def probe():
    """Hit the deployed Aegis backend and report what it says."""
    t0 = time.time()
    try:
        with urllib.request.urlopen(URL, timeout=45) as r:
            data = json.load(r)
        ms = int((time.time() - t0) * 1000)
        return data, ms, None
    except Exception as e:
        return None, int((time.time() - t0) * 1000), type(e).__name__

def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def build(data, ms, err):
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    if data:
        ok = data.get("status") == "ok"
        rows = [
            ("$ curl aegis-wpeu.onrender.com/health", P),
            ("status    " + str(data.get("status")), EL if ok else "#E2735B"),
            ("service   " + str(data.get("app")) + "  v" + str(data.get("version")), EL),
            ("database  " + str(data.get("database")) + "  (" + str(data.get("db_backend")) + ")", EL),
            ("latency   " + str(ms) + " ms", EL),
            ("checked   " + now, GL),
        ]
    else:
        rows = [
            ("$ curl aegis-wpeu.onrender.com/health", P),
            ("status    unreachable (" + str(err) + ")", "#E2735B"),
            ("waited    " + str(ms) + " ms", EL),
            ("checked   " + now, GL),
        ]
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Mitul Bhatia, AI and backend engineer. Live health check of the deployed AEGIS backend.">{DEFS}'
    s += f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#grid)"/>'
    s += f'<ellipse cx="120" cy="40" rx="320" ry="170" fill="url(#gg)"/><ellipse cx="1000" cy="200" rx="400" ry="230" fill="url(#ge)"/>'
    tx, ty, tw, th = 640, 50, 580, 280
    s += f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="14" fill="{ND}" fill-opacity="0.92" stroke="url(#edge)" stroke-width="1.5"/><rect x="{tx}" y="{ty}" width="{tw}" height="38" rx="14" fill="{P}" fill-opacity="0.05"/>'
    for k, c in enumerate((G, EL, P)):
        s += f'<circle cx="{tx+24+k*20}" cy="{ty+19}" r="5.5" fill="{c}" fill-opacity="0.85"/>'
    s += f'<text x="{tx+tw/2}" y="{ty+24}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{P}" fill-opacity="0.5">aegis  ~  live</text>'
    s += f'<circle cx="{tx+tw-28}" cy="{ty+19}" r="4.5" fill="{EL if data else "#E2735B"}"><animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/></circle>'
    for i, (t, c) in enumerate(rows):
        y = ty + 78 + i * 36
        b = 0.4 + i * 0.7
        s += f'<text x="{tx+28}" y="{y}" font-family="{MONO}" font-size="16" fill="{c}" xml:space="preserve" opacity="0"><animate attributeName="opacity" values="0;0.5;1" dur="0.35s" begin="{b}s" fill="freeze"/>{esc(t)}</text>'
    cy = ty + 62 + len(rows) * 36
    s += f'<rect x="{tx+28}" y="{cy}" width="10" height="20" fill="{GL}"><animate attributeName="opacity" values="0;0;1;0;1" keyTimes="0;0.5;0.51;0.75;1" dur="1.2s" repeatCount="indefinite" begin="{0.4+len(rows)*0.7}s"/></rect>'
    s += f'<rect x="64" y="86" width="44" height="3" fill="{G}"/><text x="124" y="93" font-family="{MONO}" font-size="15" letter-spacing="4" fill="{GL}">AI  /  BACKEND  /  SYSTEMS</text>'
    s += f'<text x="60" y="198" font-family="{SER}" font-size="110" fill="{P}" letter-spacing="-2">Mitul</text>'
    s += f'<text x="60" y="296" font-family="{SER}" font-size="110" font-style="italic" fill="url(#gtext)" letter-spacing="-2">Bhatia</text>'
    s += f'<text x="66" y="338" font-family="{SAN}" font-size="19" fill="{P}" fill-opacity="0.78" letter-spacing="1">Agent pipelines, retrieval and real-time backends, measured.</text>'
    s += f'<rect x="0" y="{H-3}" width="{W}" height="3" fill="url(#gold)"/></svg>'
    return s

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "banner.svg")
    data, ms, err = probe()
    open(out, "w").write(build(data, ms, err))
    print("ok" if data else "unreachable", ms, "ms")
