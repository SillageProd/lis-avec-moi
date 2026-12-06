import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mock
from screens import *
from textes import FR, NL

D = os.path.dirname(os.path.abspath(__file__))
mock.init(f"{D}/icone-180.png", {k: f"{D}/app-{k}.png" for k in ["fr", "nl", "fr-moi", "nl-moi", "fr-ipad", "nl-ipad"]})


def step(T, n, data, fig, kind="phone", extra=""):
    titre, txt, tip = data
    tiph = f'<p class="tip"><span>💡 {T["tip"]}</span> {tip}</p>' if tip else ""
    fin = " fin" if n == 6 and kind != "first" else ""
    return f'''<article class="step{fin} {kind}">
  <div class="txt">
    <div class="num"><span>{T["steps_word"]}</span>{n}</div>
    <h3>{titre}</h3>
    <p>{txt}</p>{tiph}{extra}
  </div>
  <figure class="fig {kind}">{fig}</figure>
</article>'''


def alt_box(T, title, p, figs):
    return f'''<div class="alt"><h4>{title}</h4><p>{p}</p><div class="altfigs">{"".join(f"<figure>{f}</figure>" for f in figs)}</div></div>'''


def page(T):
    L = T["lang"][:2]
    nm = T["name"]
    icon = f'data:image/png;base64,{mock.ICON}'
    chips = "".join(f"<li>✓ {c}</li>" for c in T["chips"])
    priv = "".join(f"<li>{p}</li>" for p in T["priv"])

    ip = T["iphone"]
    iphone = [
        step(T, 1, ip[0], ip_home(T)),
        step(T, 2, ip[1], ip_type(T), extra=alt_box(T, "📷 " + T["or_qr"], T["iphone_qr_p"], [ip_camera(T)])),
        step(T, 3, ip[2], ip_page(T, L), extra=alt_box(T, T["iphone_alt_h"], T["iphone_alt_p"], [ip_page(T, L, "26"), ip_menu26(T, L)])),
        step(T, 4, ip[3], ip_share(T, L)),
        step(T, 5, ip[4], ip_add(T)),
        step(T, 6, ip[5], ip_home(T, True)),
    ]
    pd = T["ipad"]
    ipad = [
        step(T, 1, pd[0], pad_home(T), "tab"),
        step(T, 2, pd[1], pad_type(T), "tab", extra=f'<p class="qr-mini">📷 <b>{T["or_qr"]}</b> : {T["iphone_qr_p"]}</p>'),
        step(T, 3, pd[2], pad_page(T, L), "tab"),
        step(T, 4, pd[3], pad_share(T, L), "tab"),
        step(T, 5, pd[4], pad_add(T, L), "tab"),
        step(T, 6, pd[5], pad_home(T, True), "tab"),
    ]
    an = T["android"]
    android = [
        step(T, 1, an[0], an_home(T)),
        step(T, 2, an[1], an_type(T), extra=f'<p class="qr-mini">📷 <b>{T["or_qr"]}</b> : {T["android_qr_p"]}</p>'),
        step(T, 3, an[2], an_page(T, L)),
        step(T, 4, an[3], an_menu(T, L)),
        step(T, 5, an[4], an_install(T, L)),
        step(T, 6, an[5], an_home(T, True)),
    ]
    fi = T["first"]
    first = [
        step(T, 1, fi[0], first_open(T, L, "home"), "first"),
        step(T, 2, fi[1], first_open(T, L, "form"), "first"),
    ]
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in T["faq"])

    def section(id_, h, steps, cls=""):
        return f'<section id="{id_}" class="device {cls}"><h2>{h}</h2>{"".join(steps)}<a class="haut" href="#top">↑ {T["top"]}</a></section>'

    apple = '<svg viewBox="0 0 24 24" width="34" height="34"><path fill="currentColor" d="M16.4 12.6c0-2.4 2-3.5 2-3.6-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.1-2.8.9-3.5.9s-1.8-.8-3-.8C6.9 7.3 5.4 8.2 4.6 9.7c-1.7 2.9-.4 7.2 1.2 9.6.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8s1.9.8 3.1.8c1.3 0 2.1-1.2 2.9-2.4.9-1.3 1.3-2.6 1.3-2.7 0 0-2.8-1-2.8-4zM14.1 5.5c.6-.8 1.1-1.8 1-2.9-.9 0-2.1.6-2.7 1.4-.6.7-1.1 1.8-1 2.8 1 .1 2.1-.5 2.7-1.3z"/></svg>'
    droid = '<svg viewBox="0 0 24 24" width="34" height="34"><path fill="currentColor" d="M17.6 9.5l1.7-3a.4.4 0 00-.7-.4l-1.8 3.1a10.6 10.6 0 00-9.6 0L5.4 6.1a.4.4 0 00-.7.4l1.7 3A9.9 9.9 0 001.5 17h21a9.9 9.9 0 00-4.9-7.5zM7 14.3a1 1 0 110-2 1 1 0 010 2zm10 0a1 1 0 110-2 1 1 0 010 2z"/></svg>'

    return f'''<!DOCTYPE html>
<html lang="{T["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T["title"]}</title>
<link rel="icon" href="{icon}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&family=Fredoka:wght@500;600;700&display=swap" rel="stylesheet">
<style>
:root{{--ciel:#d8f3ee;--encre:#243057;--douce:#5a6488;--cadre:#7176d6;--soleil:#ffb627;--orange:#ff8a3d;--vrai:#22b573;--faux:#f2545b}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--ciel);color:var(--encre);font:400 19px/1.55 Andika,system-ui,sans-serif}}
h1,h2,h3,h4,.num,.btn,summary{{font-family:Fredoka,system-ui,sans-serif}}
.wrap{{max-width:980px;margin:0 auto;padding:20px 16px 60px}}
header{{text-align:center;padding:18px 0 6px}}
header img{{width:96px;height:96px;border-radius:22px;box-shadow:0 6px 16px #24305733}}
h1{{font-size:clamp(30px,6vw,46px);margin:12px 0 4px;line-height:1.1}}
.sub{{font-size:20px;color:var(--douce);margin:0 auto;max-width:620px}}
.chips{{list-style:none;padding:0;margin:16px 0 0;display:flex;flex-wrap:wrap;gap:8px;justify-content:center}}
.chips li{{background:#fff;border-radius:99px;padding:6px 14px;font-weight:700;font-size:16px;color:var(--vrai)}}
.card{{background:#fff;border-radius:26px;padding:24px;margin:22px 0;box-shadow:0 4px 0 #24305718}}
.lien{{border:4px solid var(--cadre);display:grid;grid-template-columns:1fr auto;gap:24px;align-items:center}}
.lien h2,.priv h2{{margin:0 0 6px;font-size:28px}}
.lien .badge{{display:inline-block;background:var(--cadre);color:#fff;border-radius:99px;padding:2px 12px;font:600 15px Fredoka;margin-bottom:8px}}
.url-big{{display:block;font:700 clamp(18px,4.2vw,26px)/1.25 Fredoka;color:var(--cadre);word-break:break-all;background:#eef0ff;border-radius:16px;padding:12px 16px;margin:10px 0 14px;text-decoration:none}}
.btn{{display:inline-block;background:var(--orange);color:#fff;text-decoration:none;font-size:22px;font-weight:700;padding:14px 26px;border-radius:99px;box-shadow:0 5px 0 #c9621f}}
.qr{{text-align:center;max-width:240px}}
.qr svg{{display:block;margin:0 auto;border-radius:12px;border:3px solid #eee}}
.qr p{{font-size:15.5px;color:var(--douce);margin:8px 0 0;line-height:1.35}}
.priv{{border:4px solid var(--vrai);background:#f0fbf5}}
.priv h2::before{{content:"🔒 "}}
.priv ul{{margin:10px 0;padding-left:0;list-style:none}}
.priv li{{padding-left:34px;position:relative;margin:8px 0}}
.priv li::before{{content:"✓";position:absolute;left:0;top:0;width:24px;height:24px;border-radius:50%;background:var(--vrai);color:#fff;font:700 15px/24px Fredoka;text-align:center}}
.priv .note{{font-size:16px;color:var(--douce);margin:12px 0 0}}
.which h2{{margin:0;font-size:28px;text-align:center}}
.which>p{{text-align:center;margin:4px 0 16px;color:var(--douce)}}
.devices{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}}
.devices a{{display:flex;flex-direction:column;align-items:center;gap:4px;text-decoration:none;color:var(--encre);background:var(--ciel);border-radius:22px;padding:18px 10px;border:3px solid transparent;text-align:center}}
.devices a:hover{{border-color:var(--cadre)}}
.devices a div{{display:flex;flex-direction:column;align-items:inherit}}
.devices b{{font:700 24px Fredoka}}
.devices small{{font-size:14px;color:var(--douce);line-height:1.3}}
section.device{{margin-top:40px}}
section.device>h2{{font-size:clamp(28px,5vw,36px);text-align:center;background:var(--encre);color:#fff;border-radius:22px;padding:12px 16px;margin:0 0 18px}}
.step{{background:#fff;border-radius:26px;padding:22px;margin:0 0 18px;display:grid;grid-template-columns:1fr 250px;gap:24px;align-items:center;box-shadow:0 4px 0 #24305718;break-inside:avoid}}
.step.tab{{grid-template-columns:1fr 420px}}
.step.fin{{border:4px solid var(--vrai)}}
.num{{display:inline-flex;align-items:center;gap:8px;background:var(--soleil);color:var(--encre);border-radius:99px;padding:4px 18px 4px 14px;font-size:30px;font-weight:700;line-height:1.1}}
.num span{{font-size:15px;font-weight:600;text-transform:uppercase;letter-spacing:.05em}}
.fin .num{{background:var(--vrai);color:#fff}}
.step h3{{font-size:clamp(25px,4.5vw,32px);margin:12px 0 6px;line-height:1.15}}
.step p{{margin:6px 0}}
.url{{color:var(--cadre);word-break:break-all;background:#eef0ff;padding:1px 6px;border-radius:6px}}
.tip{{background:#fff6e0;border-radius:14px;padding:10px 14px;font-size:17px;margin-top:12px!important}}
.tip span{{font-weight:700}}
.qr-mini{{background:var(--ciel);border-radius:14px;padding:10px 14px;font-size:17px;margin-top:12px!important}}
.fig{{margin:0}}
.fig svg{{width:100%;height:auto;display:block}}
.alt{{margin-top:14px;background:var(--ciel);border-radius:18px;padding:14px}}
.alt h4{{margin:0 0 4px;font-size:20px}}
.alt p{{font-size:17px}}
.altfigs{{display:flex;gap:12px;margin-top:8px}}
.altfigs figure{{margin:0;flex:0 1 170px}}
.altfigs svg{{width:100%;height:auto;display:block}}
.v,.x{{display:inline-block;color:#fff;border-radius:8px;padding:0 9px;font-family:Fredoka}}
.v{{background:var(--vrai)}}.x{{background:var(--faux)}}
.end{{text-align:center;font-size:20px}}
details{{background:#fff;border-radius:18px;padding:14px 18px;margin:10px 0}}
summary{{font-size:20px;font-weight:600;cursor:pointer}}
details p{{margin:8px 0 0}}
.haut{{display:block;text-align:center;color:var(--douce);font-size:16px;margin-top:4px}}
.print{{text-align:center;margin:30px 0 0}}
.print button{{font:600 18px Fredoka;background:#fff;color:var(--encre);border:3px solid var(--encre);border-radius:99px;padding:10px 22px;cursor:pointer}}
footer{{text-align:center;color:var(--douce);font-size:15px;margin-top:24px}}
@media (max-width:720px){{
  body{{font-size:18px}}
  .lien{{grid-template-columns:1fr}}
  .qr{{margin:0 auto}}
  .step,.step.tab{{grid-template-columns:1fr;padding:18px}}
  .fig.phone,.fig.first{{max-width:270px;margin:0 auto}}
  .devices{{grid-template-columns:1fr}}
  .devices a{{flex-direction:row;justify-content:flex-start;gap:14px;padding:14px 18px;text-align:left}}
  .devices a div{{align-items:flex-start}}
  .devices a div{{display:flex;flex-direction:column}}
}}
@media print{{
  @page{{size:A4;margin:10mm}}
  *{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
  body{{background:#fff;font-size:13px;line-height:1.4}}
  .wrap{{max-width:none;padding:0}}
  header{{padding:0}} header img{{width:64px;height:64px}} h1{{font-size:30px;margin:6px 0 2px}} .sub{{font-size:15px}}
  .chips{{margin-top:8px}} .chips li{{font-size:12px;padding:3px 10px}}
  .card{{box-shadow:none;padding:14px 18px;margin:10px 0;break-inside:avoid}}
  .lien h2,.priv h2,.which h2{{font-size:21px}}
  .url-big{{font-size:19px;padding:8px 12px;margin:6px 0}}
  .qr svg{{width:140px;height:140px}} .qr p{{font-size:12px}}
  .priv li{{margin:4px 0}} .priv .note{{font-size:12px}}
  .devices a{{padding:8px}} .devices svg{{width:22px;height:22px}} .devices b{{font-size:17px}}
  section.device{{margin-top:0}}
  #iphone,#ipad,#android{{break-before:page}}
  #debut{{break-before:page}}
  section.device>h2{{font-size:22px;padding:6px 12px;margin-bottom:10px;border-radius:14px}}
  .step,details{{box-shadow:none;border:2px solid #dde3ea}}
  .step{{grid-template-columns:1fr 112px;padding:8px 16px;margin-bottom:8px;gap:16px;border-radius:18px}}
  .step.tab{{grid-template-columns:1fr 205px}}
  .step.fin{{border:3px solid var(--vrai)}}
  .step h3{{font-size:19px;margin:6px 0 2px}}
  .num{{font-size:17px;padding:2px 12px 2px 10px}} .num span{{font-size:11px}}
  .tip,.qr-mini,.alt p{{font-size:12px;padding:6px 10px}}
  .alt{{padding:8px;margin-top:8px}} .alt h4{{font-size:14px}} .altfigs figure{{flex-basis:78px}}
  .haut,.print,.btn{{display:none}}
  details{{break-inside:avoid;padding:8px 14px;margin:6px 0}} summary{{font-size:15px}}
  .end{{font-size:15px}}
}}
</style>
</head>
<body id="top">
{mock.symbols_for(L)}
<div class="wrap">
<header>
  <img src="{icon}" alt="">
  <h1>{T["title"]}</h1>
  <p class="sub">{T["subtitle"]}</p>
  <ul class="chips">{chips}</ul>
</header>

<div class="card lien">
  <div>
    <span class="badge">1</span>
    <h2>{T["link_h"]}</h2>
    <p>{T["link_p"]}</p>
    <a class="url-big" href="{T["url"]}">{T["url"].replace("https://", "")}</a>
    <a class="btn" href="{T["url"]}">{T["link_btn"]} →</a>
  </div>
  <div class="qr">{mock.qr_standalone(T["url"], 200)}<p>{T["qr_p"]}</p></div>
</div>

<div class="card priv">
  <h2>{T["priv_h"]}</h2>
  <ul>{priv}</ul>
  <p class="note">{T["priv_note"]}</p>
</div>

<div class="card which">
  <h2>{T["which_h"]}</h2>
  <p>{T["which_p"]}</p>
  <div class="devices">
    <a href="#iphone">{apple}<div><b>iPhone</b><small>{T["iphone_hint"]}</small></div></a>
    <a href="#ipad">{apple}<div><b>iPad</b><small>{T["ipad_hint"]}</small></div></a>
    <a href="#android">{droid}<div><b>Android</b><small>{T["android_hint"]}</small></div></a>
  </div>
</div>

{section("iphone", T["iphone_h"], iphone)}
{section("ipad", T["ipad_h"], ipad)}
{section("android", T["android_h"], android)}

<section id="debut" class="device">
  <h2>{T["first_h"]}</h2>
  {"".join(first)}
  <p class="card end">{T["first_end"]}</p>
</section>

<section id="faq" class="device">
  <h2>{T["faq_h"]}</h2>
  {faq}
</section>

<div class="print"><button onclick="document.querySelectorAll('details').forEach(d=>d.open=true);window.print()">🖨️ {T["pdf_btn"]}</button></div>
<footer>{nm} · © 2026 Sillage Prod</footer>
</div>
</body>
</html>'''


out = sys.argv[1] if len(sys.argv) > 1 else f"{D}/out"
os.makedirs(out, exist_ok=True)
for T, f in [(FR, "guide-fr.html"), (NL, "gids-nl.html")]:
    open(f"{out}/{f}", "w").write(page(T))
    print(f, len(open(f"{out}/{f}").read()) // 1024, "Ko")
