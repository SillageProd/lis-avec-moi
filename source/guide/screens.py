from mock import *


def tap_rect(x, y, w, h, label=None, side="left", rx=8):
    out = (f'<rect x="{x-3}" y="{y-3}" width="{w+6}" height="{h+6}" rx="{rx+2}" fill="{RED}" opacity=".12"/>'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="{RED}" stroke-width="3.5"/>')
    if label:
        cy = y + h / 2
        wd = len(label) * 6.6 + 12
        if side == "up":
            cx = x + w / 2
            out += (f'<rect x="{cx-wd/2}" y="{y-40}" width="{wd}" height="26" rx="13" fill="{RED}"/>'
                    f'<text x="{cx}" y="{y-22}" font-size="12.5" font-weight="700" fill="#fff" text-anchor="middle">{label}</text>'
                    f'<path d="M{cx} {y-14} V{y-4}" stroke="{RED}" stroke-width="3"/>')
        elif side == "down":
            cx = x + w / 2
            out += (f'<rect x="{cx-wd/2}" y="{y+h+14}" width="{wd}" height="26" rx="13" fill="{RED}"/>'
                    f'<text x="{cx}" y="{y+h+32}" font-size="12.5" font-weight="700" fill="#fff" text-anchor="middle">{label}</text>'
                    f'<path d="M{cx} {y+h+4} V{y+h+14}" stroke="{RED}" stroke-width="3"/>')
    return out


def dim(x, y, w, h, o=.35):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#000" opacity="{o}"/>'


# ======================= iPhone =======================

def ip_home(T, with_app=False):
    c = wallpaper(10, 10, 220, 460) + status(10, 230, dark=True)
    sp = {}
    if with_app:
        sp[(1, 4)] = (lambda x, y, s: ic_app(x, y, s), T["name"])
    c += grid(26, 60, 4, 5, 36, 50, 62, sp)
    c += '<rect x="20" y="404" width="200" height="56" rx="22" fill="#fff" opacity=".35"/>'
    c += grid(32, 414, 4, 1, 36, 50, 0, {(1, 0): (ic_safari, None)})
    if with_app:
        c += tap_rect(26 + 50 - 15, 60 + 4 * 62 - 7, 66, 62, T["tap"], side="up", rx=12)
    else:
        c += tap(32 + 50 + 18, 414 + 18, 26, T["safari_lbl"], side="up")
    return phone(c)


def ip_camera(T):
    c = '<rect x="10" y="10" width="220" height="460" fill="#2b2b2b"/>'
    c += '<rect x="10" y="10" width="220" height="460" fill="#555" opacity=".4"/>'
    # feuille de papier avec le QR
    c += '<g transform="rotate(-4 120 210)"><rect x="50" y="130" width="140" height="170" rx="6" fill="#f4f4f4"/>'
    c += qr_svg(T["url"], 70, 145, 100)
    c += f'<rect x="72" y="258" width="96" height="6" rx="3" fill="#bbb"/><rect x="82" y="272" width="76" height="6" rx="3" fill="#ccc"/></g>'
    # coins du viseur
    for (x, y, dx, dy) in [(62, 138, 1, 1), (178, 138, -1, 1), (62, 262, 1, -1), (178, 262, -1, -1)]:
        c += f'<path d="M{x} {y+16*dy} V{y} H{x+16*dx}" stroke="#ffd60a" stroke-width="4" fill="none" stroke-linecap="round"/>'
    c += '<rect x="40" y="318" width="160" height="34" rx="17" fill="#ffd60a"/>'
    c += ic_safari(48, 323, 24)
    c += f'<text x="78" y="339" font-size="10.5" font-weight="700" fill="#111">{T["host"]}</text>'
    c += '<text x="78" y="349" font-size="7.5" fill="#333">Safari</text>'
    c += tap_rect(40, 318, 160, 34, T["tap"], side="down", rx=17)
    # déclencheur
    c += '<circle cx="120" cy="438" r="20" fill="none" stroke="#fff" stroke-width="3"/><circle cx="120" cy="438" r="15" fill="#fff"/>'
    c += f'<text x="120" y="64" font-size="11" fill="#ffd60a" text-anchor="middle" font-weight="700">{T["photo"]}</text>'
    return phone(c)


def ip_type(T):
    c = '<rect x="10" y="10" width="220" height="460" fill="#f2f2f7"/>' + status(10, 230)
    c += f'<text x="26" y="72" font-size="13" font-weight="700" fill="#111">{T["favs"]}</text>'
    for k in range(4):
        c += f'<rect x="{28+k*48}" y="86" width="36" height="36" rx="9" fill="{GREYS[k]}"/>'
    kb, go = keyboard(10, 300, 220, 170, T["go"])
    c += '<rect x="10" y="252" width="220" height="48" fill="#f2f2f7"/>'
    c += '<rect x="20" y="260" width="200" height="32" rx="12" fill="#fff" stroke="#ccc"/>'
    c += f'<text x="30" y="280" font-size="9.3" fill="#111">{T["url_short"]}<tspan fill="{BLUE}">|</tspan></text>'
    c += kb
    c += tap_rect(20, 260, 200, 32, T["write_here"], side="up", rx=12)
    c += tap(go[0], go[1], 20, None)
    c += f'<text x="{go[0]-6}" y="{go[1]-30}" font-size="12" font-weight="800" fill="{RED}" text-anchor="middle">{T["then_here"]}</text>'
    return phone(c)


def ip_page(T, lang, style="classic"):
    c = app_shot(10, 10, 220, 380, lang)
    if style == "classic":
        c += '<rect x="10" y="384" width="220" height="86" fill="#f7f7f9"/>'
        c += '<rect x="20" y="390" width="200" height="28" rx="10" fill="#fff" stroke="#ddd"/>'
        c += f'<text x="120" y="408" font-size="10" fill="#111" text-anchor="middle">🔒 {T["host"]}</text>'
        y = 442
        c += f'<path d="M34 {y-6} L28 {y} L34 {y+6}" stroke="{BLUE}" stroke-width="2.2" fill="none"/>'
        c += f'<path d="M72 {y-6} L78 {y} L72 {y+6}" stroke="#bbb" stroke-width="2.2" fill="none"/>'
        c += share_icon(120, y + 1)
        c += f'<path d="M156 {y-7} q8 -3 10 0 v13 q-2 -3 -10 0z M176 {y-7} q-8 -3 -10 0" stroke="{BLUE}" stroke-width="1.8" fill="none"/>'
        c += f'<rect x="196" y="{y-7}" width="12" height="12" rx="2" stroke="{BLUE}" stroke-width="1.8" fill="none"/><rect x="200" y="{y-11}" width="12" height="12" rx="2" stroke="{BLUE}" stroke-width="1.8" fill="none"/>'
        c += tap(120, y - 1, 19, T["share_lbl"], side="up")
    else:
        c += '<rect x="10" y="384" width="220" height="86" fill="#d8f3ee"/>'
        y = 430
        c += f'<circle cx="34" cy="{y}" r="17" fill="#fff" opacity=".95"/><path d="M37 {y-6} L31 {y} L37 {y+6}" stroke="#111" stroke-width="2.2" fill="none"/>'
        c += f'<rect x="58" y="{y-17}" width="124" height="34" rx="17" fill="#fff" opacity=".95"/>'
        c += f'<text x="120" y="{y+4}" font-size="9.5" fill="#111" text-anchor="middle">{T["host"]}</text>'
        c += f'<circle cx="206" cy="{y}" r="17" fill="#fff" opacity=".95"/>' + dots_h(206, y)
        c += tap(206, y, 21, T["dots_lbl"], side="up")
    return phone(c)


def ip_menu26(T, lang):
    c = app_shot(10, 10, 220, 380, lang) + '<rect x="10" y="384" width="220" height="86" fill="#d8f3ee"/>' + dim(10, 10, 220, 460, .25)
    c += '<rect x="70" y="250" width="150" height="196" rx="18" fill="#fff"/>'
    rows = [T["m_share"], T["m_bookmark"], T["m_newtab"], T["m_find"], T["m_reader"]]
    for k, r in enumerate(rows):
        y = 270 + k * 36
        if k == 0:
            c += share_icon(90, y + 1, "#111", .8)
        else:
            c += f'<rect x="84" y="{y-6}" width="12" height="12" rx="3" fill="none" stroke="#111" stroke-width="1.5"/>'
        c += f'<text x="106" y="{y+4}" font-size="11" fill="#111">{r}</text>'
        if k < len(rows) - 1:
            c += f'<rect x="84" y="{y+17}" width="124" height=".8" fill="#ddd"/>'
    c += tap_rect(76, 254, 138, 32, T["tap"], side="up", rx=10)
    return phone(c)


def share_rows(T, x, y, w, rh=30):
    rows = [(T["s_copy"], "copy"), (T["s_reading"], "glasses"), (T["s_bookmark"], "book"), (T["s_fav"], "star"), (T["s_home"], "plus")]
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{rh*len(rows)}" rx="10" fill="#fff"/>'
    hl = None
    for k, (t, ic) in enumerate(rows):
        yy = y + k * rh
        out += f'<text x="{x+12}" y="{yy+rh/2+4}" font-size="10.5" fill="#111">{t}</text>'
        cx = x + w - 20
        if ic == "plus":
            out += f'<rect x="{cx-7}" y="{yy+rh/2-7}" width="14" height="14" rx="3.5" fill="none" stroke="#111" stroke-width="1.6"/><path d="M{cx} {yy+rh/2-4} v8 M{cx-4} {yy+rh/2} h8" stroke="#111" stroke-width="1.6"/>'
            hl = (x, yy, w, rh)
        else:
            out += f'<circle cx="{cx}" cy="{yy+rh/2}" r="6" fill="none" stroke="#111" stroke-width="1.5"/>'
        if k < len(rows) - 1:
            out += f'<rect x="{x+12}" y="{yy+rh-.5}" width="{w-12}" height=".8" fill="#ddd"/>'
    return out, hl


def ip_share(T, lang):
    c = app_shot(10, 10, 220, 460, lang) + dim(10, 10, 220, 460)
    c += '<rect x="10" y="150" width="220" height="330" rx="16" fill="#f2f2f7"/>'
    c += ic_app(22, 164, 34, 8)
    c += f'<text x="64" y="178" font-size="11" font-weight="700" fill="#111">{T["name"]}</text>'
    c += f'<text x="64" y="192" font-size="9" fill="#888">{T["host"]}</text>'
    c += '<circle cx="210" cy="176" r="10" fill="#e3e3e8"/><path d="M206 172 l8 8 M214 172 l-8 8" stroke="#888" stroke-width="1.6"/>'
    cols = ["#0a84ff", "#34c759", "#1e90ff", "#ffcc00"]
    for k, col in enumerate(cols):
        c += f'<circle cx="{40+k*52}" cy="232" r="19" fill="{col}"/><rect x="{28+k*52}" y="258" width="24" height="4" rx="2" fill="#bbb"/>'
    rows, hl = share_rows(T, 18, 280, 204, 30)
    c += rows
    c += tap_rect(*hl, T["tap"], side="down", rx=10)
    return phone(c)


def ip_add(T):
    c = '<rect x="10" y="10" width="220" height="460" fill="#f2f2f7"/>' + status(10, 230)
    c += f'<text x="22" y="62" font-size="10.5" fill="{BLUE}">{T["cancel"]}</text>'
    c += f'<text x="121" y="62" font-size="7.8" font-weight="700" fill="#111" text-anchor="middle">{T["add_title"]}</text>'
    c += f'<text x="216" y="62" font-size="11" font-weight="700" fill="{BLUE}" text-anchor="end">{T["add"]}</text>'
    c += '<rect x="18" y="86" width="204" height="76" rx="12" fill="#fff"/>'
    c += ic_app(28, 98, 52, 12)
    c += f'<text x="92" y="118" font-size="12" fill="#111">{T["name"]}</text><rect x="92" y="125" width="120" height=".8" fill="#ddd"/>'
    c += f'<text x="92" y="144" font-size="8.5" fill="#888">{T["host"]}</text>'
    c += '<rect x="18" y="172" width="204" height="34" rx="12" fill="#fff"/>'
    c += f'<text x="30" y="193" font-size="10" fill="#111">{T["webapp"]}</text>'
    c += '<rect x="182" y="180" width="32" height="18" rx="9" fill="#34c759"/><circle cx="205" cy="189" r="7.5" fill="#fff"/>'
    kb, _ = keyboard(10, 300, 220, 170, T["ok"])
    c += kb
    c += tap(198, 58, 22, T["tap"], side="down")
    return phone(c)


# ======================= iPad =======================

def pad_home(T, with_app=False):
    c = wallpaper(14, 14, 452, 312) + status(14, 466, y=30, dark=True)
    sp = {}
    if with_app:
        sp[(2, 2)] = (lambda x, y, s: ic_app(x, y, s), T["name"])
    c += grid(52, 50, 6, 3, 40, 66, 66, sp)
    c += '<rect x="130" y="266" width="220" height="52" rx="20" fill="#fff" opacity=".35"/>'
    c += grid(144, 272, 4, 1, 40, 50, 0, {(0, 0): (ic_safari, None)})
    if with_app:
        c += tap_rect(52 + 132 - 14, 50 + 132 - 8, 68, 68, T["tap"], side="up", rx=12)
    else:
        c += tap(164, 292, 28, T["safari_lbl"], side="up")
    return tablet(c)


def pad_bar(T, typed=False):
    c = '<rect x="14" y="14" width="452" height="46" fill="#f7f7f9"/>' + status(14, 466, y=26)
    y = 46
    c += f'<path d="M36 {y-6} L30 {y} L36 {y+6}" stroke="{BLUE}" stroke-width="2" fill="none"/><path d="M52 {y-6} L58 {y} L52 {y+6}" stroke="#bbb" stroke-width="2" fill="none"/>'
    c += f'<rect x="140" y="{y-11}" width="200" height="22" rx="8" fill="{"#fff" if typed else "#e8e8ed"}" stroke="{"#ccc" if typed else "none"}"/>'
    if typed:
        c += f'<text x="148" y="{y+4}" font-size="9" fill="#111">{T["url_short"]}<tspan fill="{BLUE}">|</tspan></text>'
    else:
        c += f'<text x="240" y="{y+4}" font-size="9.5" fill="#111" text-anchor="middle">🔒 {T["host"]}</text>'
    c += share_icon(410, y + 1, BLUE, .9)
    c += f'<path d="M432 {y-5} h10 M437 {y-10} v10" stroke="{BLUE}" stroke-width="2"/>'
    c += f'<rect x="448" y="{y-6}" width="10" height="10" rx="2" stroke="{BLUE}" stroke-width="1.6" fill="none"/>'
    return c


def pad_type(T):
    c = '<rect x="14" y="14" width="452" height="312" fill="#f2f2f7"/>' + pad_bar(T, typed=True)
    c += f'<text x="40" y="90" font-size="12" font-weight="700" fill="#111">{T["favs"]}</text>'
    for k in range(5):
        c += f'<rect x="{40+k*50}" y="100" width="36" height="36" rx="9" fill="{GREYS[k]}"/>'
    kb, go = keyboard(14, 196, 452, 130, T["go"])
    c += kb
    c += tap_rect(140, 35, 200, 22, None, rx=8)
    c += f'<rect x="{240-len(T["write_here"])*3.3-6}" y="66" width="{len(T["write_here"])*6.6+12}" height="24" rx="12" fill="{RED}"/><text x="240" y="82" font-size="12" font-weight="700" fill="#fff" text-anchor="middle">{T["write_here"]}</text>'
    c += tap(go[0], go[1], 18, None)
    c += f'<text x="{go[0]}" y="{go[1]-26}" font-size="12" font-weight="800" fill="{RED}" text-anchor="middle">{T["then_here"]}</text>'
    return tablet(c)


def pad_shot(lang, y=60):
    i = uid()
    return (f'<defs><clipPath id="{i}"><rect x="14" y="{y}" width="452" height="{326-y}"/></clipPath></defs>'
            f'<g clip-path="url(#{i})">' + use(lang + "-ipad", 14, y, 452, 452 * 820 / 1180) + '</g>')


def pad_page(T, lang):
    c = pad_shot(lang) + pad_bar(T)
    c += tap(410, 46, 16, T["share_lbl"], side="left", ly=92)
    return tablet(c)


def pad_share(T, lang):
    c = pad_shot(lang) + pad_bar(T) + dim(14, 14, 452, 312, .2)
    c += '<path d="M404 64 l8 -8 l8 8z" fill="#f2f2f7"/>'
    c += '<rect x="250" y="64" width="210" height="250" rx="14" fill="#f2f2f7"/>'
    c += ic_app(262, 76, 30, 7)
    c += f'<text x="300" y="89" font-size="10.5" font-weight="700" fill="#111">{T["name"]}</text><text x="300" y="101" font-size="8.5" fill="#888">{T["host"]}</text>'
    cols = ["#0a84ff", "#34c759", "#1e90ff", "#ffcc00"]
    for k, col in enumerate(cols):
        c += f'<circle cx="{280+k*48}" cy="134" r="15" fill="{col}"/>'
    rows, hl = share_rows(T, 258, 160, 194, 28)
    c += rows
    x, y, w, h = hl
    c += tap_rect(x, y, w, h, None, rx=10)
    lab = T["tap"]
    c += f'<rect x="{x-len(lab)*6.6-40}" y="{y+1}" width="{len(lab)*6.6+12}" height="26" rx="13" fill="{RED}"/><text x="{x-34}" y="{y+19}" font-size="12.5" font-weight="700" fill="#fff" text-anchor="end">{lab}</text><path d="M{x-28} {y+14} H{x-4}" stroke="{RED}" stroke-width="3"/>'
    return tablet(c)


def pad_add(T, lang):
    c = pad_shot(lang) + pad_bar(T) + dim(14, 14, 452, 312, .35)
    c += '<rect x="110" y="60" width="260" height="170" rx="14" fill="#f2f2f7"/>'
    c += f'<text x="124" y="86" font-size="10" fill="{BLUE}">{T["cancel"]}</text>'
    c += f'<text x="240" y="86" font-size="9" font-weight="700" fill="#111" text-anchor="middle">{T["add_title"]}</text>'
    c += f'<text x="356" y="86" font-size="10.5" font-weight="700" fill="{BLUE}" text-anchor="end">{T["add"]}</text>'
    c += '<rect x="122" y="102" width="236" height="66" rx="10" fill="#fff"/>'
    c += ic_app(132, 111, 46, 10)
    c += f'<text x="190" y="128" font-size="11" fill="#111">{T["name"]}</text><text x="190" y="152" font-size="8.5" fill="#888">{T["host"]}</text>'
    c += '<rect x="122" y="178" width="236" height="32" rx="10" fill="#fff"/>'
    c += f'<text x="132" y="198" font-size="9.5" fill="#111">{T["webapp"]}</text><rect x="318" y="186" width="30" height="16" rx="8" fill="#34c759"/><circle cx="340" cy="194" r="6.5" fill="#fff"/>'
    c += tap(340, 82, 20, T["tap"], side="right")
    return tablet(c)


# ======================= Android =======================

def an_home(T, with_app=False):
    c = wallpaper(10, 10, 220, 460, "android") + status(10, 230, y=28, dark=True, android=True)
    c += '<rect x="22" y="44" width="196" height="26" rx="13" fill="#fff" opacity=".85"/><text x="36" y="61" font-size="10" fill="#666">Google</text>'
    sp = {}
    if with_app:
        sp[(2, 3)] = (lambda x, y, s: ic_app(x, y, s, s / 2), T["name"])
    c += grid(26, 100, 4, 4, 38, 50, 64, sp, round_=True)
    c += grid(26, 400, 4, 1, 38, 50, 0, {(3, 0): (ic_chrome, None)}, round_=True)
    if with_app:
        c += tap_rect(26 + 100 - 14, 100 + 192 - 7, 66, 64, T["tap"], side="up", rx=12)
    else:
        c += tap(26 + 150 + 19, 419, 26, T["chrome_lbl"], side="up")
    return phone(c, android=True)


def an_bar(T, typed=False, url=None):
    c = '<rect x="10" y="10" width="220" height="62" fill="#fff"/>' + status(10, 230, y=28, android=True)
    y = 54
    c += f'<path d="M22 {y+4} v-7 l7 -6 l7 6 v7z" fill="none" stroke="#444" stroke-width="1.6"/>'
    c += f'<rect x="44" y="{y-13}" width="{150 if not typed else 166}" height="26" rx="13" fill="#eef1f6"/>'
    c += f'<text x="56" y="{y+4}" font-size="{9 if typed else 9.5}" fill="#222">{url or T["host"]}</text>'
    if not typed:
        c += f'<rect x="200" y="{y-7}" width="13" height="13" rx="2.5" stroke="#444" stroke-width="1.6" fill="none"/><text x="206.5" y="{y+3}" font-size="7" text-anchor="middle" fill="#444">1</text>'
        c += dots_v(222, y)
    return c


def an_type(T):
    c = '<rect x="10" y="10" width="220" height="460" fill="#fff"/>' + an_bar(T, typed=True, url=T["url_short"] + "|")
    for k in range(3):
        y = 100 + k * 36
        c += f'<circle cx="28" cy="{y}" r="6" fill="none" stroke="#999" stroke-width="1.5"/><rect x="44" y="{y-4}" width="{140-k*20}" height="8" rx="4" fill="#e3e6ec"/>'
    kb, go = keyboard(10, 300, 220, 170, "→", android=True)
    c += kb
    c += tap_rect(44, 41, 166, 26, None, rx=13)
    c += f'<rect x="{127-len(T["write_here"])*3.3-6}" y="200" width="{len(T["write_here"])*6.6+12}" height="26" rx="13" fill="{RED}"/><text x="127" y="218" font-size="12.5" font-weight="700" fill="#fff" text-anchor="middle">{T["write_here"]}</text><path d="M127 200 V70" stroke="{RED}" stroke-width="3"/>'
    c += tap(go[0], go[1], 20, None)
    c += f'<text x="{go[0]-6}" y="{go[1]-30}" font-size="12" font-weight="800" fill="{RED}" text-anchor="middle">{T["then_here"]}</text>'
    return phone(c, android=True)


def an_page(T, lang):
    c = app_shot(10, 72, 220, 398, lang) + an_bar(T)
    c += tap(222, 54, 15, T["dots_lbl"], side="left", ly=110)
    return phone(c, android=True)


def an_menu(T, lang):
    c = app_shot(10, 72, 220, 398, lang) + an_bar(T) + dim(10, 10, 220, 460, .15)
    c += '<rect x="76" y="36" width="150" height="300" rx="12" fill="#fff" stroke="#e6e6e6"/>'
    for k in range(5):
        c += f'<circle cx="{94+k*28}" cy="58" r="7" fill="none" stroke="#444" stroke-width="1.5"/>'
    rows = [T["a_newtab"], T["a_incog"], T["a_history"], T["a_downloads"], T["a_bookmarks"], T["a_share"], T["a_translate"], T["a_home"]]
    hl = None
    for k, r in enumerate(rows):
        y = 92 + k * 30
        c += f'<text x="90" y="{y+4}" font-size="10" fill="#222">{r}</text>'
        if k == 7:
            hl = y
    c += tap_rect(80, hl - 14, 142, 28, None, rx=8)
    lab = T["tap"]
    c += f'<rect x="{120-len(lab)*3.3-6}" y="{hl+40}" width="{len(lab)*6.6+12}" height="26" rx="13" fill="{RED}"/><text x="120" y="{hl+58}" font-size="12.5" font-weight="700" fill="#fff" text-anchor="middle">{lab}</text><path d="M120 {hl+40} V{hl+16}" stroke="{RED}" stroke-width="3"/>'
    return phone(c, android=True)


def an_install(T, lang):
    c = app_shot(10, 72, 220, 398, lang) + an_bar(T) + dim(10, 10, 220, 460, .45)
    c += '<rect x="24" y="160" width="192" height="150" rx="22" fill="#fff"/>'
    c += f'<text x="40" y="190" font-size="13" fill="#111" font-weight="600">{T["a_install_title"]}</text>'
    c += ic_app(40, 206, 38, 19)
    c += f'<text x="88" y="222" font-size="11" fill="#111">{T["name"]}</text><text x="88" y="238" font-size="8.5" fill="#777">{T["host"]}</text>'
    c += f'<text x="{186 - len(T["install"]) * 6.2 - 14}" y="291" font-size="11" fill="#1a73e8" text-anchor="end" font-weight="600">{T["cancel"]}</text>'
    c += f'<text x="193" y="291" font-size="11" fill="#1a73e8" text-anchor="end" font-weight="700">{T["install"]}</text>'
    wd = len(T["install"]) * 6.2 + 14
    c += tap_rect(200 - wd, 276, wd, 22, T["tap"], side="down", rx=11)
    return phone(c, android=True)


# ======================= 1er lancement =======================

def first_open(T, lang, which="home"):
    if which == "home":
        c = app_shot(10, 10, 220, 460, lang)
        c += tap_rect(19, 212, 202, 96, T["tap"], side="down", rx=18)
    else:
        i = uid()
        c = (f'<defs><clipPath id="{i}"><rect x="10" y="10" width="220" height="460"/></clipPath></defs>'
             f'<g clip-path="url(#{i})">' + use(lang + "-moi", 10, 10, 220, 460) + '</g>')
        c += tap_rect(28, 30, 184, 42, T["write_name"], side="down", rx=12)
        c += tap_rect(31, 399, 178, 47, None, rx=22)
        c += f'<rect x="{120-len(T["then_tap"])*3.3-6}" y="360" width="{len(T["then_tap"])*6.6+12}" height="26" rx="13" fill="{RED}"/><text x="120" y="378" font-size="12.5" font-weight="700" fill="#fff" text-anchor="middle">{T["then_tap"]}</text><path d="M120 386 V396" stroke="{RED}" stroke-width="3"/>'
    return phone(c)
