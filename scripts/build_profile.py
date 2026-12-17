"""Rebuild the four self-contained profile illustrations with Python 3.10+."""

from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
FONT = "Arial, Helvetica, sans-serif"
MONO = "ui-monospace, 'SFMono-Regular', Consolas, monospace"


def write_art(name, width, height, title, palette, body):
    light = "".join(f"--{key}:{day};" for key, (day, _) in palette.items())
    dark = "".join(f"--{key}:{night};" for key, (_, night) in palette.items())
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"
     viewBox="0 0 {width} {height}" fill="none" role="img" aria-labelledby="title">
<title id="title">{escape(title)}</title>
<style>
  :root {{ {light} }}
  @media (prefers-color-scheme:dark) {{ :root {{ {dark} }} }}
</style>
<defs>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.25" fill="var(--grid)"/>
  </pattern>
  <linearGradient id="metal" x2=".35" y2="1">
    <stop stop-color="#555f69"/><stop offset="1" stop-color="#1c222a"/>
  </linearGradient>
  <linearGradient id="copper" x2=".65" y2="1">
    <stop stop-color="#ffb152"/><stop offset=".5" stop-color="#ff7b36"/><stop offset="1" stop-color="#ff5426"/>
  </linearGradient>
  <filter id="blur" x="-50%" y="-100%" width="200%" height="300%">
    <feGaussianBlur stdDeviation="7"/>
  </filter>
  <clipPath id="edge"><rect width="{width}" height="{height}" rx="20"/></clipPath>
</defs>
<g clip-path="url(#edge)" stroke-linejoin="round" stroke-linecap="round">
<rect width="{width}" height="{height}" fill="var(--paper)"/>
{body}
</g>
</svg>
'''
    (ASSETS / f"{name}.svg").write_text(svg, encoding="utf-8", newline="\n")


def label(x, y, text, size, *, weight=700, space=0, font=FONT, color="var(--ink)"):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" letter-spacing="{space}">{escape(text)}</text>')


def hero():
    palette = {
        "paper": ("#f4f2ec", "#151c24"),
        "ink": ("#171c23", "#fffaf1"),
        "note": ("#414c53", "#c4ced6"),
        "grid": ("#d7d5ce", "#35414d"),
        "trace": ("#b1b6b4", "#485c6a"),
        "contact": ("#868d8f", "#7d94a0"),
    }
    # Draw the PCB in its own coordinate system, then project it as one piece.
    lanes = [
        "M-18 -120v-48l-47 -47v-134", "M-36 -120v-44l-47 -47v-59",
        "M-54 -120v-37l-47 -47v-129", "M-72 -120v-31l-47 -47v-40",
        "M-90 -120v-25l-47 -47v-135", "M-108 -120v-17l-47 -47v-30",
        "M0 -120v-84l26 -26v-129", "M18 -120v-77l26 -26v-40",
        "M36 -120v-70l26 -26v-150", "M54 -120v-63l26 -26v-31",
        "M72 -120v-56l26 -26v-146", "M90 -120v-48l26 -26v-25",
        "M108 -120v-41l26 -26v-143",
    ]
    contacts = [(-83, -270), (-119, -238), (-155, -214), (44, -263), (80, -240), (116, -219)]
    traces = f'<path d="{" ".join(lanes)}" stroke="var(--trace)" stroke-width="2.4"/>'
    traces += "".join(
        f'<circle cx="{x}" cy="{y}" r="5.5" stroke="var(--contact)" stroke-width="3" fill="var(--paper)"/>'
        for x, y in contacts
    )
    traces += '<path d="M-168 -170h-6v-6h6zM-183 -170h-6v-6h6zM-168 -185h-6v-6h6z" fill="var(--contact)"/>'
    layers = ['''<defs>
  <g id="tracks">''' + traces + '''</g>
  <g id="pins">
    <path d="M-106 -132v21" stroke="#141b22" stroke-width="11"/>
    <path d="M-107 -135v22" stroke="#aba99e" stroke-width="9"/>
    <path d="M-110 -135v21" stroke="#e9e4d8" stroke-width="2.5"/>
  </g>
  <linearGradient id="fade">
    <stop stop-color="white" stop-opacity="0"/><stop offset="1" stop-color="white"/>
  </linearGradient>
  <mask id="reveal"><rect x="547" width="183" height="360" fill="url(#fade)"/><path d="M730 0H1200V360H730Z" fill="white"/></mask>
</defs>
<g mask="url(#reveal)">
  <rect width="1200" height="360" fill="url(#dots)"/>
  <g transform="matrix(.99 .51 -.99 .51 906 200)">
    <use href="#tracks"/><use href="#tracks" transform="rotate(90)"/>
    <use href="#tracks" transform="rotate(180)"/><use href="#tracks" transform="rotate(270)"/>
    <path d="M36 -120v-70l26 -26v-150M-120 54h-37l-47 47h-129M18 120v48l47 47v134"
          stroke="#ff7133" stroke-width="3.8"/>
    <rect x="-126" y="-126" width="270" height="270" rx="22" fill="#080d13" opacity=".4" filter="url(#blur)"/>
  </g>
</g>''']
    for y in (196, 187, 178):
        layers.append(f'<g transform="matrix(.99 .51 -.99 .51 906 {y})">')
        if y == 196:
            layers.append('<rect x="-128" y="-128" width="256" height="256" rx="17" fill="#202730" stroke="#101a22" stroke-width="3"/>')
        elif y == 187:
            layers.append('<rect x="-128" y="-128" width="256" height="256" rx="17" fill="#39444d" stroke="#75838b" stroke-width="2"/>')
            for angle in range(0, 360, 90):
                layers.append(f'<g transform="rotate({angle})">')
                layers.extend(f'<use href="#pins" x="{x}"/>' for x in range(0, 217, 18))
                layers.append('</g>')
        else:
            layers.append('''<rect x="-115" y="-115" width="230" height="230" rx="12" fill="#141920"/>
<rect x="-124" y="-124" width="230" height="230" rx="12" fill="url(#metal)" stroke="#67737b" stroke-width="2"/>
<rect x="-111" y="-111" width="204" height="204" rx="7" stroke="#7c8891" stroke-width="1.4"/>
<circle cx="-100" cy="82" r="5" fill="#ffe3ad"/>
<path d="M-97 -85h26v-10h-26zM-63 -85h10v-10h-10zM69 79h13V66" fill="#cbd0cb"/>
<rect x="-89" y="-89" width="160" height="160" rx="15" fill="#12191f" stroke="#11181e" stroke-width="7"/>
<rect x="-93" y="-93" width="160" height="160" rx="14" fill="#c04119" stroke="#f97834" stroke-width="2"/>
<rect x="-102" y="-102" width="160" height="160" rx="14" fill="url(#copper)" stroke="#ffb870" stroke-width="2.5"/>
<path transform="translate(-22 -22)" d="M-61 -39H-36L-24 9L-11 -39H10L23 9L35 -39H60L37 39H12L0 -4L-13 39H-38Z" fill="#1a2027"/>''')
        layers.append('</g>')
    layers += [
        '<path d="M62 54l9 -20h10l-9 20zm16 0 9 -20h10l-9 20zm16 0 9 -20h10l-9 20z" fill="#f86429"/>',
        label(130, 51, "LIGHTNINGFLASHEVE", 19, font=MONO, weight=600, space=2.5, color="var(--note)"),
        label(53, 212, "Wright", 162, space=-9.2),
        label(63, 285, "AI Full-Stack Engineer", 30, weight=600, space=-.5, color="var(--ink)"),
        label(63, 319, "Embedded Systems · Edge Computing · Smart Hardware", 18, weight=500, space=-.1, color="var(--note)"),
    ]
    write_art(
        "hero",
        1200,
        360,
        "Wright · AI Full-Stack Engineer · Embedded Systems, Edge Computing & Smart Hardware",
        palette,
        "\n".join(layers),
    )


def tile(name, title, colors, drawing):
    palette = {"paper": colors[:2], "grid": colors[2:], "ink": ("#19212a", "#f8f8f6")}
    body = f'''<rect width="440" height="300" fill="url(#dots)"/>
{drawing}
{label(24, 271, title, 41, space=-1.4)}
<path d="M386 268l27 -27m-23 0h23v23" stroke="var(--ink)" stroke-width="4"/>'''
    write_art(name, 440, 300, title, palette, body)


def engineering():
    # Parallel branches share a starting point and a single merge decision.
    tile("engineering", "AI Engineering", ("#ffebdc", "#382820", "#eacbb7", "#674738"), '''
<g transform="translate(220 114) scale(.94) rotate(-9)">
  <rect x="-124" y="-53" width="248" height="153" rx="20" fill="#452217" opacity=".26" filter="url(#blur)"/>
  <rect x="-133" y="-64" width="266" height="154" rx="19" fill="#bd643e"/>
  <rect x="-133" y="-70" width="266" height="154" rx="19" fill="#ff8a4c" stroke="#fbac7d" stroke-width="2"/>
  <rect x="-133" y="-77" width="266" height="154" rx="19" fill="#171d24"/>
  <rect x="-133" y="-84" width="266" height="154" rx="19" fill="url(#metal)" stroke="#717879" stroke-width="2"/>
  <rect x="-121" y="-50" width="242" height="108" rx="9" fill="#151b22"/>
  <circle cx="-108" cy="-67" r="5" fill="#ff8349"/>
  <circle cx="-91" cy="-67" r="5" fill="#f1c475"/>
  <circle cx="-74" cy="-67" r="5" fill="#89c4b9"/>
  <path d="M56 -66h48" stroke="#9ca5ae" stroke-width="5"/>
  <path d="M-96 5H96" stroke="#efede4" stroke-width="5"/>
  <path d="M-78 5c27 0 23 -32 49 -32h53c26 0 22 32 50 32" stroke="#ff884f" stroke-width="5"/>
  <path d="M-78 5c27 0 23 32 49 32h53c26 0 22 -32 50 -32" stroke="#81cebe" stroke-width="5"/>
  <g stroke="#151b22" stroke-width="4">
    <circle cx="-90" cy="5" r="12" fill="#f4f1ea"/>
    <circle cy="-27" r="11" fill="#ff884f"/><circle cy="5" r="11" fill="#f4f1ea"/>
    <circle cy="37" r="11" fill="#81cebe"/>
    <circle cx="89" cy="5" r="23" fill="url(#copper)"/>
  </g>
  <path d="M80 5l6 6 12 -13" stroke="#181e28" stroke-width="5"/>
</g>''')


def nian():
    levels = [4, 9, 18, 10, 5, 13, 32, 23, 12, 18, 8, 5, 14, 24, 35, 22, 9, 13, 5, 8, 20, 16, 9, 4, 8]
    wave = "\n".join(
        f'<path d="M{i * 8 - 96} {-h}v{h * 2}" stroke="{("#82e5cb" if i < 15 else "#627881")}" stroke-width="4.5"/>'
        for i, h in enumerate(levels)
    )
    tile("nian", "Nian", ("#dff2ed", "#172f32", "#bdddd7", "#305253"), f'''
<g transform="translate(220 113) scale(.94) rotate(-9)">
  <rect x="-124" y="-39" width="251" height="137" rx="32" fill="#102e32" filter="url(#blur)" opacity=".32"/>
  <rect x="-128" y="-70" width="256" height="157" rx="30" fill="#697b83"/>
  <rect x="-128" y="-76" width="256" height="157" rx="30" fill="#acbdbd"/>
  <rect x="-128" y="-81" width="256" height="157" rx="30" fill="#f6f6ee" stroke="#fff" stroke-width="2"/>
  <rect x="-114" y="-67" width="228" height="95" rx="19" fill="#202c34"/>
  <g transform="translate(0 -19)">
    {wave}
    <path d="M23 -40v80" stroke="#ff8a4a" stroke-width="3"/>
    <path d="M16 -42h14l-7 10z" fill="#ff8a4a"/>
  </g>
  <circle cx="-90" cy="52" r="14" fill="#c2cdca"/>
  <circle cx="-90" cy="50" r="13" fill="#fa6535"/>
  <path d="M-44 44v13m8 -13v13m8 -13v13m8 -13v13m8 -13v13m8 -13v13m8 -13v13m8 -13v13m8 -13v13m8 -13v13m8 -13v13m8 -13v13"
        stroke="#53646b" stroke-width="3.5"/>
  <circle cx="90" cy="51" r="15" fill="#283741"/>
  <path d="M86 44l11 7 -11 7z" fill="#c6fff1"/>
</g>''')


def multipad():
    buttons = []
    for i in range(8):
        x, y = -117 + 43 * (i // 2), -8 + 38 * (i % 2)
        top = "url(#copper)" if i == 0 else "url(#metal)"
        buttons.append(f'''<g transform="translate({x} {y})">
  <rect width="37" height="33" rx="7" fill="#131820"/>
  <rect y="-5" width="37" height="32" rx="7" fill="{top}"/>
  <path d="M7 -3h23" stroke="#fff" stroke-opacity=".28" stroke-width="2"/>
  <path d="M15 11h7" stroke="#fffbeb" stroke-width="3"/>
</g>''')
    knobs = []
    for x, y, radius in [(-102, -60, 14), (-102, -30, 14), (86, 26, 33)]:
        knobs.append(f'''<g transform="translate({x} {y})">
  <circle cy="5" r="{radius + 1}" fill="#191f27"/>
  <circle r="{radius}" fill="url(#metal)" stroke="#69747d" stroke-width="2"/>
  <path d="M0 {-radius + 2}v{radius // 2}" stroke="#ff9351" stroke-width="3"/>
</g>''')
    tile("multipad", "MultiPad", ("#e8e9fa", "#24263c", "#cbd0ed", "#434966"), f'''
<g transform="translate(220 115) scale(.94) rotate(-9)">
  <rect x="-122" y="-58" width="254" height="155" rx="26" fill="#101522" opacity=".35" filter="url(#blur)"/>
  <rect x="-132" y="-74" width="264" height="161" rx="26" fill="#4e596d"/>
  <rect x="-132" y="-81" width="264" height="161" rx="26" fill="#939daf"/>
  <rect x="-132" y="-87" width="264" height="161" rx="26" fill="#ced3dd" stroke="#f6f8fb" stroke-width="2"/>
  <rect x="-80" y="-75" width="91" height="54" rx="6" fill="#1e2532"/>
  <rect x="-76" y="-71" width="83" height="46" rx="4" fill="#ffd0a1"/>
  <path d="M-76 -38H7v13h-83z" fill="#e6a975"/>
  <ellipse cx="-37" cy="-33" rx="24" ry="4" fill="#ad7254"/>
  <g stroke="#403339" stroke-width="2">
    <path d="M-57 -46c0 -17 37 -17 37 0v6q0 8 -19 7q-18 0 -18 -7z" fill="#fff8ef"/>
    <path d="M-51 -55c-11 -1 -16 17 -10 17s8 -12 10 -17zm25 0c11 -1 16 17 10 17s-8 -12 -10 -17z" fill="#f5e6df"/>
    <path d="M-45 -47v3m13 -3v3m-8 2h3"/>
  </g>
  <rect x="18" y="-73" width="47" height="46" rx="6" fill="#1d2732"/>
  <rect x="72" y="-73" width="47" height="46" rx="6" fill="#1d2732"/>
  <path d="M27 -60h29m-29 9h17m-17 9h24M82 -60h15m-15 9h24m-24 9h28" stroke="#b1eff7" stroke-width="4"/>
  {"".join(buttons)}
  {"".join(knobs)}
</g>''')


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    hero()
    engineering()
    nian()
    multipad()
