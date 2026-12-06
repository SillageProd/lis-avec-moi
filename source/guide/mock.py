# Maquettes d'écran (SVG) pour le guide d'installation
import base64, segno

RED = "#f2545b"
BLUE = "#0a84ff"
FONT = "font-family=\"-apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif\""


def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode()


ICON = None
APP = {}


SIZES = {}


def init(icon_path, app_shots):
    global ICON
    ICON = b64(icon_path)
    from PIL import Image
    for k, v in app_shots.items():
        APP[k] = b64(v)
        SIZES[k] = Image.open(v).size


def symbols_for(lang):
    keep = {k: v for k, v in APP.items() if k.split("-")[0] == lang}
    return symbols(keep)


def symbols(app=None):
    """Images partagées, déclarées une seule fois dans la page."""
    out = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
    out += f'<symbol id="s-icon" viewBox="0 0 180 180"><image href="data:image/png;base64,{ICON}" width="180" height="180"/></symbol>'
    for k, v in (app or APP).items():
        w, h = SIZES[k]
        out += f'<symbol id="s-{k}" viewBox="0 0 {w} {h}"><image href="data:image/png;base64,{v}" width="{w}" height="{h}"/></symbol>'
    return out + '</defs></svg>'


def use(k, x, y, w, h, clip=None):
    c = f' clip-path="url(#{clip})"' if clip else ""
    return f'<use href="#s-{k}" x="{x}" y="{y}" width="{w}" height="{h}"{c}/>'


_uid = [0]


def uid():
    _uid[0] += 1
    return f"m{_uid[0]}"


# ---------- appareils ----------

def phone(content, w=240, h=480, android=False):
    i = uid()
    r = 34 if not android else 26
    notch = (f'<rect x="{w/2-36}" y="20" width="72" height="20" rx="10" fill="#111"/>' if not android
             else f'<circle cx="{w/2}" cy="27" r="5" fill="#111"/>')
    return f'''<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" {FONT} role="img">
<defs><clipPath id="{i}"><rect x="10" y="10" width="{w-20}" height="{h-20}" rx="{r-8}"/></clipPath></defs>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r}" fill="#1d1f24"/>
<rect x="5" y="5" width="{w-10}" height="{h-10}" rx="{r-3}" fill="#000"/>
<g clip-path="url(#{i})"><rect x="10" y="10" width="{w-20}" height="{h-20}" fill="#fff"/>{content}</g>
{notch}
</svg>'''


def tablet(content, w=480, h=340):
    i = uid()
    return f'''<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" {FONT} role="img">
<defs><clipPath id="{i}"><rect x="14" y="14" width="{w-28}" height="{h-28}" rx="14"/></clipPath></defs>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="26" fill="#1d1f24"/>
<g clip-path="url(#{i})"><rect x="14" y="14" width="{w-28}" height="{h-28}" fill="#fff"/>{content}</g>
</svg>'''


def status(x0, x1, y=30, dark=False, android=False):
    c = "#fff" if dark else "#111"
    if android:
        return (f'<text x="{x0+14}" y="{y}" font-size="10" font-weight="600" fill="{c}">9:41</text>'
                f'<g fill="{c}"><rect x="{x1-34}" y="{y-8}" width="16" height="8" rx="2"/><path d="M{x1-48} {y} l8 -9 v9z"/></g>')
    return (f'<text x="{x0+22}" y="{y}" font-size="11" font-weight="700" fill="{c}">9:41</text>'
            f'<g fill="{c}"><rect x="{x1-38}" y="{y-8}" width="18" height="9" rx="2.5"/>'
            f'<rect x="{x1-56}" y="{y-3}" width="3" height="4"/><rect x="{x1-52}" y="{y-5}" width="3" height="6"/><rect x="{x1-48}" y="{y-7}" width="3" height="8"/></g>')


# ---------- repères ----------

def tap(x, y, r=20, label=None, side="left", ly=None, maxx=226, minx=14):
    """Cercle rouge + flèche + étiquette « Touchez ici »."""
    out = (f'<circle cx="{x}" cy="{y}" r="{r+7}" fill="{RED}" opacity=".18"/>'
           f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{RED}" stroke-width="4"/>')
    if label:
        ly = y if ly is None else ly
        if side == "left":
            lx = x - r - 14
            out += (f'<g><rect x="{lx-len(label)*6.6-12}" y="{ly-13}" width="{len(label)*6.6+12}" height="26" rx="13" fill="{RED}"/>'
                    f'<text x="{lx-6}" y="{ly+5}" font-size="12.5" font-weight="700" fill="#fff" text-anchor="end">{label}</text>'
                    f'<path d="M{lx-2} {ly} L{x-r-3} {y}" stroke="{RED}" stroke-width="3"/></g>')
        elif side == "right":
            lx = x + r + 14
            out += (f'<g><rect x="{lx}" y="{ly-13}" width="{len(label)*6.6+12}" height="26" rx="13" fill="{RED}"/>'
                    f'<text x="{lx+6}" y="{ly+5}" font-size="12.5" font-weight="700" fill="#fff">{label}</text>'
                    f'<path d="M{lx+2} {ly} L{x+r+3} {y}" stroke="{RED}" stroke-width="3"/></g>')
        elif side in ("up", "down"):
            dy = -(r + 26) if side == "up" else (r + 26)
            cy = y + dy
            wd = len(label) * 6.6 + 12
            lx = min(max(x, minx + wd / 2), maxx - wd / 2)
            out += (f'<g><rect x="{lx-wd/2}" y="{cy-13}" width="{wd}" height="26" rx="13" fill="{RED}"/>'
                    f'<text x="{lx}" y="{cy+5}" font-size="12.5" font-weight="700" fill="#fff" text-anchor="middle">{label}</text>'
                    f'<path d="M{x} {cy + (13 if side=="up" else -13)} L{x} {y + (-r-3 if side=="up" else r+3)}" stroke="{RED}" stroke-width="3"/></g>')
    return out


# ---------- icônes ----------

def ic_safari(x, y, s=40):
    c = s / 2
    return (f'<g transform="translate({x},{y})"><rect width="{s}" height="{s}" rx="{s*.23}" fill="#fff" stroke="#ddd"/>'
            f'<circle cx="{c}" cy="{c}" r="{s*.4}" fill="#1e90ff"/><circle cx="{c}" cy="{c}" r="{s*.34}" fill="#4fb3ff"/>'
            f'<path d="M{c} {c} L{c+s*.22} {c-s*.22} L{c+s*.05} {c-s*.05}Z" fill="#ff3b30"/>'
            f'<path d="M{c} {c} L{c-s*.22} {c+s*.22} L{c-s*.05} {c+s*.05}Z" fill="#fff"/></g>')


def ic_chrome(x, y, s=40):
    c = s / 2
    R = s * .42
    import math
    def arc(a0, a1, col):
        p0 = (c + R * math.cos(math.radians(a0)), c + R * math.sin(math.radians(a0)))
        p1 = (c + R * math.cos(math.radians(a1)), c + R * math.sin(math.radians(a1)))
        return f'<path d="M{c} {c} L{p0[0]:.1f} {p0[1]:.1f} A{R} {R} 0 0 1 {p1[0]:.1f} {p1[1]:.1f}Z" fill="{col}"/>'
    return (f'<g transform="translate({x},{y})"><rect width="{s}" height="{s}" rx="{s*.5}" fill="#fff"/>'
            + arc(-150, -30, "#ea4335") + arc(-30, 90, "#fbbc04") + arc(90, 210, "#34a853")
            + f'<circle cx="{c}" cy="{c}" r="{s*.2}" fill="#fff"/><circle cx="{c}" cy="{c}" r="{s*.15}" fill="#4285f4"/></g>')


def ic_app(x, y, s=40, rx=None):
    rx = s * .23 if rx is None else rx
    i = uid()
    return (f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{rx}"/></clipPath></defs>'
            + f'<g clip-path="url(#{i})">' + use("icon", x, y, s, s) + '</g>')


GREYS = ["#cfd8dc", "#d7ccc8", "#c5cae9", "#c8e6c9", "#ffe0b2", "#f8bbd0", "#b2ebf2", "#e1bee7"]


def grid(x0, y0, cols, rows, s, gx, gy, special=None, round_=False, label_col="#fff"):
    """Grille d'icônes neutres; special = {(col,row): (svg_fn, label)}"""
    out = ""
    k = 0
    for r in range(rows):
        for c in range(cols):
            x = x0 + c * gx
            y = y0 + r * gy
            if special and (c, r) in special:
                fn, lab = special[(c, r)]
                out += fn(x, y, s)
                if lab:
                    out += f'<text x="{x+s/2}" y="{y+s+12}" font-size="9" fill="{label_col}" text-anchor="middle" font-weight="600">{lab}</text>'
            else:
                out += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s/2 if round_ else s*.23}" fill="{GREYS[k%len(GREYS)]}" opacity=".85"/>'
                out += f'<rect x="{x+s*.2}" y="{y+s+6}" width="{s*.6}" height="4" rx="2" fill="{label_col}" opacity=".6"/>'
            k += 1
    return out


def wallpaper(x, y, w, h, kind="ios"):
    i = uid()
    a, b = ("#5b6cf0", "#8fd3f4") if kind == "ios" else ("#2e7d6b", "#8bd3c7")
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{i})"/>')


def share_icon(x, y, col=BLUE, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M-6 -2 H-8 V10 H8 V-2 H6"/><path d="M0 4 V-11"/><path d="M-4.5 -7 L0 -11.5 L4.5 -7"/></g>')


def dots_h(x, y, col="#111"):
    return "".join(f'<circle cx="{x+dx}" cy="{y}" r="2.2" fill="{col}"/>' for dx in (-7, 0, 7))


def dots_v(x, y, col="#333"):
    return "".join(f'<circle cx="{x}" cy="{y+dy}" r="2.2" fill="{col}"/>' for dy in (-6, 0, 6))


def keyboard(x, y, w, h, go="aller", android=False):
    bg = "#d1d4da" if not android else "#e8eaf0"
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>'
    rows = [10, 9, 7]
    kh = (h - 50) / 4
    for ri, n in enumerate(rows):
        kw = (w - 12) / 10
        off = x + 6 + (10 - n) * kw / 2
        for k in range(n):
            out += f'<rect x="{off + k*kw + 1.5}" y="{y + 8 + ri*(kh+6)}" width="{kw-3}" height="{kh}" rx="4" fill="#fff"/>'
    yb = y + 8 + 3 * (kh + 6)
    out += f'<rect x="{x+6}" y="{yb}" width="{w*.18}" height="{kh}" rx="4" fill="#aab0bb"/>'
    out += f'<rect x="{x+w*.22}" y="{yb}" width="{w*.5}" height="{kh}" rx="4" fill="#fff"/>'
    out += f'<rect x="{x+w*.75}" y="{yb}" width="{w*.25-6}" height="{kh}" rx="4" fill="{BLUE if not android else "#1a73e8"}"/>'
    out += f'<text x="{x+w*.875-3}" y="{yb+kh/2+4}" font-size="10.5" fill="#fff" text-anchor="middle" font-weight="700">{go}</text>'
    return out, (x + w * .875 - 3, yb + kh / 2)


def app_shot(x, y, w, h, lang):
    i = uid()
    return (f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
            f'<g clip-path="url(#{i})">' + use(lang, x, y, w, w * 815 / 390) + '</g>')


def qr_svg(url, x, y, size):
    q = segno.make(url, error="m")
    m = q.matrix
    n = len(m)
    c = size / (n + 2)
    out = f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#fff"/>'
    for r, row in enumerate(m):
        for col, v in enumerate(row):
            if v:
                out += f'<rect x="{x+(col+1)*c:.2f}" y="{y+(r+1)*c:.2f}" width="{c+.3:.2f}" height="{c+.3:.2f}" fill="#111"/>'
    return out


def qr_standalone(url, px=220):
    q = segno.make(url, error="m")
    n = len(q.matrix) + 8
    out = f'<svg viewBox="0 0 {n} {n}" width="{px}" height="{px}" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges"><rect width="{n}" height="{n}" fill="#fff"/>'
    for r, row in enumerate(q.matrix):
        for c, v in enumerate(row):
            if v:
                out += f'<rect x="{c+4}" y="{r+4}" width="1" height="1" fill="#000"/>'
    return out + "</svg>"
