"""Builds the README cards in assets/, one dark and one light version each.

Edit the text below, then run: python3 scripts/build_assets.py
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
THEMES = {
    "dark": dict(bg="#11161d", line="#2b333d", text="#f0f6fc", muted="#9aa5b1", accent="#3ddc97", chip="#1c242d", bar="#2a5f4a"),
    "light": dict(bg="#ffffff", line="#d1d9e0", text="#1f2328", muted="#59636e", accent="#0a7f55", chip="#eff3f6", bar="#a9d8c5"),
}

NAME = "Nivash Sharma"
ROLE = "Software Engineering Intern, Eureka Innovations"
PITCH = ["I build backend systems and applied AI,", "and I measure how well they work."]

# name: (figure, what it measures, title, description lines, tags)
CARDS = {
    "distributed": ("7.8×", "throughput, 1 to 8 workers", "py-distributed-compute",
                    ["MapReduce engine built from scratch: custom", "TCP RPC protocol, heartbeats and automatic", "retries. Backed by 629 tests."], ["Python", "asyncio", "TCP"]),
    "veritas": ("581", "automated tests", "veritas-ai",
                ["Turns PDF, Word and Excel files into", "structured claims, each linked to the exact", "source it came from."], ["Python", "Docling", "Ollama"]),
    "proofpay": ("PayPal", "AI Hackathon 2026", "ProofPay",
                 ["Milestone payments for freelancers, with", "retry-safe PayPal orders and verified,", "de-duplicated webhooks."], ["FastAPI", "SQLAlchemy", "PayPal"]),
    "predictor": ("0.948", "ROC AUC on 138k samples", "Smartphone Addiction Predictor",
                  ["Full-stack ML app that compares XGBoost,", "CatBoost and Random Forest on every", "prediction."], ["React", "Flask", "XGBoost"]),
    "pricepulse": ("90%", "minimum test coverage", "price-pulse",
                   ["Multi-store price tracker with scheduled", "checks, price-drop alerts and a Docker", "deployment."], ["Python", "Docker", "Streamlit"]),
    "feedback": ("5", "language varieties", "Multilingual Feedback Analyzer",
                 ["Feedback analytics API for Tamil, Sinhala,", "English, and code-mixed Singlish and", "Tanglish."], ["TypeScript", "Express", "Gemini"]),
    "payirbot": ("237", "automated tests", "payirbot-ai",
                 ["Plant disease detection for a field robot,", "from MobileNetV2 training to TensorFlow", "Lite on a Raspberry Pi."], ["TensorFlow", "TFLite", "OpenCV"]),
}
# Source: py-distributed-compute/docs/performance_baseline.md
THROUGHPUT = [("1", 88.8), ("2", 176.8), ("4", 349.8), ("8", 691.0)]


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


def card(t, figure, measure, title, lines, tags):
    parts = [
        f'<text x="28" y="58"><tspan font-size="32" font-weight="700" class="a" letter-spacing="-.5">{escape(figure)}</tspan>'
        f'<tspan dx="10" font-size="14.5" class="s">{escape(measure)}</tspan></text>',
        f'<path d="M372 34h10v10M382 34l-13 13" fill="none" stroke="{t["muted"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
        text(28, 98, title, 20, weight=650),
    ]
    parts += [text(28, 126 + i * 22, s, 15, "s") for i, s in enumerate(lines)]
    parts.append(chips(tags, 195, t))
    return svg(412, 240, t, "\n".join(parts))


def throughput(t):
    base, top, peak = 180, 74, max(v for _, v in THROUGHPUT)
    parts = [text(28, 44, "Tasks per second by worker count", 16, weight=600)]
    for i, (workers, value) in enumerate(THROUGHPUT):
        x, h = 44 + i * 86, (base - top) * value / peak
        fill = t["accent"] if value == peak else t["bar"]
        parts.append(f'<path d="M{x} {base}v{-h + 5:.1f}q0-5 5-5h48q5 0 5 5v{h - 5:.1f}z" fill="{fill}"/>')
        parts.append(text(x + 29, round(base - h - 8, 1), f"{value:.0f}", 14.5, "", 600, 'text-anchor="middle"'))
        parts.append(text(x + 29, base + 20, workers, 13.5, "s", extra='text-anchor="middle"'))
    parts.append(f'<path d="M28 {base + .5}h356" stroke="{t["line"]}"/>')
    parts.append(text(28, 222, "Lightweight tasks on one Apple M2 machine", 12.5, "s"))
    return svg(412, 240, t, "\n".join(parts))


OUT.mkdir(exist_ok=True)
for theme, t in THEMES.items():
    files = {"hero": hero(t), "throughput": throughput(t)} | {k: card(t, *v) for k, v in CARDS.items()}
    for name, content in files.items():
        (OUT / f"{name}-{theme}.svg").write_text(content, encoding="utf-8")
