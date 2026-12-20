#!/usr/bin/env python3
"""Generate SVG cards for mteguhfh GitHub profile. No third-party services.
Data snapshot 2026-12-20 via GitHub search (57 repos): languages by repo count.
"""
import os
OUT = os.path.join(os.path.dirname(__file__), "cards")
os.makedirs(OUT, exist_ok=True)

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")

THEMES = {
    "dark":  dict(bg="#0b1f22", bg2="#062a2e", card="#0d2428", border="#14532d33",
                  text="#e6f4f1", muted="#8fb8b2", accent="#2dd4bf", accent2="#f59e0b"),
    "light": dict(bg="#f0fdfa", bg2="#ccfbf1", card="#ffffff", border="#99f6e4",
                  text="#042f2e", muted="#527a75", accent="#0d9488", accent2="#d97706"),
}
FONT = "font-family=\"'Segoe UI',Ubuntu,'Helvetica Neue',sans-serif\""

def save(name, svg):
    with open(os.path.join(OUT, name), "w") as f: f.write(svg)
    print(name)

def hero(t, th):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="300" viewBox="0 0 1000 300">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{th['bg2']}"/><stop offset="1" stop-color="{th['bg']}"/></linearGradient></defs>
<rect width="1000" height="300" rx="18" fill="url(#g)"/>
<circle cx="880" cy="40" r="150" fill="{th['accent']}" opacity="0.12"/>
<circle cx="940" cy="260" r="110" fill="{th['accent2']}" opacity="0.10"/>
<text x="56" y="96" {FONT} font-size="52" font-weight="800" fill="{th['text']}">Miftah Teguh</text>
<text x="58" y="140" {FONT} font-size="25" font-weight="700" fill="{th['accent']}">Full-Stack Builder · Indonesia</text>
<text x="58" y="182" {FONT} font-size="19" fill="{th['muted']}">Building SaaS products and business systems that ship.</text>
<text x="58" y="212" {FONT} font-size="16" fill="{th['muted']}">Arsipin · Kejar Target · Documenta · CodeCraft</text>
<g {FONT} font-size="14">
<rect x="56" y="238" width="150" height="34" rx="17" fill="none" stroke="{th['accent']}"/>
<text x="82" y="260" fill="{th['accent']}">codecraft.co.id</text>
<rect x="220" y="238" width="132" height="34" rx="17" fill="none" stroke="{th['accent2']}"/>
<text x="246" y="260" fill="{th['accent2']}">kejartarget.id</text>
</g>
<g font-family="'JetBrains Mono',Consolas,monospace" font-size="15">
<rect x="640" y="66" width="304" height="168" rx="14" fill="{th['card']}" stroke="{th['border']}"/>
<circle cx="664" cy="90" r="6" fill="#f87171"/><circle cx="686" cy="90" r="6" fill="#fbbf24"/><circle cx="708" cy="90" r="6" fill="#34d399"/>
<text x="664" y="128" fill="{th['accent2']}">const</text><text x="716" y="128" fill="{th['text']}">builder = {{</text>
<text x="688" y="154" fill="{th['muted']}">focus: [</text><text x="748" y="154" fill="{th['accent']}">'SaaS','Systems'</text><text x="912" y="154" fill="{th['muted']}">],</text>
<text x="688" y="180" fill="{th['muted']}">stack: [</text><text x="748" y="180" fill="{th['accent']}">'PHP','React','Go'</text><text x="912" y="180" fill="{th['muted']}">],</text>
<text x="688" y="206" fill="{th['muted']}">ships:</text><text x="756" y="206" fill="{th['accent2']}">true</text>
<text x="664" y="228" fill="{th['text']}">}};</text>
</g></svg>'''

def stats(t, th):
    rows = [("Public repositories", "13"), ("Total repositories", "57"),
            ("Stars earned", "23"), ("Products live", "6+")]
    body = "".join(
        f'<text x="28" y="{86+i*38}" {FONT} font-size="16" fill="{th["muted"]}">{k}</text>'
        f'<text x="452" y="{86+i*38}" {FONT} font-size="17" font-weight="700" text-anchor="end" fill="{th["text"]}">{v}</text>'
        for i, (k, v) in enumerate(rows))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="490" height="240" viewBox="0 0 490 240">
<rect width="490" height="240" rx="16" fill="{th['card']}" stroke="{th['border']}"/>
<text x="28" y="46" {FONT} font-size="20" font-weight="800" fill="{th['text']}">GitHub Stats</text>
<rect x="28" y="56" width="44" height="4" rx="2" fill="{th['accent']}"/>{body}</svg>'''

LANGS = [("TypeScript", 44, "#3178c6"), ("PHP", 23, "#777bb4"), ("JavaScript", 8, "#f1e05a"),
         ("HTML", 8, "#e34c26"), ("Shell", 6, "#89e051"), ("Other", 11, "#8b949e")]
def languages(t, th):
    body = ""
    for i, (name, pct, color) in enumerate(LANGS):
        y = 84 + i * 26
        body += (f'<circle cx="36" cy="{y-5}" r="6" fill="{color}"/>'
                 f'<text x="52" y="{y}" {FONT} font-size="15" fill="{th["text"]}">{name}</text>'
                 f'<rect x="180" y="{y-11}" width="220" height="10" rx="5" fill="{th["border"]}"/>'
                 f'<rect x="180" y="{y-11}" width="{220*pct/100:.0f}" height="10" rx="5" fill="{color}"/>'
                 f'<text x="462" y="{y}" {FONT} font-size="14" text-anchor="end" fill="{th["muted"]}">{pct}%</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="490" height="240" viewBox="0 0 490 240">
<rect width="490" height="240" rx="16" fill="{th['card']}" stroke="{th['border']}"/>
<text x="28" y="46" {FONT} font-size="20" font-weight="800" fill="{th['text']}">Top Languages</text>
<rect x="28" y="56" width="44" height="4" rx="2" fill="{th['accent2']}"/>{body}</svg>'''

PRODUCTS = [
    ("Arsipin", "Multi-tenant document", "management SaaS", "arsipin.id", "#2dd4bf"),
    ("Kejar Target", "Free business document", "generators for UMKM", "kejartarget.id", "#f59e0b"),
    ("Documenta", "Document signing and", "print station platform", "documenta.co.id", "#38bdf8"),
    ("CodeCraft", "Web services studio,", "systems that ship", "codecraft.co.id", "#a78bfa"),
    ("Undang.org", "Digital invitations", "for every occasion", "undang.org", "#fb7185"),
    ("CentricHUB", "Customer-centric hub", "for business teams", "customercentric.id", "#34d399"),
]
def product(p, th):
    name, l1, l2, url, color = p
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="326" height="150" viewBox="0 0 326 150">
<rect width="326" height="150" rx="16" fill="{th['card']}" stroke="{th['border']}"/>
<rect x="22" y="22" width="46" height="46" rx="12" fill="{color}" opacity="0.18"/>
<text x="45" y="54" {FONT} font-size="24" font-weight="800" text-anchor="middle" fill="{color}">{name[0]}</text>
<text x="82" y="46" {FONT} font-size="20" font-weight="800" fill="{th['text']}">{esc(name)}</text>
<text x="82" y="68" {FONT} font-size="13" fill="{th['accent']}">{url}</text>
<text x="22" y="104" {FONT} font-size="15" fill="{th['muted']}">{l1}</text>
<text x="22" y="126" {FONT} font-size="15" fill="{th['muted']}">{l2}</text></svg>'''

STACK = ["PHP", "Laravel", "React", "TypeScript", "Go", "PostgreSQL", "Docker", "Cloudflare"]
def stack(t, th):
    x = 28; pills = ""
    for s in STACK:
        w = 34 + len(s) * 10
        pills += (f'<rect x="{x}" y="64" width="{w}" height="38" rx="19" fill="{th["card"]}" stroke="{th["accent"]}"/>'
                  f'<text x="{x+w/2}" y="89" {FONT} font-size="16" font-weight="600" text-anchor="middle" fill="{th["text"]}">{s}</text>')
        x += w + 14
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="130" viewBox="0 0 1000 130">
<rect width="1000" height="130" rx="16" fill="{th['bg']}" stroke="{th['border']}"/>
<text x="28" y="44" {FONT} font-size="20" font-weight="800" fill="{th['text']}">Tech Stack</text>{pills}</svg>'''

def cta(t, th):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="160" viewBox="0 0 1000 160">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{th['bg2']}"/><stop offset="1" stop-color="{th['bg']}"/></linearGradient></defs>
<rect width="1000" height="160" rx="18" fill="url(#g)"/>
<circle cx="920" cy="10" r="120" fill="{th['accent']}" opacity="0.12"/>
<text x="48" y="74" {FONT} font-size="34" font-weight="800" fill="{th['text']}">Let's build something together</text>
<text x="48" y="110" {FONT} font-size="17" fill="{th['muted']}">Have a product or system to ship? Start at CodeCraft.</text>
<rect x="742" y="56" width="210" height="50" rx="25" fill="{th['accent']}"/>
<text x="847" y="88" {FONT} font-size="17" font-weight="700" text-anchor="middle" fill="#042f2e">codecraft.co.id</text></svg>'''

def heading(text, th):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="54" viewBox="0 0 1000 54">
<text x="4" y="36" {FONT} font-size="27" font-weight="800" fill="{th['text']}">{text}</text>
<rect x="4" y="44" width="52" height="4" rx="2" fill="{th['accent']}"/></svg>'''

for tname, th in THEMES.items():
    save(f"hero-{tname}.svg", hero(tname, th))
    save(f"stats-{tname}.svg", stats(tname, th))
    save(f"languages-{tname}.svg", languages(tname, th))
    save(f"stack-{tname}.svg", stack(tname, th))
    save(f"cta-{tname}.svg", cta(tname, th))
    save(f"h-products-{tname}.svg", heading("Featured Products", th))
    for p in PRODUCTS:
        slug = p[0].lower().replace(" ", "-").replace(".", "")
        save(f"product-{slug}-{tname}.svg", product(p, th))
print("done")
