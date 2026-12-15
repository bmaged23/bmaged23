"""Draw the six cover cards in assets/projects/ for the profile README's featured projects.

    CHROME=/path/to/chrome uv run --with playwright --with pillow python assets/source/make_cards.py

Each card pairs the project's name and one checked result with a real screenshot or diagram,
downloaded from the project's own public repository. CHROME is optional: without it Playwright
uses its own browser (`playwright install chromium`). Text uses the Inter font when installed.
"""

import io
import os
import tempfile
import urllib.request
from html import escape
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "projects"
RAW = "https://raw.githubusercontent.com/bmaged23"
W, H = 1200, 630

PROJECTS = [
    {
        "slug": "industrial-pulse",
        "kicker": "Predictive maintenance · MLOps",
        "name": "IndustrialPulse",
        "tagline": "Predicts how many flights each engine has left, and explains why.",
        "pill": "55 ms sensor → stored result",
        "accent": "#22d3ee",
        "image": f"{RAW}/industrial-pulse/main/docs/images/console/overview.png",
        "kind": "app",
    },
    {
        "slug": "secureagent-rag",
        "kicker": "LLM security · Multi-agent RAG",
        "name": "SecureAgent-RAG",
        "tagline": "Multi-agent RAG with nine security controls, each one measured.",
        "pill": "60 / 60 fresh attacks stopped",
        "accent": "#f472b6",
        "image": f"{RAW}/SecureAgent-RAG/main/docs/img/pipeline.svg",
        "size": (900, 408),
        "kind": "diagram",
    },
    {
        "slug": "memtrellis",
        "kicker": "Agent memory · Python library",
        "name": "MemTrellis",
        "tagline": "Long- and short-term memory for AI agents.",
        "pill": "Facts · summaries · exact recall",
        "accent": "#a78bfa",
        "image": f"{RAW}/MemTrellis/main/docs/assets/workflow.svg",
        "size": (960, 436),
        "kind": "diagram",
    },
    {
        "slug": "distill-vs-finetune",
        "kicker": "Research · LLM, vision, speech",
        "name": "Distill vs Fine-tune",
        "tagline": "Does knowledge distillation beat fine-tuning? Three experiments.",
        "pill": "Text · images · speech",
        "accent": "#fbbf24",
        "image": f"{RAW}/distill-vs-finetune/main/results/charts/test_scores.svg",
        "size": (720, 412),
        "kind": "diagram",
    },
    {
        "slug": "linguabridge",
        "kicker": "Speech AI · English ⇄ German",
        "name": "LinguaBridge",
        "tagline": "Real-time speech-to-speech translation and conversation.",
        "pill": "2.53 s median to first audio",
        "accent": "#34d399",
        "image": f"{RAW}/linguabridge-en-de-sts/main/docs/demo/demo-cover.png",
        "crop": (566, 91, 1544, 805),  # the app window inside the demo poster
        "kind": "app",
    },
    {
        "slug": "document-parser",
        "kicker": "Document AI · OCR + VLMs",
        "name": "Multimodal Document Parser",
        "tagline": "Compares OCR and vision-language models on a 6 GB GPU.",
        "pill": "91.7% visual-region recall",
        "accent": "#38bdf8",
        "image": f"{RAW}/multimodal-document-parser/main/docs/assets/demo-table.png",
        "kind": "app",
    },
]

CSS = """
* { box-sizing: border-box; margin: 0; }
html, body { width: %(W)dpx; height: %(H)dpx; background: #060a18; }
body { font-family: Inter, "Segoe UI", Helvetica, Arial, sans-serif; color: #e2e8f0; overflow: hidden; }
.card { position: relative; width: %(W)dpx; height: %(H)dpx; overflow: hidden;
  background: linear-gradient(135deg, #060a18 0%%, #0c1433 55%%, #1c0f40 100%%); }
.glow { position: absolute; width: 760px; height: 760px; right: -170px; top: -150px; border-radius: 50%%;
  background: radial-gradient(closest-side, color-mix(in srgb, var(--accent) 30%%, transparent), transparent); }
.glow2 { position: absolute; width: 620px; height: 620px; left: -260px; bottom: -330px; border-radius: 50%%;
  background: radial-gradient(closest-side, rgba(139, 92, 246, .30), transparent); }
.dots { position: absolute; inset: 0 0 0 560px;
  background-image: radial-gradient(rgba(148, 163, 184, .22) 1.3px, transparent 1.6px); background-size: 24px 24px;
  -webkit-mask-image: linear-gradient(90deg, transparent, #000 35%%); }
.text { position: absolute; left: 64px; top: 0; bottom: 0; width: 540px;
  display: flex; flex-direction: column; justify-content: center; gap: 26px; }
.kicker { display: flex; align-items: center; gap: 14px; font-size: 21px; font-weight: 700;
  letter-spacing: .14em; text-transform: uppercase; color: var(--accent); }
.kicker::before { content: ""; width: 34px; height: 4px; border-radius: 2px; background: var(--accent); }
h1 { font-family: "Inter Display", Inter, sans-serif; font-size: 62px; line-height: 1.04; font-weight: 800;
  letter-spacing: -.02em; color: #fff; }
.tag { font-size: 29px; line-height: 1.38; color: #cbd5e1; font-weight: 450; }
.pill { align-self: flex-start; display: flex; align-items: center; gap: 14px; padding: 13px 26px 13px 20px;
  border-radius: 999px; font-size: 27px; font-weight: 650; color: #fff;
  background: color-mix(in srgb, var(--accent) 14%%, rgba(15, 23, 42, .8));
  border: 2px solid color-mix(in srgb, var(--accent) 65%%, transparent); }
.pill i { width: 14px; height: 14px; border-radius: 50%%; background: var(--accent);
  box-shadow: 0 0 0 6px color-mix(in srgb, var(--accent) 25%%, transparent); }
.stage { position: absolute; left: 636px; top: 0; bottom: 0; width: 700px; display: flex; align-items: center;
  perspective: 1500px; }
.shot { width: 640px; border-radius: 18px; overflow: hidden; background: #0f172a;
  transform: rotateY(-14deg) rotateX(3deg); transform-origin: left center;
  border: 1.5px solid rgba(255, 255, 255, .14);
  box-shadow: 0 40px 80px rgba(0, 0, 0, .55), 0 0 0 1px rgba(0, 0, 0, .4),
    0 0 90px color-mix(in srgb, var(--accent) 22%%, transparent); }
.bar { height: 34px; display: flex; align-items: center; gap: 9px; padding: 0 16px; background: #1e293b; }
.bar b { width: 12px; height: 12px; border-radius: 50%%; background: #475569; }
.bar b:nth-child(1) { background: #f87171; } .bar b:nth-child(2) { background: #fbbf24; } .bar b:nth-child(3) { background: #34d399; }
.shot img { display: block; width: 100%%; }
.nw { white-space: nowrap; }
""" % {"W": W, "H": H}


def fetch(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=60) as response:
        return response.read()


def picture(project: dict, browser, work: Path) -> Path:
    """Return a PNG of the project's visual: downloaded, rasterized at 2x when SVG, cropped if asked."""
    data = fetch(project["image"])
    target = work / f"{project['slug']}.png"
    if project["image"].endswith(".svg"):
        source = work / f"{project['slug']}.svg"
        source.write_bytes(data)
        w, h = project["size"]
        page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
        page.goto(source.as_uri())
        page.wait_for_timeout(3000)  # let animated diagrams reach a full frame
        page.screenshot(path=str(target))
        page.close()
        return target
    image = Image.open(io.BytesIO(data)).convert("RGB")
    if "crop" in project:
        image = image.crop(project["crop"])
    image.save(target)
    return target


def words(text: str) -> str:
    """Escape text and keep hyphenated words on one line, so "SecureAgent-RAG" never splits."""
    return " ".join(f'<span class="nw">{escape(w)}</span>' if "-" in w else escape(w) for w in text.split(" "))


# Shrinks the name until it fits its column, and reports how many lines the tagline takes.
FIT = """() => {
  const h = document.querySelector("h1"); let size = 62;
  while (h.scrollWidth > h.clientWidth && size > 40) { size -= 1; h.style.fontSize = size + "px"; }
  const t = document.querySelector(".tag");
  return {size, taglineLines: Math.round(t.offsetHeight / parseFloat(getComputedStyle(t).lineHeight))};
}"""


def card_html(project: dict, image: Path) -> str:
    bar = '<div class="bar"><b></b><b></b><b></b></div>' if project["kind"] == "app" else ""
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="card" style="--accent: {project['accent']}">
<div class="glow"></div><div class="glow2"></div><div class="dots"></div>
<div class="stage"><div class="shot">{bar}<img src="{image.as_uri()}"></div></div>
<div class="text"><div class="kicker">{escape(project['kicker'])}</div><h1>{words(project['name'])}</h1>
<p class="tag">{words(project['tagline'])}</p><div class="pill"><i></i>{escape(project['pill'])}</div></div>
</div></body></html>"""


def main() -> None:
    OUT.mkdir(exist_ok=True)
    chrome = os.environ.get("CHROME")
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        work = Path(tmp)
        browser = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
        for project in PROJECTS:
            html = work / f"{project['slug']}.html"
            html.write_text(card_html(project, picture(project, browser, work)), encoding="utf-8")
            page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
            page.goto(html.as_uri())
            page.wait_for_timeout(300)
            fit = page.evaluate(FIT)
            if fit["taglineLines"] > 2:
                print(f"warning: {project['slug']} tagline takes {fit['taglineLines']} lines")
            shot = work / f"{project['slug']}-card.png"
            page.screenshot(path=str(shot))
            page.close()
            out = OUT / f"{project['slug']}.jpg"
            Image.open(shot).convert("RGB").save(out, quality=90, optimize=True, progressive=True)
            print(f"wrote {out.relative_to(ROOT.parent)} ({out.stat().st_size / 1024:.0f} KB, name {fit['size']}px)")
        browser.close()


if __name__ == "__main__":
    main()
