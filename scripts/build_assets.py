"""Builds the README banner in assets/, one dark and one light version each.

Edit the text below, then run: python3 scripts/build_assets.py
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
THEMES = {
    "dark": dict(bg="#11161d", line="#2b333d", text="#f0f6fc", muted="#9aa5b1", accent="#3ddc97"),
    "light": dict(bg="#ffffff", line="#d1d9e0", text="#1f2328", muted="#59636e", accent="#0a7f55"),
}

NAME = "Nivash Sharma"
ROLE = "AI Engineering  ·  LLM Systems  ·  Backend"
PITCH = ["I build LLM systems you can verify,", "and the backends that run them."]



def svg(w, h, t, body, css=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
text{{font-family:{SANS};fill:{t['text']}}} .s{{fill:{t['muted']}}} .a{{fill:{t['accent']}}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<rect x="4.5" y="4.5" width="{w - 9}" height="{h - 9}" rx="14" fill="{t['bg']}" stroke="{t['line']}"/>
{body}
</svg>
"""


def text(x, y, s, size, cls="", weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" class="{cls}" {extra}>{escape(s)}</text>'


def hero(t):
    mx, my = 610, 140
    workers = [(760, y) for y in (56, 112, 168, 224)]
    parts = [
        text(44, 108, NAME, 60, weight=700, extra='letter-spacing="-1.5"'),
        text(46, 146, ROLE, 20, "a", 600),
        text(46, 192, PITCH[0], 22, "s"),
        text(46, 222, PITCH[1], 22, "s"),
    ]
    for i, (x, y) in enumerate(workers):
        d = f"M{mx} {my} C{mx + 80} {my} {x - 80} {y} {x} {y}"
        parts.append(f'<path d="{d}" fill="none" stroke="{t["line"]}" stroke-width="1.5"/>')
        parts.append(f'<path d="{d}" pathLength="100" class="p" style="animation-delay:{-i * .7}s"/>')
    for x, y in workers:
        parts.append(f'<rect x="{x - 15}" y="{y - 15}" width="30" height="30" rx="8" fill="{t["bg"]}" stroke="{t["muted"]}" stroke-width="1.5"/><circle cx="{x}" cy="{y}" r="4" fill="{t["accent"]}"/>')
    parts.append(f'<rect x="{mx - 25}" y="{my - 25}" width="50" height="50" rx="13" fill="{t["accent"]}"/>')
    parts.append(f'<path d="M{mx - 7} {my - 9}l-9 9 9 9M{mx + 7} {my - 9}l9 9-9 9" fill="none" stroke="{t["bg"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    css = (f".p{{fill:none;stroke:{t['accent']};stroke-width:3;stroke-linecap:round;stroke-dasharray:7 113;animation:f 2.8s linear infinite}}"
           "@keyframes f{from{stroke-dashoffset:7}to{stroke-dashoffset:-113}}")
    return svg(828, 280, t, "\n".join(parts), css)


OUT.mkdir(exist_ok=True)
for theme, t in THEMES.items():
    (OUT / f"hero-{theme}.svg").write_text(hero(t), encoding="utf-8")
