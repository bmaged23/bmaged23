"""Draw assets/banner.svg, the animated banner at the top of the profile README.

    python assets/source/make_banner.py

No dependencies. The banner is plain SVG with CSS animation: signals flow through a small network
(data -> train -> evaluate -> deploy) and the line under the title cycles through four phrases.
Motion stops for visitors who ask their system for reduced motion.
"""

from pathlib import Path
from xml.sax.saxutils import escape

W, H = 1280, 360
CYCLE = 3.6  # seconds for one signal to cross the network and rest
HOP = CYCLE * 0.22  # seconds on one edge; matches the 22% in @keyframes flow
PHRASES = [
    "Building LLM agents & RAG systems",
    "Fine-tuning LLM, speech & vision models",
    "Shipping ML systems with MLOps & CI/CD",
    "Measuring every model I ship",
]
# (text, dot colour, pulsing dot)
CHIPS = [
    ("Master's student · FH JOANNEUM", "#22d3ee", False),
    ("Graz, Austria", "#a78bfa", False),
    ("Open to AI / ML roles", "#34d399", True),
]
LAYERS = [  # (label, x, node y positions)
    ("DATA", 880, [105, 155, 205, 255]),
    ("TRAIN", 990, [80, 130, 180, 230, 280]),
    ("EVALUATE", 1100, [80, 130, 180, 230, 280]),
    ("DEPLOY", 1210, [130, 180, 230]),
]
CHAINS = [  # node index per layer, colour, start delay (s)
    ((0, 1, 2, 1), "#22d3ee", 0.0),
    ((2, 3, 1, 0), "#a78bfa", -0.9),
    ((1, 0, 3, 2), "#f472b6", -1.8),
    ((3, 4, 4, 2), "#22d3ee", -2.7),
    ((0, 2, 0, 1), "#a78bfa", -1.35),
    ((3, 1, 2, 1), "#f472b6", -3.15),
]


def node(layer: int, index: int) -> tuple[int, int]:
    _, x, ys = LAYERS[layer]
    return x, ys[index]


def chip_width(text: str) -> float:
    return round(len(text) * 8.25, 1)  # text width at 15 px; fitted exactly with textLength


def build() -> str:
    edges, pulses, nodes, rings, labels = [], [], [], [], []
    for li in range(len(LAYERS) - 1):
        for a in range(len(LAYERS[li][2])):
            for b in range(len(LAYERS[li + 1][2])):
                (x1, y1), (x2, y2) = node(li, a), node(li + 1, b)
                edges.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
    for path, colour, start in CHAINS:
        for li in range(len(path) - 1):
            (x1, y1), (x2, y2) = node(li, path[li]), node(li + 1, path[li + 1])
            delay = round(start + li * HOP, 3)
            for cls in ("pulse halo", "pulse"):  # a wide faint stroke under a thin bright one reads as glow
                pulses.append(
                    f'<line class="{cls}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" pathLength="100" '
                    f'stroke="{colour}" style="animation-delay:{delay}s"/>'
                )
        x, y = node(len(path) - 1, path[-1])
        delay = round(start + (len(path) - 1) * HOP, 3)
        rings.append(
            f'<circle class="ping" cx="{x}" cy="{y}" r="9" stroke="{colour}" '
            f'style="animation-delay:{delay}s"/>'
        )
    for li, (label, x, ys) in enumerate(LAYERS):
        for i, y in enumerate(ys):
            delay = -round((li * 0.37 + i * 0.53) % CYCLE, 2)
            nodes.append(f'<circle class="node" cx="{x}" cy="{y}" r="9" style="animation-delay:{delay}s"/>')
        labels.append(f'<text x="{x}" y="330" text-anchor="middle">{label}</text>')

    words = []
    for i, phrase in enumerate(PHRASES):
        first = " first" if i == 0 else ""
        words.append(
            f'<text class="word{first}" x="92" y="264" style="animation-delay:{i * 3}s">{escape(phrase)}</text>'
        )

    chips, x = [], 64
    for text, colour, live in CHIPS:
        tw = chip_width(text)
        w = 34 + tw + 18
        dot = f'<circle cx="{x + 19}" cy="311" r="5" fill="{colour}"/>'
        halo = (
            f'<circle class="live" cx="{x + 19}" cy="311" r="5" fill="none" stroke="{colour}" stroke-width="2"/>'
            if live
            else ""
        )
        chips.append(
            f'<rect x="{x}" y="292" width="{w}" height="38" rx="19" fill="#0f172a" fill-opacity=".72" '
            f'stroke="{colour}" stroke-opacity=".55"/>{dot}{halo}'
            f'<text x="{x + 34}" y="316.5" textLength="{tw}" lengthAdjust="spacingAndGlyphs">{escape(text)}</text>'
        )
        x += w + 12

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
<title id="title">Bola Maged · Generative AI &amp; Machine Learning Engineer</title>
<desc id="desc">Building LLM agents and RAG systems, fine-tuning LLM, speech and vision models, shipping ML systems with MLOps, and measuring every model. Master's student at FH JOANNEUM, Graz, Austria. Open to AI and ML roles.</desc>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#060a18"/><stop offset=".55" stop-color="#0c1433"/><stop offset="1" stop-color="#1c0f40"/></linearGradient>
<linearGradient id="ink" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#67e8f9"/><stop offset=".55" stop-color="#a5b4fc"/><stop offset="1" stop-color="#f0abfc"/></linearGradient>
<linearGradient id="name" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c7d2fe"/></linearGradient>
<radialGradient id="glowC"><stop offset="0" stop-color="#22d3ee" stop-opacity=".30"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></radialGradient>
<radialGradient id="glowV"><stop offset="0" stop-color="#8b5cf6" stop-opacity=".34"/><stop offset="1" stop-color="#8b5cf6" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".35" stop-color="#fff" stop-opacity="1"/></linearGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="#94a3b8" fill-opacity=".22"/></pattern>
<mask id="dotsFade"><rect x="700" width="580" height="{H}" fill="url(#fade)"/></mask>
<clipPath id="card"><rect width="{W}" height="{H}" rx="24"/></clipPath>
</defs>
<style>
.sans {{ font-family: "Segoe UI", "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif; }}
.mono {{ font-family: "Cascadia Code", "SFMono-Regular", Consolas, Menlo, "Liberation Mono", monospace; }}
.edges line {{ stroke: #8b9bc7; stroke-opacity: .15; stroke-width: 1.2; }}
.pulse {{ fill: none; stroke-width: 3; stroke-linecap: round; stroke-dasharray: 12 100; stroke-dashoffset: 112; opacity: 0; animation: flow {CYCLE}s linear infinite; }}
.pulse.halo {{ stroke-width: 10; stroke-opacity: .22; }}
@keyframes flow {{ 0% {{ stroke-dashoffset: 112; opacity: 0; }} 2% {{ opacity: 1; }} 22% {{ stroke-dashoffset: 0; opacity: 1; }} 24% {{ opacity: 0; }} 100% {{ stroke-dashoffset: 0; opacity: 0; }} }}
.node {{ fill: #111a3d; stroke: #7dd3fc; stroke-width: 2; animation: breathe {CYCLE}s ease-in-out infinite; }}
@keyframes breathe {{ 0%, 100% {{ opacity: .55; }} 50% {{ opacity: 1; }} }}
.ping {{ fill: none; stroke-width: 2; opacity: 0; transform-box: fill-box; transform-origin: center; animation: ping {CYCLE}s ease-out infinite; }}
@keyframes ping {{ 0% {{ opacity: .9; transform: scale(1); }} 30% {{ opacity: 0; transform: scale(2.6); }} 100% {{ opacity: 0; transform: scale(2.6); }} }}
.word {{ opacity: 0; fill: url(#ink); font-size: 27px; font-weight: 700; animation: word 12s ease-in-out infinite; }}
@keyframes word {{ 0% {{ opacity: 0; transform: translateY(14px); }} 3% {{ opacity: 1; transform: translateY(0); }} 22% {{ opacity: 1; transform: translateY(0); }} 25% {{ opacity: 0; transform: translateY(-14px); }} 100% {{ opacity: 0; transform: translateY(-14px); }} }}
.caret {{ animation: blink 1.1s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
.live {{ transform-box: fill-box; transform-origin: center; animation: live 2s ease-out infinite; }}
@keyframes live {{ 0% {{ opacity: .9; transform: scale(1); }} 70%, 100% {{ opacity: 0; transform: scale(2.4); }} }}
@media (prefers-reduced-motion: reduce) {{ .pulse, .node, .ping, .word, .caret, .live {{ animation: none; }} .word.first {{ opacity: 1; }} }}
</style>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect x="700" width="580" height="{H}" fill="url(#dots)" mask="url(#dotsFade)"/>
<circle cx="60" cy="10" r="300" fill="url(#glowV)" opacity=".5"/>
<circle cx="1040" cy="160" r="290" fill="url(#glowC)"/>
<circle cx="1230" cy="340" r="240" fill="url(#glowV)"/>
<g class="edges">{"".join(edges)}</g>
<g>{"".join(pulses)}</g>
<g>{"".join(rings)}</g>
<g>{"".join(nodes)}</g>
<g class="mono" fill="#7c8db5" font-size="12" letter-spacing="2.5">{"".join(labels)}</g>
<g class="mono"><text x="64" y="80" fill="#67e8f9" font-size="17" textLength="420" lengthAdjust="spacing">$ ship --from data --to production</text><rect class="caret" x="494" y="65" width="10" height="19" rx="1.5" fill="#67e8f9"/></g>
<g class="sans">
<text x="60" y="162" fill="url(#name)" font-size="80" font-weight="800" letter-spacing="-1.5">Bola Maged</text>
<text x="64" y="210" fill="#cbd5e1" font-size="30" font-weight="500">Generative AI &amp; Machine Learning Engineer</text>
<path d="M66 244 L78 254 L66 264" fill="none" stroke="#67e8f9" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
{"".join(words)}
<g fill="#e2e8f0" font-size="15" font-weight="600">{"".join(chips)}</g>
</g>
</g>
</svg>
"""


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "banner.svg"
    out.write_text(build(), encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size / 1024:.1f} KB)")
