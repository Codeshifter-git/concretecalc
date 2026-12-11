"""Inline SVG diagrams for concretecalc. pages (2026-12-11).

Format language: ink lines, violet accent, lavender fills, mono labels.
Every diagram carries role="img" + aria-label. No external assets.
"""

INK = "#111111"
BODY = "#555555"
LINE = "#e5e7eb"
ACCENT = "#3b00c9"
LAV = "#eef0ff"
MINT = "#f4f7f5"
GREEN = "#16a34a"
MONO = "Geist Mono, monospace"
SANS = "Geist, sans-serif"


def _svg(view_box, label, inner):
    return (f'<svg viewBox="{view_box}" role="img" aria-label="{label}" '
            f'xmlns="http://www.w3.org/2000/svg">{inner}</svg>')


def _dim_h(x1, x2, y, text):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{ACCENT}" stroke-width="1.5"/>'
            f'<line x1="{x1}" y1="{y-5}" x2="{x1}" y2="{y+5}" stroke="{ACCENT}" stroke-width="1.5"/>'
            f'<line x1="{x2}" y1="{y-5}" x2="{x2}" y2="{y+5}" stroke="{ACCENT}" stroke-width="1.5"/>'
            f'<text x="{(x1+x2)/2}" y="{y-9}" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{ACCENT}">{text}</text>')


def _dim_v(x, y1, y2, text):
    return (f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{ACCENT}" stroke-width="1.5"/>'
            f'<line x1="{x-5}" y1="{y1}" x2="{x+5}" y2="{y1}" stroke="{ACCENT}" stroke-width="1.5"/>'
            f'<line x1="{x-5}" y1="{y2}" x2="{x+5}" y2="{y2}" stroke="{ACCENT}" stroke-width="1.5"/>'
            f'<text x="{x+12}" y="{(y1+y2)/2+5}" font-family="{MONO}" font-size="15" fill="{ACCENT}">{text}</text>')


def slab_diagram():
    inner = (
        f'<polygon points="150,120 520,120 610,210 240,210" fill="{LAV}" stroke="{INK}" stroke-width="2"/>'
        f'<polygon points="240,210 610,210 610,244 240,244" fill="#dfe3ff" stroke="{INK}" stroke-width="2"/>'
        f'<polygon points="150,120 240,210 240,244 150,154" fill="#cdd4ff" stroke="{INK}" stroke-width="2"/>'
        + _dim_h(150, 520, 92, "length 10 ft")
        + _dim_v(648, 210, 244, "4 in")
        + f'<text x="428" y="172" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{BODY}">width 10 ft</text>'
        + f'<text x="380" y="292" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="600" fill="{INK}">10 × 10 ft × 4 in = 33.33 ft³ = 1.23 yd³</text>'
    )
    return _svg("0 0 760 320", "Diagram of a 10 by 10 foot concrete slab, 4 inches thick, equal to 1.23 cubic yards", inner)


def footing_diagram():
    inner = (
        f'<rect x="90" y="70" width="580" height="26" fill="{MINT}"/>'
        f'<line x1="90" y1="96" x2="670" y2="96" stroke="{BODY}" stroke-width="1.5" stroke-dasharray="6 5"/>'
        f'<rect x="150" y="96" width="460" height="110" fill="{LAV}" stroke="{INK}" stroke-width="2"/>'
        f'<rect x="330" y="40" width="100" height="56" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        + _dim_h(150, 610, 248, "total length 40 ft")
        + _dim_v(648, 96, 206, "12 in deep")
        + f'<text x="380" y="158" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{BODY}">18 in wide</text>'
        + f'<text x="380" y="292" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="600" fill="{INK}">40 ft × 1.5 ft × 1 ft = 60 ft³ = 2.22 yd³</text>'
    )
    return _svg("0 0 760 320", "Cross-section of a concrete footing 18 inches wide and 12 inches deep under a wall", inner)


def sonotube_diagram():
    inner = (
        f'<ellipse cx="300" cy="80" rx="130" ry="34" fill="{LAV}" stroke="{INK}" stroke-width="2"/>'
        f'<path d="M170 80 L170 250 A130 34 0 0 0 430 250 L430 80" fill="{LAV}" stroke="{INK}" stroke-width="2"/>'
        f'<ellipse cx="300" cy="80" rx="130" ry="34" fill="none" stroke="{INK}" stroke-width="2"/>'
        + _dim_h(170, 430, 44, "diameter 12 in")
        + _dim_v(478, 80, 250, "depth 4 ft")
        + f'<text x="560" y="150" font-family="{MONO}" font-size="15" fill="{BODY}">one post hole</text>'
        + f'<text x="380" y="310" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="600" fill="{INK}">π × 0.5² × 4 ft = 3.14 ft³ per hole</text>'
    )
    return _svg("0 0 760 340", "Diagram of a round sonotube post hole, 12 inches across and 4 feet deep", inner)


def stairs_diagram():
    steps = ""
    x, y = 140, 260
    for i in range(5):
        steps += f'<rect x="{x + i*86}" y="{y - (i+1)*38}" width="86" height="{(i+1)*38}" fill="{LAV}" stroke="{INK}" stroke-width="2"/>'
    inner = (
        steps
        + _dim_v(104, 222, 260, "riser 7 in")
        + _dim_h(140, 226, 292, "tread 11 in")
        + f'<text x="380" y="52" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{BODY}">5 steps, solid down to grade</text>'
        + f'<text x="470" y="292" font-family="{SANS}" font-size="17" font-weight="600" fill="{INK}">each step taller than the last</text>'
    )
    return _svg("0 0 760 330", "Side view of five solid concrete steps, each one riser taller than the one before", inner)


def wall_diagram():
    inner = (
        f'<rect x="130" y="60" width="500" height="200" fill="{LAV}" stroke="{INK}" stroke-width="2"/>'
        f'<rect x="400" y="130" width="90" height="130" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        f'<rect x="190" y="100" width="110" height="80" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        + _dim_h(130, 630, 292, "length 20 ft")
        + _dim_v(668, 60, 260, "8 ft high")
        + f'<text x="445" y="200" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{BODY}">door</text>'
        + f'<text x="245" y="145" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{BODY}">window</text>'
        + f'<text x="380" y="38" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="600" fill="{INK}">wall volume minus openings, 8 in thick</text>'
    )
    return _svg("0 0 760 330", "Diagram of a concrete wall 20 feet long and 8 feet high with a door and window opening subtracted", inner)


def curb_diagram():
    inner = (
        f'<polygon points="180,90 300,90 300,190 470,190 470,224 180,224" fill="{LAV}" stroke="{INK}" stroke-width="2"/>'
        f'<line x1="120" y1="224" x2="660" y2="224" stroke="{BODY}" stroke-width="1.5" stroke-dasharray="6 5"/>'
        + _dim_h(180, 300, 62, "curb 6 in")
        + _dim_v(140, 90, 224, "height")
        + f'<text x="385" y="172" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{BODY}">gutter 18 in wide</text>'
        + f'<text x="380" y="272" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="600" fill="{INK}">curb + gutter, counted per foot of run</text>'
    )
    return _svg("0 0 760 300", "Cross-section of a concrete curb and gutter", inner)


def column_diagram():
    inner = (
        f'<rect x="190" y="70" width="110" height="200" fill="{LAV}" stroke="{INK}" stroke-width="2"/>'
        f'<ellipse cx="480" cy="70" rx="62" ry="18" fill="{LAV}" stroke="{INK}" stroke-width="2"/>'
        f'<path d="M418 70 L418 252 A62 18 0 0 0 542 252 L542 70" fill="{LAV}" stroke="{INK}" stroke-width="2"/>'
        + _dim_h(190, 300, 44, "1 ft")
        + _dim_h(418, 542, 44, "12 in dia")
        + _dim_v(580, 70, 252, "10 ft tall")
        + f'<text x="245" y="300" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{BODY}">square</text>'
        + f'<text x="480" y="300" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{BODY}">round</text>'
    )
    return _svg("0 0 760 330", "Square and round concrete columns, both 10 feet tall", inner)


def cubic_yard_diagram():
    inner = (
        f'<polygon points="230,90 480,90 560,170 310,170" fill="{LAV}" stroke="{INK}" stroke-width="2"/>'
        f'<polygon points="310,170 560,170 560,300 310,300" fill="#dfe3ff" stroke="{INK}" stroke-width="2"/>'
        f'<polygon points="230,90 310,170 310,300 230,220" fill="#cdd4ff" stroke="{INK}" stroke-width="2"/>'
        + _dim_h(230, 480, 62, "3 ft")
        + _dim_v(600, 170, 300, "3 ft")
        + f'<text x="435" y="242" text-anchor="middle" font-family="{SANS}" font-size="26" font-weight="700" fill="{INK}">1 yd³</text>'
        + f'<text x="435" y="272" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{BODY}">27 ft³ · 0.765 m³ · 4,050 lb</text>'
    )
    return _svg("0 0 760 340", "One cubic yard of concrete shown as a cube 3 feet on every side, 27 cubic feet, about 4050 pounds", inner)


def bag_yield_chart():
    rows = [("40 lb", "0.30 ft³", 90, 0.50), ("50 lb", "0.375 ft³", 72, 0.625),
            ("60 lb", "0.45 ft³", 60, 0.75), ("80 lb", "0.60 ft³", 45, 1.0)]
    inner = f'<text x="60" y="36" font-family="{SANS}" font-size="18" font-weight="600" fill="{INK}">What one bag fills, and bags per cubic yard</text>'
    y = 64
    for label, yld, per, frac in rows:
        w = 400 * frac
        inner += (f'<text x="60" y="{y+22}" font-family="{MONO}" font-size="15" fill="{BODY}">{label}</text>'
                  f'<rect x="140" y="{y}" width="{w}" height="30" rx="8" fill="{ACCENT if label=="80 lb" else LAV}" stroke="{ACCENT}" stroke-width="1.5"/>'
                  f'<text x="{150+w}" y="{y+21}" font-family="{MONO}" font-size="15" fill="{INK}">{yld} · {per} bags/yd³</text>')
        y += 52
    return _svg("0 0 760 300", "Bar chart of concrete bag yields: 40 pound bag fills 0.30 cubic feet, 80 pound bag fills 0.60, and 45 eighty pound bags make one cubic yard", inner)


def mix_ratio_bars():
    rows = [("1 : 2 : 3", "general work", (17, 33, 50)),
            ("1 : 1.5 : 3", "stronger, slabs", (18, 27, 55)),
            ("1 : 3 : 6", "lean, blinding", (10, 30, 60))]
    inner = f'<text x="60" y="36" font-family="{SANS}" font-size="18" font-weight="600" fill="{INK}">Cement : sand : aggregate, by volume</text>'
    y = 62
    for label, use, (c, s, a) in rows:
        x = 210
        total_w = 420
        for frac, fill, name in [(c, ACCENT, "cement"), (s, "#9d8cff", "sand"), (a, LAV, "aggregate")]:
            w = total_w * frac / 100
            inner += f'<rect x="{x}" y="{y}" width="{w}" height="34" fill="{fill}" stroke="#fff" stroke-width="2"/>'
            if w > 52:
                inner += f'<text x="{x+w/2}" y="{y+22}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{"#fff" if fill==ACCENT else INK}">{frac}%</text>'
            x += w
        inner += (f'<text x="60" y="{y+23}" font-family="{MONO}" font-size="16" font-weight="500" fill="{INK}">{label}</text>'
                  f'<text x="648" y="{y+23}" font-family="{SANS}" font-size="14" fill="{BODY}">{use}</text>')
        y += 58
    inner += (f'<rect x="210" y="{y+2}" width="14" height="14" fill="{ACCENT}"/><text x="232" y="{y+14}" font-family="{SANS}" font-size="14" fill="{BODY}">cement</text>'
              f'<rect x="330" y="{y+2}" width="14" height="14" fill="#9d8cff"/><text x="352" y="{y+14}" font-family="{SANS}" font-size="14" fill="{BODY}">sand</text>'
              f'<rect x="430" y="{y+2}" width="14" height="14" fill="{LAV}" stroke="{LINE}"/><text x="452" y="{y+14}" font-family="{SANS}" font-size="14" fill="{BODY}">aggregate</text>')
    return _svg("0 0 760 300", "Stacked bars showing cement, sand and aggregate shares for 1:2:3, 1:1.5:3 and 1:3:6 concrete mix ratios", inner)


def thickness_chart():
    rows = [("2 in", 162), ("3 in", 108), ("4 in", 81), ("6 in", 54), ("8 in", 40.5), ("12 in", 27)]
    inner = f'<text x="60" y="36" font-family="{SANS}" font-size="18" font-weight="600" fill="{INK}">Square feet one cubic yard covers, by slab thickness</text>'
    y = 60
    for label, sq in rows:
        w = 420 * sq / 162
        fill = ACCENT if label == "4 in" else LAV
        inner += (f'<text x="60" y="{y+20}" font-family="{MONO}" font-size="15" fill="{BODY}">{label}</text>'
                  f'<rect x="130" y="{y}" width="{w}" height="28" rx="8" fill="{fill}" stroke="{ACCENT}" stroke-width="1.5"/>'
                  f'<text x="{142+w}" y="{y+20}" font-family="{MONO}" font-size="15" fill="{INK}">{sq:g} sq ft</text>')
        y += 44
    return _svg("0 0 760 350", "Bar chart: one cubic yard covers 162 square feet at 2 inches thick, 81 at 4 inches, and 27 at 12 inches", inner)


def weight_chart():
    rows = [("1 ft³", "150 lb", 150), ("1 yd³", "4,050 lb", 4050), ("1 m³", "2,400 kg", 5291)]
    inner = f'<text x="60" y="36" font-family="{SANS}" font-size="18" font-weight="600" fill="{INK}">Concrete weight at standard density, 150 lb/ft³</text>'
    y = 66
    for label, val, lb in rows:
        w = max(26, 430 * lb / 5291)
        inner += (f'<text x="60" y="{y+23}" font-family="{MONO}" font-size="15" fill="{BODY}">{label}</text>'
                  f'<rect x="140" y="{y}" width="{w}" height="32" rx="8" fill="{LAV}" stroke="{ACCENT}" stroke-width="1.5"/>'
                  f'<text x="{152+w}" y="{y+22}" font-family="{MONO}" font-size="15" fill="{INK}">{val}</text>')
        y += 56
    inner += f'<text x="60" y="{y+16}" font-family="{SANS}" font-size="15" fill="{BODY}">One yard is just over 2 tons. Plan the delivery, not just the pour.</text>'
    return _svg("0 0 760 290", "Bar chart of concrete weight: 150 pounds per cubic foot, 4050 pounds per cubic yard", inner)


def curing_timeline():
    points = [("24-48 h", "walk on it", 90), ("7 days", "drive on it", 300),
              ("28 days", "full strength", 560)]
    inner = (f'<text x="60" y="40" font-family="{SANS}" font-size="18" font-weight="600" fill="{INK}">Curing timeline: strength builds for a month</text>'
             f'<line x1="70" y1="140" x2="690" y2="140" stroke="{LINE}" stroke-width="3"/>'
             f'<line x1="70" y1="140" x2="630" y2="140" stroke="{ACCENT}" stroke-width="3"/>')
    for when, what, x in points:
        inner += (f'<circle cx="{x}" cy="140" r="11" fill="{ACCENT}"/>'
                  f'<circle cx="{x}" cy="140" r="4.5" fill="#fff"/>'
                  f'<text x="{x}" y="104" text-anchor="middle" font-family="{MONO}" font-size="16" font-weight="500" fill="{INK}">{when}</text>'
                  f'<text x="{x}" y="182" text-anchor="middle" font-family="{SANS}" font-size="15" fill="{BODY}">{what}</text>')
    inner += f'<text x="380" y="238" text-anchor="middle" font-family="{SANS}" font-size="15" fill="{BODY}">Keep it damp the first week. Curing is not drying.</text>'
    return _svg("0 0 760 270", "Timeline of concrete curing: walk on it in 24 to 48 hours, drive in 7 days, full strength at 28 days", inner)


def cost_chart():
    rows = [("Bags, 1 yd³", "45 bags ≈ $225-315", 315), ("Ready-mix, 1 yd³", "≈ $150-200 + fees", 200),
            ("Ready-mix, 5 yd³", "≈ $750-1,000", 1000)]
    inner = f'<text x="60" y="36" font-family="{SANS}" font-size="18" font-weight="600" fill="{INK}">Bags vs truck: where the money flips</text>'
    y = 66
    for label, val, dollars in rows:
        w = max(40, 400 * dollars / 1000)
        inner += (f'<text x="60" y="{y+23}" font-family="{SANS}" font-size="15" font-weight="600" fill="{INK}">{label}</text>'
                  f'<rect x="230" y="{y}" width="{w}" height="32" rx="8" fill="{LAV}" stroke="{ACCENT}" stroke-width="1.5"/>'
                  f'<text x="{242+w}" y="{y+22}" font-family="{MONO}" font-size="14" fill="{INK}">{val}</text>')
        y += 58
    inner += f'<text x="60" y="{y+14}" font-family="{SANS}" font-size="15" fill="{BODY}">Rough US ranges. Your local quote is the only real number.</text>'
    return _svg("0 0 760 300", "Bar chart comparing bagged concrete cost against ready-mix truck cost per cubic yard", inner)


TOOL_DIAGRAMS = {
    "slab": slab_diagram, "footing": footing_diagram, "sonotube": sonotube_diagram,
    "stairs": stairs_diagram, "wall": wall_diagram, "curb": curb_diagram,
    "column": column_diagram, "cubic-yard": cubic_yard_diagram,
}

GUIDE_DIAGRAMS = {
    "bags": [bag_yield_chart, slab_diagram],
    "cost": [cost_chart, bag_yield_chart],
    "cubic-feet-in-a-yard": [cubic_yard_diagram, thickness_chart],
    "curing-time": [curing_timeline, slab_diagram],
    "mix-ratio": [mix_ratio_bars, bag_yield_chart],
    "thickness": [thickness_chart, slab_diagram],
    "weight": [weight_chart, cubic_yard_diagram],
}


def rings_svg():
    circles = ""
    for r in (150, 250, 350, 460):
        circles += (f'<circle cx="490" cy="490" r="{r}" fill="none" stroke="#d9deff" '
                    f'stroke-width="1.5" stroke-dasharray="3 9"/>')
    circles += f'<circle cx="490" cy="140" r="7" fill="{ACCENT}"/>'
    circles += f'<circle cx="840" cy="490" r="7" fill="{ACCENT}"/>'
    circles += f'<circle cx="243" cy="737" r="5" fill="#9d8cff"/>'
    return (f'<svg viewBox="0 0 980 980" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">{circles}</svg>')
