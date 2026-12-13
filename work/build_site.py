#!/usr/bin/env python3
"""Generate the whole concretecalc. site (2026-12-11 format rebuild).

Single source of truth for every page:
  index.html, 8 tool pages (+ their app.js via build_pages.render_js),
  guides/index.html + 7 guides, privacy/terms/about/contact, 404.html,
  sitemap.xml, robots.txt.
Content lives in work/content/ (fragments + JSON). Tool data + calculator
JS template are imported from work/build_pages.py so the math is untouched.
Stylesheet: work/build_styles.py (work/format.css -> styles.css).
Run: python3 work/build_site.py
"""
import html
import json
import re
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from build_pages import PAGES, field_html, data_attrs, render_js  # noqa: E402
import diagrams  # noqa: E402

BASE = "https://codeshifter-git.github.io/concretecalc"
UPDATED = "December 13, 2026"
UPDATED_ISO = "2026-12-13"
LASTMOD = "2026-12-13"
CSS_V = "3"

CONTENT = os.path.join(HERE, "content")
HOME = json.load(open(os.path.join(CONTENT, "home.json")))
TOOLS_X = json.load(open(os.path.join(CONTENT, "tools.json")))
GUIDES = json.load(open(os.path.join(CONTENT, "guides.json")))
GUIDE_SCHEMA = json.load(open(os.path.join(CONTENT, "guide-schema.json")))
HOME_HOWTO = json.load(open(os.path.join(CONTENT, "home-howto.json")))

TOOL_ORDER = ["slab", "footing", "sonotube", "stairs", "wall", "curb", "column", "cubic-yard"]
GUIDE_ORDER = ["bags", "cost", "cubic-feet-in-a-yard", "curing-time", "mix-ratio", "thickness", "weight"]
TOOL_BY_SLUG = {p["slug"]: p for p in PAGES}
TOOL_TITLES = {r["slug"]: r["title"] for r in HOME["calculators"]}
GUIDE_TITLES = {r["slug"]: r["title"] for r in HOME["guides_rows"]}

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
           "%3Crect width='32' height='32' rx='8' fill='%23111111'/%3E"
           "%3Ctext x='14' y='21' font-family='monospace' font-size='12' font-weight='700' "
           "text-anchor='middle' fill='%23ffffff'%3Ecc%3C/text%3E"
           "%3Ccircle cx='25' cy='21' r='2.4' fill='%233b00c9'/%3E%3C/svg%3E")


def esc(s):
    return html.escape(str(s), quote=True)


def frag(name):
    with open(os.path.join(CONTENT, name)) as f:
        return f.read().strip()


def ld(obj):
    return ('<script type="application/ld+json">\n'
            + json.dumps(obj, indent=2, ensure_ascii=False) + "\n</script>")


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": f["question"],
                            "acceptedAnswer": {"@type": "Answer", "text": f["answer"]}}
                           for f in faqs]}


def breadcrumb(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": name, "item": url}
                for i, (name, url) in enumerate(items)]}


def head(title, desc, canonical, prefix, schema_blocks, app_js=False):
    og_image = f"{BASE}/og.png"
    scripts = "\n".join(ld(b) for b in schema_blocks)
    app = f'\n<script src="{app_js}" defer></script>' if app_js else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{FAVICON}">
<meta name="description" content="{esc(desc)}">
<title>{esc(title)}</title>
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="concretecalc.">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_image}">
<script>document.documentElement.classList.add("js");</script>
<link rel="preload" href="{prefix}fonts/geist-700-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}fonts/geist-400-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}styles.css?v={CSS_V}">
{scripts}{app}
<script src="{prefix}site.js" defer></script>
</head>"""


def header(prefix):
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <a class="brand" href="{prefix}" aria-label="concretecalc. home">
    <span class="brand-mark" aria-hidden="true">cc</span>
    <span>concretecalc<span class="brand-period">.</span></span>
  </a>
  <nav class="top-nav" aria-label="Main navigation">
    <a href="{prefix}#calculator">Calculator</a>
    <a href="{prefix}slab/">Slab</a>
    <a href="{prefix}cubic-yard/">Cubic yard</a>
    <a href="{prefix}guides/">Guides</a>
    <a href="{prefix}about/">About</a>
  </nav>
  <a class="header-cta" href="{prefix}#calculator">Open calculator <span class="arrow" aria-hidden="true">↗</span></a>
  <button class="nav-toggle" type="button" aria-label="Open menu" aria-expanded="false"><span aria-hidden="true"></span></button>
</header>
<nav class="mobile-nav" aria-label="Mobile navigation">
  <a href="{prefix}#calculator">Calculator</a>
  <a href="{prefix}slab/">Slab calculator</a>
  <a href="{prefix}cubic-yard/">Cubic yard calculator</a>
  <a href="{prefix}guides/">Guides</a>
  <a href="{prefix}about/">About</a>
  <a class="mobile-cta" href="{prefix}#calculator">Open calculator</a>
</nav>"""


def footer(prefix):
    calc_links = "\n".join(
        f'          <li><a href="{prefix}{s}/">{TOOL_TITLES[s]}</a></li>' for s in TOOL_ORDER)
    guide_links = "\n".join(
        f'          <li><a href="{prefix}guides/{s}/">{GUIDE_TITLES[s]}</a></li>' for s in GUIDE_ORDER)
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="{prefix}" aria-label="concretecalc. home">
          <span class="brand-mark" aria-hidden="true">cc</span>
          <span>concretecalc<span class="brand-period">.</span></span>
        </a>
        <p class="footer-blurb">Free concrete calculator for slabs, footings, columns, walls, and stairs. Cubic yards, bags, weight, and cost, with waste allowance and job totals.</p>
      </div>
      <nav class="footer-col" aria-label="Calculators">
        <div class="footer-heading">Calculators</div>
        <ul>
{calc_links}
        </ul>
      </nav>
      <nav class="footer-col" aria-label="Guides">
        <div class="footer-heading">Guides</div>
        <ul>
{guide_links}
          <li><a href="{prefix}guides/">All guides</a></li>
        </ul>
      </nav>
      <nav class="footer-col" aria-label="Company">
        <div class="footer-heading">Company</div>
        <ul>
          <li><a href="{prefix}about/">About</a></li>
          <li><a href="{prefix}contact/">Contact</a></li>
          <li><a href="{prefix}privacy/">Privacy</a></li>
          <li><a href="{prefix}terms/">Terms</a></li>
        </ul>
      </nav>
    </div>
    <div class="footer-bottom">
      <div class="footer-legal">
        <a href="{prefix}privacy/">Privacy policy</a>
        <a href="{prefix}terms/">Terms of use</a>
      </div>
      <span>© <span id="current-year">2026</span> concretecalc. A product of Hastle.</span>
    </div>
  </div>
</footer>
<button class="back-to-top" type="button" id="back-to-top" aria-label="Back to top"><span aria-hidden="true">↑</span></button>"""


def page(title, desc, canonical, prefix, schema, body, app_js=False):
    return (head(title, desc, canonical, prefix, schema, app_js)
            + "\n<body>\n" + header(prefix)
            + '\n<main id="main">\n' + body + "\n</main>\n"
            + footer(prefix) + "\n</body>\n</html>\n")


def faq_section(faqs, heading_html, sub):
    items = ""
    for i, f in enumerate(faqs):
        open_cls = " open" if i == 0 else ""
        expanded = "true" if i == 0 else "false"
        ans = "".join(f"<p>{esc(c)}</p>" for c in para_chunks(f['answer']))
        items += f"""        <div class="faq-item{open_cls}">
          <button class="faq-q" type="button" aria-expanded="{expanded}">{esc(f['question'])}<span class="plus" aria-hidden="true">+</span></button>
          <div class="faq-a"><div class="faq-a-inner">{ans}</div></div>
        </div>
"""
    return f"""<section class="section" id="faq">
  <div class="container">
    <div class="faq-layout">
      <div class="faq-side" data-reveal>
        <h2>{heading_html}</h2>
        <p>{sub}</p>
      </div>
      <div class="faq-list" data-reveal>
{items}      </div>
    </div>
  </div>
</section>"""


def editorial_rows(rows, prefix, kind, level=3):
    out = ""
    for i, r in enumerate(rows, 1):
        if kind == "tool":
            href = f"{prefix}{r['slug']}/"
        else:
            href = f"{prefix}guides/{r['slug']}/"
        out += f"""      <a class="editorial-row" href="{href}" data-reveal>
        <span class="editorial-num">{i:02d}</span>
        <span class="editorial-main">
          <h{level}>{esc(r['title'])}</h{level}>
          <span class="editorial-desc"><p>{esc(r['description'])}</p></span>
        </span>
        <span class="editorial-arrow" aria-hidden="true">↗</span>
      </a>
"""
    return f'    <div class="editorial-list">\n{out}    </div>'


def split_sentences(text):
    """Split plain text into sentences, keeping decimals intact."""
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'])", text) if x.strip()]


def para_chunks(text, limit=55):
    """Group sentences into paragraphs of at most `limit` words."""
    chunks, cur = [], []
    for sent in split_sentences(text):
        if cur and len(" ".join(cur + [sent]).split()) > limit:
            chunks.append(" ".join(cur))
            cur = [sent]
        else:
            cur.append(sent)
    if cur:
        chunks.append(" ".join(cur))
    return chunks


def split_long_paragraphs(html_text, limit=55):
    """Split any <p> over the word limit at a sentence boundary.

    Words are never changed, only the break moves. Paragraphs that carry
    links or bolding split only where the break falls outside a tag.
    """
    def fix(m):
        attrs, inner = m.group(1), m.group(2)
        plain = re.sub(r"<[^>]+>", " ", inner)
        if len(plain.split()) <= limit:
            return m.group(0)
        # candidate breaks: sentence end followed by space + capital,
        # with balanced tags on both sides
        best = None
        for b in re.finditer(r"(?<=[.!?])\s+(?=(?:<[^>]+>)?[A-Z0-9\"'])", inner):
            left, right = inner[:b.start()], inner[b.end():]
            if left.count("<") != left.count(">") or right.count("<") != right.count(">"):
                continue
            for tag in ("strong", "a", "em"):
                if left.count(f"<{tag}") != left.count(f"</{tag}>"):
                    break
            else:
                lw = len(re.sub(r"<[^>]+>", " ", left).split())
                rw = len(re.sub(r"<[^>]+>", " ", right).split())
                score = abs(lw - rw)
                if best is None or score < best[0]:
                    best = (score, left.strip(), right.strip())
        if best is None:
            return m.group(0)
        return f"<p{attrs}>{best[1]}</p>\n<p{attrs}>{best[2]}</p>"
    prev = None
    while prev != html_text:
        prev = html_text
        html_text = re.sub(r"<p([^>]*)>(.*?)</p>", fix, html_text, flags=re.S)
    return html_text


def overview_card(text):
    paras = "\n      ".join(f"<p>{esc(c)}</p>" for c in para_chunks(text))
    return f"""<div class="overview-card" data-reveal>
      <div class="ov-label">Overview</div>
      {paras}
    </div>"""


def conclusion_block(text, heading="The short version"):
    paras = "\n      ".join(f"<p>{esc(c)}</p>" for c in para_chunks(text))
    return f"""<div class="conclusion" data-reveal>
      <h2>{heading}</h2>
      {paras}
    </div>"""


def sources_block(sources):
    if not sources:
        return ""
    items = ""
    for s in sources:
        if isinstance(s, dict):
            name = esc(s['name'])
            if s.get('url'):
                name = f'<a href="{esc(s["url"])}" rel="noopener" target="_blank"><strong>{name}</strong></a>'
            else:
                name = f"<strong>{name}</strong>"
            items += f"        <li>{name} - {esc(s['note'])}</li>\n"
        else:
            items += f"        <li>{esc(s)}</li>\n"
    return f"""<div class="sources" data-reveal>
      <h2>Sources</h2>
      <ul>
{items}      </ul>
    </div>"""


def ad_slot():
    return """<!-- Ad slot placeholder - reserved for future AdSense, hidden until real ads. -->
    <div class="ad-slot" aria-hidden="true"><span>Advertisement</span></div>"""


def cta_band(prefix):
    return f"""<section class="cta-band">
  <div class="container cta-inner" data-reveal>
    <h2>Measure twice. <span class="accent">Pour once.</span></h2>
    <a class="btn btn-black" href="{prefix}#calculator">Open the calculator <span class="arrow" aria-hidden="true">→</span></a>
  </div>
</section>"""


def diagram_figure(svg, caption):
    return f"""<figure class="diagram" data-reveal>
      {svg}
      <figcaption>{esc(caption)}</figcaption>
    </figure>"""


# ---------------------------------------------------------------- homepage

def mockup(kind):
    bar = ('<div class="mockup-bar"><span class="dot"></span><span class="dot"></span>'
           '<span class="dot"></span><span class="mockup-url">concretecalc.</span></div>')
    if kind == 0:
        body = """<div class="mock-tabs"><span class="on">Slab</span><span>Footing</span><span>Column</span><span>Wall</span></div>
          <div class="mock-fields">
            <div class="mock-field"><label>Length</label><div class="mock-input">10 <small>ft</small></div></div>
            <div class="mock-field"><label>Width</label><div class="mock-input">10 <small>ft</small></div></div>
            <div class="mock-field"><label>Thickness</label><div class="mock-input">4 <small>in</small></div></div>
          </div>
          <div class="mock-result"><div class="lbl">TO ORDER</div><div class="val">1.36 yd³</div></div>"""
    elif kind == 1:
        body = """<div class="mock-result"><div class="lbl">TO ORDER</div><div class="val">1.36 yd³</div>
          <div class="mock-rows">
            <div class="result-row"><span>80 lb bags</span><span>62 bags</span></div>
            <div class="result-row"><span>Weight</span><span>5,500 lb</span></div>
            <div class="result-row"><span>Ready-mix cost</span><span>$245</span></div>
            <div class="result-row"><span>Bag cost (80 lb)</span><span>$341</span></div>
          </div></div>"""
    else:
        body = """<div class="mock-pour"><span>Patio slab 10×10 ft</span><span>1.36 yd³</span></div>
          <div class="mock-pour"><span>Footing run 40 ft</span><span>2.44 yd³</span></div>
          <div class="mock-pour"><span>Post holes × 6</span><span>0.77 yd³</span></div>
          <div class="mock-total"><span class="lbl">Job total</span><span class="val">4.57 yd³</span></div>"""
    return f'<div class="mockup">{bar}<div class="mockup-body">{body}</div></div>'


def build_home():
    prefix = "./"
    calc = frag("home-calculator.html")
    # split toolbar out of fragment into card head
    stats = "".join(
        f"""      <div class="stat-cell" data-reveal>
        <div class="stat-num">{esc(s['number'])}</div>
        <div class="stat-label">{esc(s['label'])}</div>
      </div>
""" for s in HOME["stats"])
    features = ""
    for i, f in enumerate(HOME["features"]):
        mirror = " feature-card--mirror" if i == 1 else ""
        features += f"""      <article class="feature-card{mirror}">
        <div class="feature-text">
          <div class="ghost-num" aria-hidden="true">{esc(f['ghost'])}</div>
          <h3>{esc(f['title'])}</h3>
          {"".join(f"<p>{esc(c)}</p>" for c in para_chunks(f['body']))}
          <a class="text-link" href="{esc(f['link_href'])}">{esc(f['link_text'])} <span class="arrow" aria-hidden="true">→</span></a>
        </div>
        <div class="feature-visual">{mockup(i)}</div>
      </article>
"""
    steps = ""
    for i, s in enumerate(HOME_HOWTO["step"], 1):
        steps += f"""        <article class="guide-step" data-reveal>
          <span class="step-number">{i:02d}</span>
          <div><h3>{esc(s['name'])}</h3><p>{esc(s['text'])}</p></div>
        </article>
"""
    body = f"""<section class="hero-home">
  <div class="container hero-grid">
    <div class="hero-copy">
      <h1>Concrete Calculator.<span class="accent-line">How much do you need?</span></h1>
      <p class="hero-sub">{esc(HOME['hero_sub'])}</p>
      <div class="hero-actions">
        <a class="btn btn-black" href="#calculator">Calculate concrete <span class="arrow" aria-hidden="true">→</span></a>
        <a class="btn btn-outline" href="#how-it-works">How it works</a>
      </div>
      <ul class="trust-row">
        <li><span class="check" aria-hidden="true">✓</span> Free</li>
        <li><span class="check" aria-hidden="true">✓</span> No sign-up</li>
        <li><span class="check" aria-hidden="true">✓</span> Yards + bags + cost</li>
      </ul>
      <p class="freshness">Updated: <time datetime="{UPDATED_ISO}">{UPDATED}</time></p>
    </div>
    <div class="hero-visual">
      <div class="rings">{diagrams.rings_svg()}</div>
      <div class="calc-card" id="calculator">
        <div class="calc-card-body">
{calc}
        </div>
      </div>
    </div>
  </div>
</section>

<div class="stats-strip">
  <div class="container stats-grid">
{stats}  </div>
</div>

<section class="section">
  <div class="container">
    {overview_card(HOME['overview'])}
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="section-head" data-reveal>
      <h2>One tool. <span class="accent">Every pour.</span></h2>
      <p class="section-sub">Type the size, get the order. Yards for the truck, bags for the store run, and one job total when the project has more than one pour.</p>
    </div>
    <div class="feature-stack">
{features}    </div>
  </div>
</section>

<section class="section section--mint" id="all-calculators">
  <div class="container">
    <div class="section-head" data-reveal>
      <h2>One page <span class="accent">per pour.</span></h2>
      <p class="section-sub">Each calculator is built for one shape, with its own worked example, reference table, and common sizes.</p>
    </div>
{editorial_rows(HOME['calculators'], prefix, 'tool')}
  </div>
</section>

<section class="section" id="common-pours">
  <div class="container">
    <div class="section-head" data-reveal>
      <h2>How much concrete <span class="accent">do I need?</span></h2>
      <p class="section-sub">Common pours, net volume before waste. Tap a row and the calculator fills in with that size.</p>
    </div>
    <div class="table-wrap" data-reveal>
{frag('common-pours-table.html')}
    </div>
    {diagram_figure(diagrams.slab_diagram(), 'A 10 by 10 foot slab at 4 inches thick is 33.33 cubic feet, or 1.23 cubic yards before waste.')}
    {diagram_figure(diagrams.bag_yield_chart(), 'Bag yields: 45 eighty-pound bags fill one cubic yard.')}
  </div>
</section>

<section class="section" id="unit-converter" style="padding-top:0">
  <div class="container">
    <div class="section-head" data-reveal>
      <h2>Quick <span class="accent">unit converter.</span></h2>
      <p class="section-sub">Feet to metres, cubic feet to cubic yards, pounds to kilograms. Type a number and it converts at once.</p>
    </div>
    <div data-reveal>
{frag('unit-converter.html')}
    </div>
  </div>
</section>

<section class="section section--mint" id="how-it-works">
  <div class="container">
    <div class="section-head" data-reveal>
      <h2>How to calculate concrete: <span class="accent">five steps, no guesswork.</span></h2>
      <p class="section-sub">Every shape is the same idea. Measure it, turn it into cubic feet, divide by 27, add waste.</p>
    </div>
    <div class="guide-steps">
{steps}    </div>
    {conclusion_block(HOME['conclusion'])}
  </div>
</section>

<section class="section" id="guides">
  <div class="container">
    <div class="section-head" data-reveal>
      <h2>Read first, <span class="accent">then pour.</span></h2>
      <p class="section-sub">Short guides with real numbers: bags, cost, thickness, curing, mix ratios, and weight.</p>
    </div>
{editorial_rows(HOME['guides_rows'], prefix, 'guide')}
  </div>
</section>

{ad_slot()}

{faq_section(HOME['faqs'], 'Questions <span class="accent">people ask.</span>', 'The short answers, with the numbers. Everything here is worked out in full in the guides.')}

{cta_band(prefix)}"""
    schema = [
        {"@context": "https://schema.org", "@type": "WebApplication",
         "name": "Concrete Calculator", "applicationCategory": "UtilitiesApplication",
         "operatingSystem": "Any", "inLanguage": "en",
         "description": "Free concrete calculator for slabs, footings, columns, walls, stairs, curbs, pads, and monolithic slabs. Cubic yards, bags, weight, and cost."},
        faq_ld(HOME["faqs"]),
        breadcrumb([("Home", BASE + "/")]),
        HOME_HOWTO,
    ]
    return page(
        "Concrete Calculator – Yards, Bags & Cost | concretecalc.",
        "Free concrete calculator for slabs, footings, columns, walls, and stairs. Cubic yards, bags, weight, and cost, with waste allowance and job totals.",
        BASE + "/", prefix, schema, body, app_js="./app.js")


# ---------------------------------------------------------------- tool pages

def tool_calculator(p):
    slug = p["slug"]
    has_waste = not p.get("no_waste")
    if slug == "column":
        rect = "".join(field_html(f, slug) for f in p["fields"] if f.get("shape") == "rect")
        rnd = "".join(field_html(f, slug) for f in p["fields"] if f.get("shape") == "round")
        common = "".join(field_html(f, slug) for f in p["fields"] if not f.get("shape"))
        fields_html = f"""<span class="target-label" id="shape-label">Column shape</span>
              <div class="shape-tabs" role="group" aria-labelledby="shape-label" id="shape-tabs">
                <button type="button" class="shape-tab" id="shape-rect" data-shape="rect" aria-pressed="true">Rectangular</button>
                <button type="button" class="shape-tab" id="shape-round" data-shape="round" aria-pressed="false">Round</button>
              </div>
              <div class="input-grid shape-fields is-active" id="fields-rect">
                {rect}
              </div>
              <div class="input-grid shape-fields" id="fields-round">
                {rnd}
              </div>
              <div class="input-grid" style="margin-top:14px">
                {common}
              </div>"""
    else:
        fields_html = '<div class="input-grid">\n' + "".join(
            field_html(f, slug) for f in p["fields"]) + "\n              </div>"
    cost_html = """<div class="cost-grid">
                <div class="field">
                  <label for="price-yard">Price per cubic yard (optional)</label>
                  <div class="input-with-unit">
                    <input id="price-yard" name="priceYard" type="number" min="0" step="any" placeholder="e.g. 150" inputmode="decimal">
                    <span aria-hidden="true">$ / yd³</span>
                  </div>
                </div>
                <div class="field">
                  <label for="price-bag">Price per bag (optional)</label>
                  <div class="input-with-unit">
                    <input id="price-bag" name="priceBag" type="number" min="0" step="any" placeholder="e.g. 6" inputmode="decimal">
                    <span aria-hidden="true">$ / bag</span>
                  </div>
                </div>
              </div>"""
    if has_waste:
        options_html = f"""<div class="calc-options">
                <div class="field">
                  <label for="waste-slider">Waste allowance: <span class="waste-value" id="waste-value">10%</span></label>
                  <div class="waste-row">
                    <input type="range" id="waste-slider" min="0" max="15" step="1" value="10" aria-label="Waste allowance in percent">
                  </div>
                  <small class="field-hint">5–10% for a clean job, 10–15% for rough ground.</small>
                </div>
                <div class="field">
                  <label id="density-label">Concrete density</label>
                  <div class="density-segmented" role="group" aria-labelledby="density-label" id="density-segmented">
                    <button type="button" data-density="150" aria-pressed="true">Standard · 150</button>
                    <button type="button" data-density="156" aria-pressed="false">Reinforced · 156</button>
                    <button type="button" data-density="110" aria-pressed="false">Lightweight · 110</button>
                  </div>
                  <small class="field-hint">Pounds per cubic foot. Only changes the weight.</small>
                </div>
              </div>
              {cost_html}"""
    else:
        options_html = cost_html
    presets_html = "".join(
        f'<button type="button" class="preset-chip" {data_attrs(d)}>{label}</button>'
        for label, d in p["presets"])
    return f"""<div class="calc-card" id="calculator">
        <div class="calc-card-head">
          <span class="live-indicator"><span></span> Ready. Type a number</span>
          <button class="reset-button" type="button" id="reset-button">Reset <span aria-hidden="true">↺</span></button>
        </div>
        <div class="calc-card-body">
          <form id="{slug}-form" novalidate>
              {fields_html}
              {options_html}
              <p class="form-error" id="form-error" role="alert" hidden></p>
              <button class="calculate-button" type="submit">Calculate <span aria-hidden="true">↗</span></button>
              <p class="live-hint">No need to press the button: the answer updates as you type.</p>
          </form>
          <div class="result-panel" id="result-panel" aria-live="polite" aria-atomic="true">
            <div class="result-topline"><span>YOUR RESULT</span><span class="result-check" aria-hidden="true">✓</span></div>
            <div class="result-value" id="result-value">—</div>
            <p class="result-context" id="result-context"></p>
            <p class="result-also" id="result-also"></p>
            <div class="result-rows" id="result-rows"></div>
            <div class="result-meta"><span id="result-formula"></span><div class="result-actions"><button type="button" id="copy-button">Copy result <span aria-hidden="true">⧉</span></button></div></div>
            <div class="preset-chips" role="group" aria-label="Common sizes">
              <span class="preset-label">Common sizes:</span>
              {presets_html}
            </div>
          </div>
          <noscript><p class="form-error">This page needs JavaScript to calculate. {esc(p['geo'])}</p></noscript>
        </div>
      </div>"""


def build_tool(p):
    slug = p["slug"]
    prefix = "../"
    x = TOOLS_X[slug]
    name = p["title"].replace(" | concretecalc.", "")
    canonical = f"{BASE}/{slug}/"
    examples_html = "".join(
        f'<button type="button" class="example-card" {data_attrs(d)}>'
        f'<span class="example-symbol" aria-hidden="true">{sym}</span>'
        f'<span class="example-text"><span class="example-title">{t}</span>'
        f'<span class="example-sub">{s}</span></span>'
        f'<span class="example-arrow" aria-hidden="true">↗</span></button>'
        for sym, t, s, d in p["examples"])
    steps_html = "".join(
        f'<article class="guide-step" data-reveal><span class="step-number">{i:02d}</span>'
        f'<div><h3>{t}</h3><p>{txt}</p><span class="step-equation">{eq}</span></div></article>'
        for i, (t, txt, eq) in enumerate(p["steps"], 1))
    practice_faqs = [{"question": q, "answer": f"{txt} {sol}"} for q, txt, sol in p["practice"]]
    # practice answers contain HTML (<strong>Solution:</strong>) - render raw
    practice_items = ""
    for i, (q, txt, sol) in enumerate(p["practice"]):
        practice_items += f"""        <div class="faq-item">
          <button class="faq-q" type="button" aria-expanded="false">{esc(q)}<span class="plus" aria-hidden="true">+</span></button>
          <div class="faq-a"><div class="faq-a-inner"><p>{esc(txt)}</p><p>{sol}</p></div></div>
        </div>
"""
    formula_html = "".join(f"<strong>{esc(f)}</strong>" for f in p["formula_card"])
    related_rows = [r for r in HOME["calculators"] if r["slug"] != slug]
    guide_links = "".join(
        f'<p><a class="text-link" href="../guides/{g}/">{esc(GUIDE_TITLES[g])} '
        f'<span class="arrow" aria-hidden="true">→</span></a></p>' for g in x["related_guides"])
    h1_accent = p["h1_main"].rstrip(".")
    body = f"""<section class="page-hero">
  <div class="container">
    <div class="rings">{diagrams.rings_svg()}</div>
    <h1>{esc(h1_accent)}<span class="accent">.</span></h1>
    <p class="direct-answer">{esc(x['scenario_opener'])}</p>
    <p class="direct-answer"><strong>{esc(p['geo'])}</strong></p>
    <p class="freshness">Updated: <time datetime="{UPDATED_ISO}">{UPDATED}</time> · By the <a href="../about/">concretecalc team</a></p>
  </div>
</section>

<section class="section" style="padding-top:24px">
  <div class="container tool-layout">
    <div>
      {tool_calculator(p)}
      {ad_slot()}
      <div style="margin-top:48px">{overview_card(x['overview'])}</div>
      {diagram_figure(diagrams.TOOL_DIAGRAMS[slug](), x['diagram_caption'])}
      {diagram_figure(diagrams.bag_yield_chart(), 'Bag yields: 45 eighty-pound bags fill one cubic yard.')}
    </div>
    <aside class="tool-side">
      <div class="side-card" data-reveal>
        <div class="side-label">{esc(p['aside_num'])}</div>
        <div class="side-title">{esc(p['aside_title'])}</div>
        <p>{esc(p['aside_text'])}</p>
        <a class="text-link" href="#guide">How it works <span class="arrow" aria-hidden="true">→</span></a>
      </div>
      <div class="side-card" data-reveal>
        <div class="side-label">Read next</div>
        {guide_links}
      </div>
    </aside>
  </div>
</section>

<section class="section" id="examples" style="padding-top:0">
  <div class="container">
    <div class="section-head" data-reveal>
      <h2>Three sizes <span class="accent">to try.</span></h2>
      <p class="section-sub">Tap one and the calculator fills itself in.</p>
    </div>
    <div class="example-strip" data-reveal>
      {examples_html}
    </div>
  </div>
</section>

<section class="section section--mint" id="table">
  <div class="container">
    <div class="section-head" data-reveal>
      <h2>{esc(p['table_title'])}</h2>
      <p class="section-sub">{esc(p['table_intro'])}</p>
    </div>
    <div class="table-wrap" data-reveal>
      {p['table_html']}
    </div>
  </div>
</section>

<section class="section" id="guide">
  <div class="container">
    <div class="section-head" data-reveal>
      <h2>How the {esc(p['keyword'])} <span class="accent">works.</span></h2>
      <p class="section-sub">{esc(p['guide_intro'])}</p>
      <div class="formula-card"><span>The formulas you need</span>{formula_html}<small>{esc(p['formula_note'])}</small></div>
    </div>
    <div class="guide-steps">
      {steps_html}
    </div>
    {conclusion_block(x['conclusion'])}
    {sources_block(x['sources'])}
  </div>
</section>

<section class="section" id="practice" style="padding-top:0">
  <div class="container">
    <div class="faq-layout">
      <div class="faq-side" data-reveal>
        <h2>Two tasks <span class="accent">to try.</span></h2>
        <p>Work them out by hand first, then open the solution and check yourself.</p>
      </div>
      <div class="faq-list" data-reveal>
{practice_items}      </div>
    </div>
  </div>
</section>

{faq_section([{'question': q, 'answer': a} for q, a in p['faqs']],
             'Questions <span class="accent">people ask.</span>',
             'Short answers with the numbers, for this exact pour.')}

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="section-head" data-reveal>
      <h2>More concrete <span class="accent">calculators.</span></h2>
      <p class="section-sub">A different shape, the same honest math.</p>
    </div>
{editorial_rows(related_rows, prefix, 'tool')}
  </div>
</section>

{cta_band(prefix)}"""
    schema = [
        {"@context": "https://schema.org", "@type": "WebApplication", "name": name,
         "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
         "inLanguage": "en", "description": p["desc"]},
        faq_ld([{"question": q, "answer": a} for q, a in p["faqs"]]),
        breadcrumb([("Home", BASE + "/"), (name, canonical)]),
        {"@context": "https://schema.org", "@type": "HowTo", "name": name,
         "step": [{"@type": "HowToStep", "name": t, "text": f"{txt} {eq}"}
                  for t, txt, eq in p["steps"]]},
    ]
    return page(p["title"], p["desc"], canonical, prefix, schema, body, app_js="app.js")


# ---------------------------------------------------------------- guides

def build_guides_index():
    prefix = "../"
    body = f"""<section class="page-hero">
  <div class="container">
    <div class="rings">{diagrams.rings_svg()}</div>
    <h1>Concrete guides<span class="accent">.</span></h1>
    <p class="direct-answer">Say you're not sure how many bags to buy, how thick to pour, or when you can drive on it. Start here. <strong>Seven short guides with real numbers, no jargon.</strong></p>
    <p class="freshness">Updated: <time datetime="{UPDATED_ISO}">{UPDATED}</time></p>
  </div>
</section>

<section class="section" style="padding-top:24px">
  <div class="container">
{editorial_rows(HOME['guides_rows'], prefix, 'guide', level=2)}
    {ad_slot()}
    <div style="margin-top:64px">{overview_card('Say you are about to pour a patio and you are stuck on one question. How many bags? How thick? What will the truck cost? Each guide answers one of those, with real numbers worked in front of you. Read the one you need, then run your size through the calculator.')}</div>
  </div>
</section>

{cta_band(prefix)}"""
    schema = [breadcrumb([("Home", BASE + "/"), ("Guides", BASE + "/guides/")])]
    return page("Concrete Guides – Bags, Cost, Curing | concretecalc.",
                "Short concrete guides with real numbers: bags per yard, cost, slab thickness, curing time, mix ratios, and weight.",
                BASE + "/guides/", prefix, schema, body)


def build_guide(slug):
    prefix = "../../"
    g = GUIDES[slug]
    canonical = f"{BASE}/guides/{slug}/"
    h1 = g["h1"]
    accent = g["h1_accent"]
    if accent in h1:
        h1_html = esc(h1).replace(esc(accent), f'<span class="accent">{esc(accent)}</span>', 1)
    else:
        h1_html = esc(h1)
    body_html = split_long_paragraphs(frag(f"guide-{slug}.html"))
    import re as _re0
    body_html = _re0.sub(r"(<table.*?</table>)", r'<div class="table-wrap">\1</div>',
                         body_html, flags=_re0.S)
    # insert first diagram after first h2 section intro: after 2nd </p> following first </h2>
    d1, d2 = diagrams.GUIDE_DIAGRAMS[slug]
    captions = {
        "bags": ("Bag yields by size, and how many bags fill one cubic yard.",
                 "A 10 by 10 foot slab at 4 inches needs 56 eighty-pound bags, 62 with waste."),
        "cost": ("Bags against the truck: the crossover sits near one cubic yard.",
                 "45 eighty-pound bags make a yard, which is why bag cost adds up fast."),
        "cubic-feet-in-a-yard": ("One cubic yard is a cube 3 feet on every side: 27 cubic feet.",
                                 "Coverage per yard falls as thickness rises: 81 sq ft at 4 inches."),
        "curing-time": ("Walk in 24 to 48 hours, drive in 7 days, full strength at 28 days.",
                        "The slab you cure well is the slab that lasts."),
        "mix-ratio": ("Cement, sand, and aggregate shares for the three common ratios.",
                      "Bagged mix skips the ratio math: 45 eighty-pound bags per yard."),
        "thickness": ("One yard covers 81 square feet at 4 inches, 54 at 6 inches.",
                      "Thickness decides yardage more than length or width do."),
        "weight": ("150 pounds per cubic foot, 4,050 pounds per cubic yard.",
                   "One yard is a 3-foot cube of about two tons."),
    }
    cap1, cap2 = captions[slug]
    fig1 = diagram_figure(d1(), cap1)
    fig2 = diagram_figure(d2(), cap2)
    # place fig1 after the first </h2>...<p>...</p> block, fig2 before conclusion
    import re as _re
    m = _re.search(r"(</h2>\s*(?:<p>.*?</p>\s*){1,2})", body_html, _re.S)
    if m:
        body_html = body_html[:m.end()] + "\n" + fig1 + "\n" + body_html[m.end():]
    else:
        body_html = fig1 + "\n" + body_html
    tool_rows = [r for r in HOME["calculators"] if r["slug"] in g["related_tools"]]
    guide_rows = [r for r in HOME["guides_rows"] if r["slug"] in g["related_guides"]]
    body = f"""<section class="page-hero">
  <div class="container">
    <div class="rings">{diagrams.rings_svg()}</div>
    <h1>{h1_html}</h1>
    <p class="direct-answer"><strong>{esc(g['intro_direct'])}</strong></p>
    <p class="freshness">Updated: <time datetime="{UPDATED_ISO}">{UPDATED}</time> · By the <a href="../../about/">concretecalc team</a></p>
  </div>
</section>

<section class="section" style="padding-top:24px">
  <div class="container">
    {overview_card(g['overview'])}
    {ad_slot()}
    <article class="prose" style="margin-top:64px">
{body_html}
    {fig2}
    </article>
    {conclusion_block(g['conclusion'])}
    {sources_block(g['sources'])}
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="section-head" data-reveal>
      <h2>Run your <span class="accent">own numbers.</span></h2>
      <p class="section-sub">The calculators that pair with this guide.</p>
    </div>
{editorial_rows(tool_rows, prefix, 'tool')}
    <div class="section-head" data-reveal style="margin-top:80px">
      <h2>Keep <span class="accent">reading.</span></h2>
    </div>
{editorial_rows(guide_rows, prefix, 'guide')}
  </div>
</section>

{faq_section(g['faqs'], 'Questions <span class="accent">people ask.</span>',
             'The short answers. The full working is in the guide above.')}

{cta_band(prefix)}"""
    schema = GUIDE_SCHEMA[slug] + [
        faq_ld(g["faqs"]),
        breadcrumb([("Home", BASE + "/"), ("Guides", BASE + "/guides/"),
                    (g["title"].replace(" | concretecalc.", ""), canonical)]),
    ]
    return page(g["title"], g["description"], canonical, prefix, schema, body)


# ---------------------------------------------------------------- legal etc.

LEGAL = {
    "privacy": ("Privacy Policy | concretecalc.",
                "How concretecalc. handles your data: calculations run in your browser, no accounts, no tracking cookies today.",
                "Privacy policy", "policy"),
    "terms": ("Terms of Use | concretecalc.",
              "Terms for using the free concretecalc. calculators: estimates only, verify before you order.",
              "Terms of use", "terms"),
    "about": ("About concretecalc. | Free Concrete Calculators",
              "What concretecalc. is, how the calculations work, and who makes it. A product of Hastle.",
              "About concretecalc", "about"),
    "contact": ("Contact | concretecalc.",
                "Get in touch about the concrete calculators: corrections, questions, and suggestions.",
                "Contact", "contact"),
}


def build_legal(slug):
    prefix = "../"
    title, desc, h1, _ = LEGAL[slug]
    canonical = f"{BASE}/{slug}/"
    fragment = split_long_paragraphs(frag(f"page-{slug}.html"))
    body = f"""<section class="page-hero">
  <div class="container">
    <div class="rings">{diagrams.rings_svg()}</div>
    <h1>{esc(h1)}<span class="accent">.</span></h1>
    <p class="freshness">Updated: <time datetime="{UPDATED_ISO}">{UPDATED}</time></p>
  </div>
</section>

<section class="section" style="padding-top:24px">
  <div class="container">
    <article class="prose">
{fragment}
    </article>
  </div>
</section>

{cta_band(prefix)}"""
    schema = [breadcrumb([("Home", BASE + "/"), (h1, canonical)])]
    return page(title, desc, canonical, prefix, schema, body)


def build_404():
    prefix = "/concretecalc/"
    fragment = split_long_paragraphs(frag("page-404.html"))
    body = f"""<section class="page-hero">
  <div class="container">
    <div class="rings">{diagrams.rings_svg()}</div>
    <h1>This page <span class="accent">did not set.</span></h1>
    <p class="direct-answer">The page you asked for is not here. <strong>The calculator is, though.</strong></p>
  </div>
</section>

<section class="section" style="padding-top:24px">
  <div class="container">
    <article class="prose">
{fragment}
    </article>
    <div class="hero-actions" style="margin-top:40px">
      <a class="btn btn-black" href="/concretecalc/#calculator">Open the calculator <span class="arrow" aria-hidden="true">→</span></a>
      <a class="btn btn-outline" href="/concretecalc/guides/">Read the guides</a>
    </div>
  </div>
</section>"""
    return page("Page Not Found | concretecalc.",
                "That page is not here. Head back to the free concrete calculator.",
                BASE + "/404.html", prefix, [], body)


# ---------------------------------------------------------------- sitemap

def build_sitemap():
    urls = [(BASE + "/", "1.0")]
    urls += [(f"{BASE}/{s}/", "0.9") for s in TOOL_ORDER]
    urls += [(BASE + "/guides/", "0.8")]
    urls += [(f"{BASE}/guides/{s}/", "0.8") for s in GUIDE_ORDER]
    urls += [(f"{BASE}/{s}/", "0.4") for s in ("about", "contact", "privacy", "terms")]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, pri in urls:
        out.append(f"  <url><loc>{loc}</loc><lastmod>{LASTMOD}</lastmod>"
                   f"<changefreq>monthly</changefreq><priority>{pri}</priority></url>")
    out.append("</urlset>")
    return "\n".join(out) + "\n"


ROBOTS = f"""User-agent: *
Allow: /

Content-Signal: search=yes, ai-train=no

Sitemap: {BASE}/sitemap.xml
# llms.txt: {BASE}/llms.txt
"""


def write(rel, content):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)
    print("wrote", rel, len(content))


def main():
    write("index.html", build_home())
    for slug in TOOL_ORDER:
        p = TOOL_BY_SLUG[slug]
        write(f"{slug}/index.html", build_tool(p))
        write(f"{slug}/app.js", render_js(p))
    write("guides/index.html", build_guides_index())
    for slug in GUIDE_ORDER:
        write(f"guides/{slug}/index.html", build_guide(slug))
    for slug in LEGAL:
        write(f"{slug}/index.html", build_legal(slug))
    write("404.html", build_404())
    write("sitemap.xml", build_sitemap())
    write("robots.txt", ROBOTS)


if __name__ == "__main__":
    main()
