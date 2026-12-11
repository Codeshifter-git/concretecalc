# concretecalc. build notes

Rebuilt 2026-12-11 in the promptgenerator.pl format language (white base,
ink #111, violet accent #3B00C9, black buttons, floating pill header,
sticky feature cards, editorial rows, black footer) with launch fixes
(privacy/terms/about/contact/404, og:image, freshness, overview cards,
sources, conclusions, SVG diagrams, Hastleize voice).

## How to rebuild (reproducible, in order)

1. `python3 work/build_styles.py` - work/format.css -> styles.css
2. `python3 work/build_site.py` - every page + tool app.js + sitemap + robots
3. `python3 work/make_og.py` - og.png (only when brand changes)

## Where things live

- `work/format.css` - the whole design system + motion CSS. Edit here,
  never styles.css.
- `site.js` - motion/shell JS (reveal, FAQ accordion, sticky-card scale,
  mobile nav, back-to-top, unit converter). Calculator math is NOT here.
- `app.js` (root) - homepage calculator. Untouched by the rebuild.
- `work/build_pages.py` - tool page DATA (PAGES) + tool calculator JS
  template (`render_js`). build_site.py imports both, so tool math and
  content data stay single-sourced. Its old render_html is unused now.
- `work/content/` - page fragments + JSON:
  - home-calculator.html / unit-converter.html / common-pours-table.html
    (extracted verbatim from the old homepage; element IDs are the
    app.js contract, do not rename)
  - guide-<slug>.html body fragments, guides.json metadata
  - page-{privacy,terms,about,contact,404}.html fragments
  - home.json / tools.json copy, guide-schema.json + home-howto.json
    (preserved structured data)
- `work/diagrams.py` - inline SVG diagrams + hero rings.

## Pending owner items

- Contact email: replace CONTACT-EMAIL-PLACEHOLDER in
  work/content/page-contact.html, then re-run build_site.py.
- Analytics: none installed (no token yet). Privacy page already
  discloses planned analytics/AdSense.
- Canonical host still codeshifter-git.github.io/concretecalc until a
  launch domain is chosen (BASE in work/build_site.py).
