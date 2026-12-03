from html import escape
from pathlib import Path
import argparse
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OWNER = "https://github.com/Yili-code/"
PORTFOLIO = "https://yili-code.github.io/"
COLORS = {
    "light": ("#eef6f5", "#ffffff", "#102c32", "#36555c", "#006453", "#a5c2bd"),
    "dark": ("#0b1821", "#10232d", "#eaf5f8", "#adc7ce", "#81e2d0", "#35545b"),
}

# Each diagram illustrates the mechanism of the corresponding project.
DIAGRAMS = {
    "queue": '<path d="M5 25h17m18 0h17m18 0h17"/><rect x="22" y="17" width="18" height="16" rx="2"/><rect x="57" y="17" width="18" height="16" rx="2"/><path d="m87 20 5 5-5 5"/>',
    "sources": '<path d="M8 8h15v10H8zm0 27h15v10H8zm15-22 29 13m-29 14 29-14m0 0h37"/><circle cx="57" cy="26" r="8"/>',
    "schedule": '<path d="M8 32h84m-73-12v12m26-19v19m31-24v24"/><circle cx="19" cy="32" r="4"/><circle cx="45" cy="32" r="4"/><circle cx="76" cy="32" r="4"/>',
    "graph": '<path d="m16 37 33-25 34 25H16m33-25v25"/><circle cx="16" cy="37" r="4"/><circle cx="49" cy="12" r="4"/><circle cx="83" cy="37" r="4"/>',
    "recall": '<path d="M8 39h84M20 39V22m19 17V16m23 23V10m28 29V4"/><circle cx="20" cy="22" r="3"/><circle cx="39" cy="16" r="3"/><circle cx="62" cy="10" r="3"/><circle cx="90" cy="4" r="3"/>',
}


def picture(name, alt):
    return (
        '<picture>\n'
        f'  <source media="(prefers-color-scheme: dark)" srcset="./assets/systems/{name}-dark.svg">\n'
        f'  <img alt="{escape(alt)}" src="./assets/systems/{name}-light.svg" width="100%">\n'
        '</picture>'
    )


def svg_document(width, height, title, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">\n'
        f'<title id="title">{escape(title)}</title>\n{body}\n</svg>\n'
    )


def hero(theme):
    dark = theme == "dark"
    bg = "#070F1D" if dark else "#102641"
    ink = "#F2F8FE"
    muted = "#B9CBDC"
    mint = "#6DFFD6"
    amber = "#FFD681"
    line = "#34546A"
    body = f"""
<defs>
  <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
    <path d="M24 0H0V24" fill="none" stroke="{line}" opacity=".38"/>
  </pattern>
  <linearGradient id="field" x2="1" y2="1">
    <stop stop-color="{bg}"/><stop offset="1" stop-color="#123951"/>
  </linearGradient>
  <clipPath id="edge"><rect x="1" y="1" width="898" height="378" rx="14"/></clipPath>
</defs>
<style>
  .packet {{ stroke-dasharray: 3 450; animation: packet 4s linear infinite; }}
  @keyframes packet {{ to {{ stroke-dashoffset: -453; }} }}
  @media (prefers-reduced-motion: reduce) {{ .packet {{ animation: none; }} }}
</style>
<g clip-path="url(#edge)">
  <rect width="900" height="380" fill="url(#field)"/>
  <rect x="322" width="578" height="380" fill="url(#grid)"/>
  <path d="M322 0v380M0 309h900" stroke="{line}"/>
  <path d="M0 0h900" stroke="{mint}" stroke-width="5"/>
</g>
<rect x="1" y="1" width="898" height="378" rx="14" fill="none" stroke="{line}" stroke-width="2"/>
<g font-family="Consolas, monospace">
  <text x="32" y="59" fill="{mint}" font-size="20">YILI-CODE / NTOU</text>
  <text x="25" y="201" fill="{ink}" font-family="Georgia, serif" font-style="italic" font-size="122">YiLi</text>
  <text x="33" y="246" fill="{muted}" font-size="20">BACKEND ENGINEERING</text>
  <text x="351" y="58" fill="{amber}" font-size="20">CRYPTO FLASH · EVENT PATH</text>
  <text x="352" y="345" fill="{muted}" font-size="19">INGEST / FILTER / DELIVER</text>
  <text x="32" y="345" fill="{muted}" font-size="19">SYSTEMS IN MOTION</text>
</g>
<g fill="none" stroke-width="2">
  <path d="M352 156h80l76 38h87l46-20h63l20 20h139M352 194h511M352 232h80l76-38m87 0 46 20h63l20-20m-129 0 46 44h129l52-44" stroke="{line}"/>
  <path d="M352 194h243l46-20h63l20 20h139" stroke="{mint}" stroke-width="3"/>
  <path class="packet" d="M352 194h243l46-20h63l20 20h139" stroke="#fff" stroke-width="8" stroke-linecap="round"/>
</g>
<g fill="{bg}" stroke="{mint}" stroke-width="3">
  <circle cx="433" cy="194" r="18"/><circle cx="595" cy="194" r="18"/><circle cx="779" cy="194" r="18"/>
</g>
<g fill="{mint}"><circle cx="433" cy="194" r="5"/><circle cx="595" cy="194" r="5"/><circle cx="779" cy="194" r="5"/></g>
<g font-family="Consolas, monospace" fill="{ink}" font-size="19" text-anchor="middle">
  <text x="433" y="265">FEEDS</text><text x="595" y="265">QUEUE</text><text x="779" y="265">TELEGRAM</text>
</g>"""
    return svg_document(900, 380, "YiLi · Crypto Flash event path from feeds through a queue to Telegram", body)


CARD_DETAILS = {
    "queue": ("#4DE6C2", "#00715B", "Feeds → queue → delivery"),
    "sources": ("#F5C673", "#82500A", "Official records → rules → reasons"),
    "schedule": ("#9BBEFF", "#244983", "Tasks → deadlines → plan"),
    "graph": ("#E7AAEE", "#813485", "Debt graph → constrained settlement"),
    "recall": ("#F6B299", "#8D472F", "Capture → recall → next review"),
}


def card(project, theme):
    bg, panel, ink, muted, _, line = COLORS[theme]
    dark_accent, light_accent, caption = CARD_DETAILS[project["diagram"]]
    accent = dark_accent if theme == "dark" else light_accent
    sketch = DIAGRAMS[project["diagram"]]
    body = f"""
<defs>
  <pattern id="diagram-grid" width="16" height="16" patternUnits="userSpaceOnUse">
    <path d="M16 0H0V16" fill="none" stroke="{line}" opacity=".55"/>
  </pattern>
</defs>
<rect x="1" y="1" width="898" height="184" rx="14" fill="{bg}" stroke="{line}" stroke-width="2"/>
<path d="M27 28v128" stroke="{accent}" stroke-width="4" stroke-linecap="round"/>
<rect x="619" y="18" width="250" height="150" rx="10" fill="{panel}" stroke="{line}"/>
<rect x="620" y="19" width="248" height="148" rx="10" fill="url(#diagram-grid)"/>
<g transform="translate(657 50) scale(1.75)" fill="{panel}" stroke="{accent}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {sketch}
</g>
<g font-family="Consolas, monospace">
  <text x="53" y="51" fill="{accent}" font-size="20">{escape(project["status"].upper())}</text>
  <text x="50" y="108" fill="{ink}" font-weight="700" font-size="52">{escape(project["name"])}</text>
  <text x="54" y="153" fill="{muted}" font-size="23">{escape(caption)}</text>
</g>
<path d="M831 50l15-15m-11 0h11v11" fill="none" stroke="{accent}" stroke-width="2"/>
"""
    return svg_document(900, 186, f'{project["name"]}: {caption}', body)


def render_readme(projects):
    blocks = [
        picture("hero", "YiLi · Backend systems and product engineering"),
        "# I build reliable backend systems for everyday decisions",
        "I’m a computer science student at National Taiwan Ocean University. I build tools that "
        "turn noisy inputs into timely action. I work on the parts that keep them useful after "
        "launch: persistent state, failure recovery, and reliable delivery.",
        f"[Portfolio]({PORTFOLIO}) · [Contact](mailto:yili.code@gmail.com)",
        "## Selected work",
    ]
    for project in projects:
        name, repo = project["name"], project["repo"]
        url = f"{OWNER}{repo}"
        art = picture(repo.lower(), f"{name} repository")
        blocks.extend([
            f"### [{name}]({url})",
            f'<a href="{url}">\n{art}\n</a>',
            f'**{project["status"]}.** {project["problem"]} {project["mechanism"]}',
            project["evidence"],
        ])
    blocks.extend([
        "## Open source",
        "- [Apache Airflow PR #77554](https://github.com/apache/airflow/pull/77554) · "
        "A UI fix for task instance notes after navigation. Open for review.",
        "- [XERJ Corpus Hub](https://hub.xerj.org/contributors/Yili-code) · Crypto Flash was selected "
        "as a reference implementation and is publicly indexed with attribution.",
        "## Collaboration",
        "I’m open to backend engineering opportunities and early-stage product collaborations. "
        f"[See my portfolio]({PORTFOLIO}) or [get in touch](mailto:yili.code@gmail.com).",
    ])
    return "\n\n".join(blocks) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Generate or verify the profile README and SVGs.")
    parser.add_argument("--check", action="store_true", help="Check committed outputs without changing them.")
    args = parser.parse_args()
    projects = json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8"))
    repos = [project["repo"].lower() for project in projects]
    if len(repos) != len(set(repos)):
        raise SystemExit("Every project must have a unique repository.")
    outputs = {ROOT / "README.md": render_readme(projects)}
    for theme in COLORS:
        assets = ROOT / "assets/systems"
        outputs[assets / f"hero-{theme}.svg"] = hero(theme)
        for project in projects:
            outputs[assets / f'{project["repo"].lower()}-{theme}.svg'] = card(project, theme)

    for path, content in outputs.items():
        if path.suffix == ".svg":
            ET.fromstring(content)
        if args.check:
            if not path.exists() or path.read_bytes() != content.encode("utf-8"):
                raise SystemExit(f"Missing or stale output: {path.relative_to(ROOT)}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content.encode("utf-8"))
    print(f'{"Verified" if args.check else "Generated"} {len(outputs)} outputs.')


if __name__ == "__main__":
    main()
