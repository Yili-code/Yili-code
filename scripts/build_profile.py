from html import escape
from pathlib import Path
import argparse
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OWNER = "https://github.com/Yili-code/"
PORTFOLIO = "https://yili-code.github.io/"
COLORS = {
    "light": ("#f5f5f6", "#ffffff", "#202126", "#51525a", "#9e3443", "#d4d4d9"),
    "dark": ("#101114", "#17191e", "#f3f3f5", "#b9bcc6", "#e77a87", "#333640"),
}

def picture(name, alt, width="100%"):
    return (
        '<picture>\n'
        f'  <source media="(prefers-color-scheme: dark)" srcset="./assets/systems/{name}-dark.svg">\n'
        f'  <img alt="{escape(alt)}" src="./assets/systems/{name}-light.svg" width="{width}">\n'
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
    bg = "#101114" if dark else "#202228"
    ink = "#f3f3f5"
    muted = "#b9bcc6"
    signal = "#e77a87"
    label = "#c9cad0"
    line = "#333640"
    body = f"""
<defs>
  <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
    <path d="M24 0H0V24" fill="none" stroke="{line}" opacity=".38"/>
  </pattern>
  <linearGradient id="field" x2="1" y2="1">
    <stop stop-color="{bg}"/><stop offset="1" stop-color="#202229"/>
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
  <path d="M32 20h52" stroke="{signal}" stroke-width="2"/>
</g>
<rect x="1" y="1" width="898" height="378" rx="14" fill="none" stroke="{line}" stroke-width="2"/>
<g font-family="Consolas, monospace">
  <text x="32" y="59" fill="{signal}" font-size="20">YILI-CODE / NTOU</text>
  <text x="25" y="201" fill="{ink}" font-family="Georgia, serif" font-style="italic" font-size="122">YiLi</text>
  <text x="33" y="246" fill="{muted}" font-size="20">BACKEND ENGINEERING</text>
  <text x="351" y="58" fill="{label}" font-size="20">CRYPTO FLASH · EVENT PATH</text>
  <text x="352" y="345" fill="{muted}" font-size="19">INGEST / FILTER / DELIVER</text>
  <text x="32" y="345" fill="{muted}" font-size="19">SYSTEMS IN MOTION</text>
</g>
<g fill="none" stroke-width="2">
  <path d="M352 156h80l76 38h87l46-20h63l20 20h139M352 194h511M352 232h80l76-38m87 0 46 20h63l20-20m-129 0 46 44h129l52-44" stroke="{line}"/>
  <path d="M352 194h243l46-20h63l20 20h139" stroke="{signal}" stroke-width="3"/>
  <path class="packet" d="M352 194h243l46-20h63l20 20h139" stroke="#fff" stroke-width="8" stroke-linecap="round"/>
</g>
<g fill="{bg}" stroke="{signal}" stroke-width="3">
  <circle cx="433" cy="194" r="18"/><circle cx="595" cy="194" r="18"/><circle cx="779" cy="194" r="18"/>
</g>
<g fill="{signal}"><circle cx="433" cy="194" r="5"/><circle cx="595" cy="194" r="5"/><circle cx="779" cy="194" r="5"/></g>
<g font-family="Consolas, monospace" fill="{ink}" font-size="19" text-anchor="middle">
  <text x="433" y="265">FEEDS</text><text x="595" y="265">QUEUE</text><text x="779" y="265">TELEGRAM</text>
</g>"""
    return svg_document(900, 380, "YiLi · Crypto Flash event path from feeds through a queue to Telegram", body)


CAPTIONS = {
    "queue": "MARKET SIGNAL DELIVERY",
    "sources": "EVIDENCE-BASED MATCHING",
    "schedule": "DEADLINE PLANNING",
    "graph": "CAPACITY-CONSTRAINED SETTLEMENT",
    "recall": "RECALL-GRADED REVIEW",
}


def station(x, y, width, label, detail):
    return f"""
<g transform="translate({x} {y})">
  <rect width="{width}" height="59" rx="5" class="station"/>
  <text x="12" y="23" class="label">{label}</text>
  <text x="12" y="44" class="detail">{detail}</text>
</g>"""


def project_panel(kind):
    if kind == "queue":
        return (
            '<path class="trace" d="M41 139h81l26-25 28 13 23-28 33 12 26-28h56l38 35h95l39-34h180l32 34h132"/>'
            '<path class="aux" d="M41 159h194l23-25h119l22 25h219l43-20h169"/>'
            + station(43, 72, 167, "INPUT", "WebSocket / RSS")
            + station(271, 66, 181, "QUEUE", "bounded buffer")
            + station(489, 75, 166, "FILTER", "event context")
            + station(703, 68, 152, "DELIVERY", "Telegram")
            + '<path class="trace" d="M778 127v39H372v-41"/><text x="492" y="188" class="detail">rate-limit retry</text>'
        )
    if kind == "sources":
        return (
            '<path class="trace" d="M209 80h115l72 32m-187 43h115l72-43m174 0h96"/>'
            + station(44, 51, 165, "OFFICIAL SOURCES", "agency records")
            + station(44, 126, 165, "APPLICANT DATA", "known conditions")
            + station(396, 83, 174, "ELIGIBILITY", "rule evaluation")
            + station(666, 82, 190, "REASON + SOURCE", "traceable result")
            + '<path class="aux" d="M481 142v39h280v-40"/><text x="531" y="204" class="detail">unknown conditions stay explicit</text>'
        )
    if kind == "schedule":
        return """
<g transform="translate(8 23)">
  <text x="21" y="18" class="detail">EXAMPLE · PROJECT REPORT</text>
  <text x="859" y="18" text-anchor="end" fill="currentColor" class="label">PLAN BACK FROM DEADLINE</text>

  <rect x="20" y="34" width="858" height="145" rx="7" class="station"/>
  <path class="aux" d="M20 66h858M20 105h858M20 145h858M178 34v145M410 34v145M642 34v145"/>
  <g class="detail">
    <text x="39" y="55">CALENDAR</text><text x="192" y="55">MON</text>
    <text x="423" y="55">TUE</text><text x="655" y="55">WED</text>
    <text x="39" y="91">Morning</text><text x="39" y="131">Afternoon</text>
    <text x="39" y="168">Evening</text>
  </g>

  <path class="aux" opacity=".5" d="M200 75l19 22m4-22 19 22m4-22 19 22m4-22 19 22m4-22 19 22m4-22 19 22m4-22 19 22m4-22 19 22"/>
  <rect x="199" y="73" width="183" height="25" rx="4" class="station"/>
  <text x="212" y="91" class="detail">Already booked</text>

  <g style="fill:currentColor;fill-opacity:.17;stroke:currentColor;stroke-width:1.4">
    <rect x="195" y="112" width="199" height="27" rx="4"/>
    <rect x="426" y="112" width="199" height="27" rx="4"/>
    <rect x="657" y="73" width="201" height="25" rx="4"/>
  </g>
  <g class="label">
    <text x="208" y="131">01 · Gather sources</text>
    <text x="439" y="131">02 · Write draft</text>
    <text x="670" y="91">03 · Review</text>
  </g>
  <path d="M658 159h202" stroke="currentColor" stroke-width="1.6"/>
  <text x="858" y="173" text-anchor="end" fill="currentColor" font-family="Consolas,monospace" font-weight="700" font-size="15">DUE · 18:00</text>
  <path d="M625 152H400m9-5-9 5 9 5m248-45-25 18m9-3-9 3 3-8" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
</g>"""
    if kind == "graph":
        return (
            '<path class="aux" d="m102 150 106-83 119 83H102m106-83v83"/>'
            '<path class="trace" d="m588 150 106-83 119 83m-119-83v83"/>'
            '<path class="trace" d="M380 110h111m-10-10 10 10-10 10"/>'
            '<g class="nodes"><circle cx="102" cy="150" r="9"/><circle cx="208" cy="67" r="9"/><circle cx="327" cy="150" r="9"/><circle cx="588" cy="150" r="9"/><circle cx="694" cy="67" r="9"/><circle cx="813" cy="150" r="9"/></g>'
            '<text x="97" y="190" class="label">ORIGINAL OBLIGATIONS</text><text x="580" y="190" class="label">SIMPLIFIED PLAN</text>'
        )
    return (
        '<path class="trace" d="M197 151h618m-527 0v-31m130 31v-51m163 51V76m195 75V50"/>'
        '<path class="aux" d="M288 120l130-20 163-24 195-26"/>'
        '<g class="nodes"><circle cx="288" cy="120" r="7"/><circle cx="418" cy="100" r="7"/><circle cx="581" cy="76" r="7"/><circle cx="776" cy="50" r="7"/></g>'
        + station(45, 97, 142, "FLASHCARD", "cue → recall")
        + '<text x="257" y="181" class="detail">first review</text><text x="706" y="181" class="detail">later review</text>'
    )


def card(project, theme):
    bg, panel, ink, muted, accent, line = COLORS[theme]
    kind = project["diagram"]
    color_attr = f' color="{accent}"' if kind == "schedule" else ""
    body = f"""
<defs>
  <pattern id="cells" width="18" height="18" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1" fill="{line}" opacity=".78"/>
  </pattern>
</defs>
<style>
  text {{font-family:Consolas,monospace}}
  .trace {{fill:none;stroke:{muted};stroke-width:2;stroke-linecap:round}}
  .aux {{fill:none;stroke:{muted};stroke-opacity:.68;stroke-width:1.25;stroke-dasharray:4 5}}
  .station {{fill:{panel};stroke:{line};stroke-width:1.4}}
  .nodes {{fill:{panel};stroke:{accent};stroke-width:1.4}}
  .label {{fill:{ink};font-size:15px;font-weight:bold}}
  .detail {{fill:{muted};font-size:14px}}
</style>
<rect x="1" y="1" width="898" height="314" rx="13" fill="{bg}" stroke="{line}" stroke-width="2"/>
<path d="M24 22h48" stroke="{accent}" stroke-width="4"/>
<text x="25" y="69" fill="{ink}" font-size="39" font-weight="700">{escape(project["name"])}</text>
<text x="872" y="58" text-anchor="end" fill="{muted}" font-size="17">{escape(project["status"].upper())}</text>
<rect x="24" y="89" width="852" height="188" rx="8" fill="{panel}" stroke="{line}"/>
<rect x="25" y="90" width="850" height="186" rx="7" fill="url(#cells)"/>
<g{color_attr} transform="translate(31 76) scale(.93)">{project_panel(kind)}</g>
<text x="25" y="301" fill="{accent}" font-size="15">{CAPTIONS[kind]}</text>
<text x="873" y="301" text-anchor="end" fill="{muted}" font-size="14">SYSTEM DIAGRAM</text>
"""
    return svg_document(900, 316, f'{project["name"]}: {CAPTIONS[kind].lower()}', body)


def badge(label, symbol):
    return svg_document(
        154, 37, label,
        f'<rect x="1" y="1" width="152" height="35" rx="4" fill="#191a1f" stroke="#454651"/>'
        f'<text x="12" y="24" fill="#e77a87" font-family="Consolas,monospace" font-size="16">{symbol}</text>'
        f'<text x="34" y="24" fill="#f3f3f5" font-family="Consolas,monospace" font-size="16">{label.upper()}</text>',
    )


CONTACTS = (
    ("portfolio", "Portfolio", "↗", PORTFOLIO),
    ("linkedin", "LinkedIn", "in", "https://www.linkedin.com/in/%E5%BC%B5%E5%A3%B9%E7%90%86/"),
    ("email", "Email", "@", "mailto:yili.code@gmail.com"),
)
SNAKE_ROOT = "https://raw.githubusercontent.com/Yili-code/Yili-code/output"


def contact_bar():
    links = "\n".join(
        f'  <a href="{url}"><img alt="{label}" src="./assets/systems/{slug}-badge.svg" width="138"></a>'
        for slug, label, _, url in CONTACTS
    )
    return f'<p align="center">\n{links}\n</p>'


def activity():
    return (
        '<picture>\n'
        f'  <source media="(prefers-color-scheme: dark)" srcset="{SNAKE_ROOT}/snake-dark.svg">\n'
        f'  <img alt="Animated snake tracing public GitHub contributions" src="{SNAKE_ROOT}/snake-light.svg" width="100%">\n'
        '</picture>'
    )


def project_grid(projects):
    rows = []
    for start in range(0, len(projects), 2):
        cards = []
        for project in projects[start:start + 2]:
            name, repo = project["name"], project["repo"]
            art = picture(repo.lower(), f'{name}: {project["problem"]}', width="49%")
            cards.append(f'<a href="{OWNER}{repo}">{art}</a>')
        rows.append("<p>\n" + "\n".join(cards) + "\n</p>")
    return rows


def project_details(project):
    name, repo = project["name"], project["repo"]
    url = f"{OWNER}{repo}"
    path = project["evidence_path"]
    evidence_url = url + (path if path.startswith("#") else f"/{path}")
    return "\n\n".join([
        f'**[{name}]({url})** · {project["status"]}',
        f'{project["problem"]} {project["mechanism"]} {project["details"]}',
        f'**Evidence.** {project["evidence"]} [{project["link_label"]}]({evidence_url})',
    ])


def render_readme(projects):
    overview = (
        "**I build reliable backend systems for everyday decisions.** "
        "I’m a computer science student at National Taiwan Ocean University. I build tools that "
        "turn noisy inputs into timely action. I work on the parts that keep them useful after "
        "launch: persistent state, failure recovery, and reliable delivery."
    )
    details = "\n\n".join(project_details(project) for project in projects)
    blocks = [
        picture("hero", "YiLi · Backend systems and product engineering"),
        contact_bar(),
        overview,
        "---",
        "## Projects",
        *project_grid(projects),
        f"<details>\n<summary>Project descriptions and evidence</summary>\n\n{details}\n\n</details>",
        "## Experience",
        "| Context | Work |\n| :-- | :-- |\n"
        "| **National Taiwan Ocean University** | B.S. studies in Computer Science |\n"
        "| **Independent projects** | Python services, Telegram automation, and applications that handle persistent state and scheduled delivery |\n"
        "| **Team project** | WelfareBridge, an official-source welfare search and eligibility guide |",
        "## Open source",
        "- [Apache Airflow PR #77554](https://github.com/apache/airflow/pull/77554) · "
        "A UI fix for task instance notes after navigation. Open for review.",
        "- [XERJ Corpus Hub](https://hub.xerj.org/contributors/Yili-code) · Crypto Flash was selected "
        "as a reference implementation and is publicly indexed with attribution.",
        "## Toolkit",
        "- **Backend** · Python, FastAPI, asyncio, WebSockets\n"
        "- **Data** · SQLite, Firestore\n"
        "- **Delivery and verification** · Telegram Bot API, Docker, GitHub Actions, pytest",
        "## GitHub activity",
        activity(),
        "[View contributions on GitHub](https://github.com/Yili-code#js-contribution-activity)",
    ]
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

    for slug, label, symbol, _ in CONTACTS:
        outputs[ROOT / f"assets/systems/{slug}-badge.svg"] = badge(label, symbol)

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
