"""Builds the README cards in assets/, one dark and one light version each.

Edit the text below, then run: python3 scripts/build_assets.py
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
THEMES = {
    "dark": dict(bg="#11161d", line="#2b333d", text="#f0f6fc", muted="#9aa5b1", accent="#3ddc97", chip="#1c242d"),
    "light": dict(bg="#ffffff", line="#d1d9e0", text="#1f2328", muted="#59636e", accent="#0a7f55", chip="#eff3f6"),
}

ABOUT = [
    ("role", "Software Engineering Intern"),
    ("at", "Eureka Innovations"),
    ("study", "Physical Science with ICT"),
    ("uni", "Sri Jayewardenepura"),
    ("speaks", "Tamil, Sinhala, English"),
]
NOW = ("ProofPay", ["Milestone payments for freelancers and", "clients. The backend runs on PayPal Sandbox;", "AI requirement checks come next."],
       ["FastAPI", "SQLAlchemy", "PayPal"], "PayPal AI Hackathon 2026")
PROJECTS = {
    "distributed": ("py-distributed-compute", ["MapReduce engine built from scratch, with a", "custom TCP RPC protocol, worker heartbeats", "and automatic task retries."], ["Python", "asyncio", "TCP"]),
    "veritas": ("veritas-ai", ["Experimental document intelligence. The goal:", "trace every claim to its source and flag", "contradictions between documents."], ["Python", "Docling", "Ollama"]),
    "feedback": ("Multilingual Feedback Analyzer", ["Feedback analytics API for Tamil, Sinhala,", "English, and code-mixed Singlish and", "Tanglish."], ["TypeScript", "Express", "Gemini"]),
    "payirbot": ("payirbot-ai", ["Plant disease detection for a field robot,", "from MobileNetV2 training to TensorFlow", "Lite export."], ["TensorFlow", "TFLite", "Streamlit"]),
}


def svg(w, h, t, body, css=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
text{{font-family:{SANS};fill:{t['text']}}} .m{{font-family:{MONO}}} .s{{fill:{t['muted']}}} .a{{fill:{t['accent']}}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<rect x="4.5" y="4.5" width="{w - 9}" height="{h - 9}" rx="14" fill="{t['bg']}" stroke="{t['line']}"/>
{body}
</svg>
"""


def text(x, y, s, size, cls="", weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" class="{cls}" {extra}>{escape(s)}</text>'


def chips(items, y, t):
    out, x = [], 28
    for item in items:
        w = round(len(item) * 7.6 + 20)
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="25" rx="7" fill="{t["chip"]}"/>')
        out.append(text(x + w / 2, y + 17, item, 12.5, "m s", extra='text-anchor="middle"'))
        x += w + 8
    return "".join(out)


def hero(t):
    mx, my = 578, 140
    workers = [(744, 56), (744, 112), (744, 168), (744, 224)]
    parts = [
        text(44, 118, "Nivash Sharma", 58, weight=700, extra='letter-spacing="-1.5"'),
        text(46, 160, "I build AI applications, backend APIs", 22, "s"),
        text(46, 190, "and distributed systems.", 22, "s"),
    ]
    for i, (x, y) in enumerate(workers):
        d = f"M{mx} {my} C{mx + 80} {my} {x - 90} {y} {x} {y}"
        parts.append(f'<path d="{d}" fill="none" stroke="{t["line"]}" stroke-width="1.5"/>')
        parts.append(f'<path d="{d}" pathLength="100" class="p" style="animation-delay:{-i * .7}s"/>')
    for x, y in workers:
        parts.append(f'<rect x="{x - 15}" y="{y - 15}" width="30" height="30" rx="8" fill="{t["bg"]}" stroke="{t["muted"]}" stroke-width="1.5"/><circle cx="{x}" cy="{y}" r="4" fill="{t["accent"]}"/>')
    parts.append(f'<rect x="{mx - 25}" y="{my - 25}" width="50" height="50" rx="13" fill="{t["accent"]}"/>')
    parts.append(f'<path d="M{mx - 7} {my - 9}l-9 9 9 9M{mx + 7} {my - 9}l9 9-9 9" fill="none" stroke="{t["bg"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    css = (f".p{{fill:none;stroke:{t['accent']};stroke-width:3;stroke-linecap:round;stroke-dasharray:7 113;animation:f 2.8s linear infinite}}"
           "@keyframes f{from{stroke-dashoffset:7}to{stroke-dashoffset:-113}}")
    return svg(828, 280, t, "\n".join(parts), css)


def about(t):
    rows = [text(28, 46, "$ whoami", 16, "m a", 600) + f'<rect x="112" y="32" width="9" height="18" class="a c"/>']
    for i, (k, v) in enumerate(ABOUT):
        rows.append(text(28, 84 + i * 29, k, 14.5, "m s") + text(98, 84 + i * 29, v, 14.5, "m"))
    return svg(412, 230, t, "\n".join(rows), ".c{animation:b 1.1s steps(1) infinite}@keyframes b{50%{opacity:0}}")


def card(t, name, lines, tags, label=None):
    y, parts, css = 48, [], ""
    if label:
        parts.append(f'<circle cx="33" cy="41" r="5" class="a d"/>' + text(47, 46, label, 14, "a", 600))
        css, y = ".d{animation:d 2s ease-in-out infinite}@keyframes d{50%{opacity:.3}}", 82
    parts.append(text(28, y, name, 20, weight=650))
    if not label:
        parts.append(f'<path d="M372 34h10v10M382 34l-13 13" fill="none" stroke="{t["muted"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
    parts += [text(28, y + 30 + i * 22, s, 15, "s") for i, s in enumerate(lines)]
    h = 230 if label else 194
    parts.append(chips(tags, h - 45, t))
    return svg(412, h, t, "\n".join(parts), css)


OUT.mkdir(exist_ok=True)
for theme, t in THEMES.items():
    files = {"hero": hero(t), "about": about(t), "now": card(t, *NOW)}
    files |= {k: card(t, *v) for k, v in PROJECTS.items()}
    for name, content in files.items():
        (OUT / f"{name}-{theme}.svg").write_text(content, encoding="utf-8")
