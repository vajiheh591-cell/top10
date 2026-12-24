#!/usr/bin/env python3
"""سازنده سایت تاپ ۱۰ تهران.  python build.py  (نسخه واقعی)  |  python build.py --demo  (پیش‌نمایش)"""
import csv, html, json, os, shutil, sys, datetime, urllib.parse
from pathlib import Path

ROOT = Path(__file__).parent
DEMO = "--demo" in sys.argv
FORM_URL = os.environ.get("FORM_URL", "")
MAPS_KEY = os.environ.get("MAPS_KEY", "")
CONTACT = os.environ.get("CONTACT", "")
SITE_URL = os.environ.get("SITE_URL", "https://example.com").rstrip("/")
OUT = ROOT / ("preview" if DEMO else "site")
FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
e = lambda s: html.escape(str(s or ""), quote=True)
fa = lambda s: str(s).translate(FA)

CSS = """
:root{--bg:#eef6f6;--card:#ffffff;--ink:#13254a;--mute:#53637f;--sign:#0c6e7a;--deep:#17245c;--gold:#f2b33d;--goldink:#4a3100;--edge:#b9d6d8;--line:#d3e6e7;--warn:#ffe7a3;--warnink:#4a3600;--shade:rgba(19,45,80,.18)}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0b1426;--card:#152340;--ink:#eaf2ff;--mute:#a1b2d0;--edge:#0a1a30;--line:#27395e;--warn:#4a3b10;--warnink:#ffe7a3;--shade:rgba(0,0,0,.45);color-scheme:dark}}
:root[data-theme=dark]{--bg:#0b1426;--card:#152340;--ink:#eaf2ff;--mute:#a1b2d0;--edge:#0a1a30;--line:#27395e;--warn:#4a3b10;--warnink:#ffe7a3;--shade:rgba(0,0,0,.45);color-scheme:dark}
*{box-sizing:border-box}
body{color:var(--ink);font-family:Vazirmatn,Tahoma,sans-serif;font-size:16px;line-height:2;margin:0;min-height:100vh;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%2780%27%20height%3D%2780%27%3E%3Cg%20fill%3D%27none%27%20stroke%3D%27%2319a7a0%27%20stroke-opacity%3D%27.13%27%3E%3Cpath%20d%3D%27M40%204%2052%2028%2076%2040%2052%2052%2040%2076%2028%2052%204%2040%2028%2028Z%27/%3E%3Cpath%20d%3D%27M16%2016h48v48H16z%27/%3E%3C/g%3E%3C/svg%3E"),radial-gradient(900px 500px at 100% 0,rgba(25,167,160,.22),transparent),radial-gradient(800px 500px at 0 40%,rgba(242,179,61,.16),transparent),var(--bg)}
.wrap{max-width:780px;margin:auto;padding-block:18px;padding-inline:16px}
a{color:inherit}
nav{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:16px;font-weight:700}
nav a{text-decoration:none;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:4px 16px;box-shadow:0 3px 0 var(--edge)}
.plate{color:#fff;border-radius:22px;padding:34px 24px 64px;margin-bottom:22px;text-align:center;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%20760%20120%27%20preserveAspectRatio%3D%27xMidYMax%20slice%27%3E%3Cpath%20fill%3D%27%23fff%27%20fill-opacity%3D%27.14%27%20d%3D%27M0%20120V84h40V66h30v30h26V54h38v42h30V72h44v24h40V60h22v36h50V80h36v20h24l12-60h-10l6-12h6V4h4v24h6l6%2012h-10l12%2060h30V62h34v34h28V76h46v20h30V52h36v44h40V70h44v26h40V64h34v56Z%27/%3E%3C/svg%3E") bottom/cover no-repeat,linear-gradient(135deg,#17245c,#0c6e7a 60%,#15948c);box-shadow:0 8px 0 #0a3f57,0 22px 40px var(--shade)}
.plate h1{margin:0;font-size:clamp(1.5rem,6vw,2.3rem);font-weight:800;line-height:1.7;text-wrap:balance;text-shadow:0 3px 0 rgba(0,0,0,.25)}
.plate p{margin:6px 0 0;opacity:.92}
.demo{background:var(--warn);color:var(--warnink);border-radius:12px;padding:8px 14px;margin-block:14px}
.item{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px;margin-block:20px;display:flex;gap:16px;box-shadow:0 6px 0 var(--edge),0 16px 28px var(--shade);transition:transform .25s,box-shadow .25s}
.item:hover{transform:perspective(900px) rotateX(2deg) translateY(-5px);box-shadow:0 10px 0 var(--edge),0 26px 40px var(--shade)}
.num{flex:none;width:54px;height:54px;border-radius:50%;display:grid;place-items:center;font-size:1.4rem;font-weight:800;color:var(--goldink);background:radial-gradient(circle at 35% 30%,#ffe9ad,var(--gold) 65%,#d38f14);box-shadow:0 5px 0 #a86f0c,0 8px 14px var(--shade)}
.item div{min-width:0}.item h2,.item h3{margin:0;font-size:1.15rem}
.meta{color:var(--mute);font-size:.9rem}
.ad{border:1px solid var(--line);border-radius:4px;padding:0 8px;font-size:.75rem}
form{display:grid;gap:12px;background:var(--card);border-radius:18px;padding:18px;box-shadow:0 6px 0 var(--edge),0 16px 28px var(--shade)}
label{display:grid;font-weight:700}label.chk{display:flex;gap:8px;font-weight:400}
input:not([type=checkbox]),textarea{font:inherit;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:8px;min-width:0}
button,.btn{display:inline-block;font:inherit;font-weight:700;color:#fff;background:linear-gradient(135deg,#0c6e7a,#17245c);border:0;border-radius:12px;padding:9px 20px;text-decoration:none;cursor:pointer;box-shadow:0 5px 0 #0a2f45;transition:transform .15s,box-shadow .15s}
button:active,.btn:active{transform:translateY(4px);box-shadow:0 1px 0 #0a2f45}
a:focus-visible,button:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
#out{white-space:pre-wrap}
iframe{width:100%;height:420px;border:0;border-radius:16px;box-shadow:0 12px 30px var(--shade)}
footer{color:var(--mute);font-size:.85rem;margin-top:36px;border-top:1px solid var(--line);padding-top:12px}
@media(prefers-reduced-motion:reduce){*{transition:none!important}.item:hover{transform:none}}
"""

def read_csv(name):
    with open(ROOT / ("demo" if DEMO else "data") / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def layout(title, desc, path, body, ld=None):
    robots = '<meta name="robots" content="noindex">' if DEMO else ""
    ld_tag = ""
    if ld:
        ld_tag = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("<", "\\u003c") + "</script>"
    banner = '<div class="demo">پیش‌نمایش: همه کسب‌وکارها، نشانی‌ها و شماره‌ها ساختگی و فقط نمونه‌اند.</div>' if DEMO else ""
    return f"""<!doctype html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{robots}
<link rel="canonical" href="{SITE_URL}/{path}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;700;800&display=swap">
<style>{CSS}</style>{ld_tag}</head><body><div class="wrap" dir="rtl">
<nav><a href="index.html">تاپ ۱۰ تهران</a> · <a href="about.html">روش انتخاب</a> · <a href="register.html">ثبت کسب‌وکار</a></nav>
{banner}{body}
<footer>رتبه‌بندی بر پایه معیارهای اعلام‌شده است. موارد تبلیغاتی با برچسب «آگهی» مشخص می‌شوند. برای اصلاح یا حذف اطلاعات با ما تماس بگیرید.</footer>
</div></body></html>"""

def register_body():
    fields = [("name", "نام کسب‌وکار"), ("category", "نوع شغل"), ("district", "منطقه تهران (۱ تا ۲۲)"), ("address", "نشانی"), ("phone", "تلفن کاری")]
    inputs = "".join(f'<label>{t}<input id="{k}" name="{k}" required></label>' for k, t in fields)
    action = FORM_URL if FORM_URL and not DEMO else ""
    contact = f"<p>متن را به این نشانی بفرستید: <bdi dir='ltr'>{e(CONTACT)}</bdi></p>" if CONTACT else "<p>متن را کپی کنید و برای مدیر سایت بفرستید.</p>"
    return f"""<header class="plate"><h1>ثبت کسب‌وکار</h1><p>ثبت و اصلاح اطلاعات رایگان است</p></header>
<form id="f" method="post" action="{e(action)}">{inputs}
<label>خدمات و سابقه<textarea id="notes" name="notes" rows="4" required></textarea></label>
<label class="chk"><input type="checkbox" id="ok" name="consent" required>مالک یا نماینده این کسب‌وکار هستم و با انتشار این اطلاعات موافقم.</label>
<button>{"ارسال" if action else "ساخت متن درخواست"}</button></form>
<div id="res" hidden>{contact}<div class="item"><div id="out"></div></div><button type="button" id="cp">کپی متن</button></div>
<script>
(function(){{
var f=document.getElementById('f'),out=document.getElementById('out');
if(f.getAttribute('action'))return;
f.addEventListener('submit',function(ev){{ev.preventDefault();
out.textContent=Array.prototype.map.call(f.querySelectorAll('input:not([type=checkbox]),textarea'),function(i){{return i.parentNode.firstChild.textContent+': '+i.value}}).join('\\n')+'\\nموافقت با انتشار: بله';
document.getElementById('res').hidden=false}});
document.getElementById('cp').addEventListener('click',function(){{
var sel=function(){{getSelection().selectAllChildren(out)}};
if(navigator.clipboard)navigator.clipboard.writeText(out.textContent).catch(sel);else sel()}})
}})();
</script>"""

def map_block(p):
    q = f"{p['category']} منطقه {p['district']} تهران"
    link = "https://www.google.com/maps/search/?" + urllib.parse.urlencode({"api": 1, "query": q})
    frame = ""
    if MAPS_KEY and not DEMO:
        src = "https://www.google.com/maps/embed/v1/search?" + urllib.parse.urlencode({"key": MAPS_KEY, "q": q, "language": "fa"})
        frame = f'<iframe src="{e(src)}" title="{e(q)}" loading="lazy" allowfullscreen referrerpolicy="no-referrer-when-downgrade"></iframe>'
    return f'<h2>{e(q)} روی نقشه</h2>{frame}<p><a class="btn" target="_blank" rel="noopener" href="{e(link)}">دیدن فهرست و امتیازها در Google Maps</a></p>'

def main():
    businesses, pages = read_csv("businesses.csv"), read_csv("pages.csv")
    today = datetime.date.today().isoformat()
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    published = []
    for p in pages:
        cfile = ROOT / "content" / f"{p['slug']}.json"
        content = json.loads(cfile.read_text(encoding="utf-8")) if cfile.exists() else {}
        if not DEMO and not (content.get("approved") is True and p["date"] <= today):
            continue
        rows = [b for b in businesses if b["district"] == p["district"] and b["category"] == p["category"]
                and (DEMO or b["sample"] != "1")]
        rows.sort(key=lambda b: -float(b["score"] or 0))
        rows = rows[:10]
        title = p["title"]
        if len(rows) < 10:
            title = f"راهنمای {p['category']} در منطقه {fa(p['district'])} تهران"
        p["title"] = title
        cards, elements = [], []
        for i, b in enumerate(rows, 1):
            ad = ' <span class="ad">آگهی</span>' if b.get("sponsored") == "1" else ""
            text = content.get("items", {}).get(b["id"], b["notes"])
            cards.append(f"""<article class="item"><span class="num">{fa(i)}</span><div>
<h2>{e(b['name'])}{ad}</h2><p>{e(text)}</p>
<p class="meta">نشانی: {e(b['address'])}<br>تلفن: <bdi dir="ltr">{e(fa(b['phone']))}</bdi><br>تاریخ بررسی: {e(fa(b['checked_on']))}</p></div></article>""")
            elements.append({"@type": "ListItem", "position": i, "item": {"@type": "LocalBusiness", "name": b["name"],
                             "address": b["address"], "telephone": b["phone"]}})
        intro = content.get("intro", "")
        desc = content.get("description") or p["title"]
        path = f"{p['slug']}.html"
        body = f"""<header class="plate"><h1>{e(p['title'])}</h1><p>منطقه {fa(p['district'])} تهران · {e(p['category'])}</p></header>
<p style="white-space:pre-line">{e(intro)}</p>{''.join(cards)}{map_block(p)}"""
        ld = None if DEMO or not elements else {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": elements}
        (OUT / path).write_text(layout(p["title"], desc, path, body, ld), encoding="utf-8")
        published.append((p, path, len(rows)))

    links = "".join(f'<article class="item"><span class="num">{fa(p["district"])}</span><div><h2><a href="{path}">{e(p["title"])}</a></h2>'
                    f'<p class="meta">منطقه {fa(p["district"])} · {e(p["category"])} {" · " + fa(n) + " مورد" if n else ""}</p></div></article>'
                    for p, path, n in published) or "<p>هنوز صفحه‌ای منتشر نشده است.</p>"
    (OUT / "index.html").write_text(layout("تاپ ۱۰ تهران: راهنمای کسب‌وکارهای محله", "فهرست منتخب آرایشگاه‌ها، مکانیک‌ها و مشاغل دیگر در مناطق تهران", "index.html",
        f'<header class="plate"><h1>تاپ ۱۰ تهران</h1><p>منتخب کسب‌وکارهای هر منطقه، با نشانی و تلفن</p></header>{links}'), encoding="utf-8")
    (OUT / "about.html").write_text(layout("روش انتخاب | تاپ ۱۰ تهران", "معیارهای رتبه‌بندی", "about.html",
        """<header class="plate"><h1>روش انتخاب</h1></header>
<p>امتیاز هر کسب‌وکار از ۱۰۰: تأیید تلفن و نشانی (۲۰)، سابقه فعالیت (۲۰)، تنوع و شفافیت خدمات و قیمت (۳۰)، نظر مشتریانی که خودمان جمع کرده‌ایم (۳۰).</p>
<p>متن‌ها با کمک هوش مصنوعی نوشته و پیش از انتشار توسط انسان بازبینی می‌شوند. پول در امتیاز اثری ندارد.</p>"""), encoding="utf-8")
    (OUT / "register.html").write_text(layout("ثبت کسب‌وکار | تاپ ۱۰ تهران", "ثبت یا اصلاح اطلاعات کسب‌وکار", "register.html", register_body()), encoding="utf-8")
    urls = ["index.html", "about.html", "register.html"] + [path for _, path, _ in published]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{SITE_URL}/{u}</loc></url>" for u in urls) + "</urlset>", encoding="utf-8")
    (OUT / "robots.txt").write_text("User-agent: *\n" + ("Disallow: /\n" if DEMO else f"Allow: /\nSitemap: {SITE_URL}/sitemap.xml\n"), encoding="utf-8")
    print(f"{len(published)} صفحه در {OUT.name}/ ساخته شد")

if __name__ == "__main__":
    main()
