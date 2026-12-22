"""Makes index.html (Arabic) and en/index.html (English) from versions.json.

A new version: add it at the top of versions.json, put its pictures in img/ as <version>_<name>_ar.jpg and _en.jpg
(480 px wide), run `python build.py`, commit and push. "state": "all" (in every store), "play", "apple" or "soon".
"""
import html, json, os

T = {
 "ar": dict(dir="rtl", title="غيث: الجديد في كل إصدار", h1="ما الجديد في غيث", other="English", other_href="en/", root="",
   lead="غيث تطبيق للقرآن ومواقيت الصلاة والأذكار، بدون إعلانات. هنا تجد ما تغيّر في كل إصدار.",
   play="Google Play", apple="App Store", ask="اكتب لنا رأيك أو مشكلة", jump="الإصدارات",
   soon="قريبًا", on_play="على Google Play", on_apple="على App Store", on_all="في المتاجر",
   where="على Google Play الآن الإصدار 1.0.7، وعلى App Store الإصدار 1.0.5. الإصدارات من 1.0.8 إلى 1.1.2 تصل معًا في تحديث واحد.",
   privacy="الخصوصية", privacy_text="صلواتك وعلاماتك وملاحظاتك وموقعك تبقى على هاتفك. لا إعلانات ولا حسابات ولا تحليلات. هذه الصفحة أيضًا لا تجمع أي بيانات عنك.",
   policy="سياسة الخصوصية", close="نسأل الله أن يجعله صدقة جارية، ولا تنسونا من صالح دعائكم.", shots="صور من الإصدار ",
   huawei="AppGallery: قريبًا", dev="المطوّر", name="أحمد الجندي", role="مهندس برمجيات ومطوّر أندرويد", portfolio="معرض الأعمال", email="البريد الإلكتروني", others="تطبيقات أخرى على Google Play"),
 "en": dict(dir="ltr", title="Ghaith: what's new in each version", h1="What's new in Ghaith", other="العربية", other_href="../", root="../",
   lead="Ghaith is an app for the Quran, prayer times and adhkar, with no ads. This page lists what changed in each version.",
   play="Google Play", apple="App Store", ask="Send an idea or a problem", jump="Versions",
   soon="Coming soon", on_play="On Google Play", on_apple="On the App Store", on_all="In the stores",
   where="Google Play has version 1.0.7 now, and the App Store has 1.0.5. Versions 1.0.8 to 1.1.2 arrive together in one update.",
   privacy="Privacy", privacy_text="Your prayers, bookmarks, notes and location stay on your phone. No ads, no accounts, no analytics. This page collects nothing about you either.",
   policy="Privacy policy", close="May Allah make it a lasting charity. Please remember us in your duas.", shots="Pictures of version ",
   huawei="AppGallery: coming soon", dev="Developer", name="Ahmed El Gendy", role="Software engineer and Android developer", portfolio="Portfolio", email="Email", others="Other apps on Google Play"),
}
PLAY = "https://play.google.com/store/apps/details?id=com.sagendy.ghaith"
APPLE = "https://apps.apple.com/app/id6846068490"
FORM = "https://forms.gle/tyzg1H7dpSLF4vVm9"
POLICY = "https://sites.google.com/view/appghaith/"
OTHERS = "https://play.google.com/store/apps/dev?id=8927498897955912153"
PORTFOLIO = "https://ahmed.sagendy.com"
LINKEDIN = "https://linkedin.com/in/ahmed-elgendy56"
GITHUB = "https://github.com/Ahmed-El-Gendy"
EMAIL = "ahmed.abdulkader.elgendy@gmail.com"
HERE = os.path.dirname(os.path.abspath(__file__))
versions = json.load(open(os.path.join(HERE, "versions.json"), encoding="utf-8"))
e = html.escape

def section(v, lang, i):
    t, root = T[lang], T[lang]["root"]
    state = {"soon": t["soon"], "play": t["on_play"], "apple": t["on_apple"], "all": t["on_all"]}[v["state"]]
    shots = "".join(
        f'<figure><img src="{root}img/{v["v"]}_{name}_{lang}.jpg" alt="{e(ar if lang == "ar" else en)}" width="480" height="1067" loading="lazy">'
        f'<figcaption>{e(ar if lang == "ar" else en)}</figcaption></figure>' for name, ar, en in v["shots"])
    row = f'<div class="shots" tabindex="0" role="group" aria-label="{e(t["shots"])}{v["v"]}">{shots}</div>' if shots else ""
    items = "".join(f"<li>{e(x[lang])}</li>" for x in v["items"])
    return (f'<section class="band{" mint" if i % 2 else ""}" id="v{v["v"].replace(".", "")}"><div class="in">'
            f'<p class="tag"><b dir="ltr">{v["v"]}</b><span class="{"wait" if v["state"] == "soon" else "out"}">{e(state)}</span></p>'
            f'<h2>{e(v["title"][lang])}</h2><ul>{items}</ul>{row}</div></section>')

def page(lang):
    t, root = T[lang], T[lang]["root"]
    links = "".join(f'<a href="#v{v["v"].replace(".", "")}" dir="ltr">{v["v"]}</a>' for v in versions)
    body = "".join(section(v, lang, i) for i, v in enumerate(versions))
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{t['dir']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t['title'])}</title><meta name="description" content="{e(t['lead'])}">
<meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['lead'])}">
<meta property="og:image" content="https://ahmed-el-gendy.github.io/ghaith-app/img/icon.png">
<link rel="icon" href="{root}img/icon.png"><link rel="alternate" hreflang="{'en' if lang == 'ar' else 'ar'}" href="{t['other_href']}">
<link rel="preload" href="{root}fonts/regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}style.css"></head><body>
<header class="band top"><div class="in">
<div class="bar"><img src="{root}img/icon.png" alt="" width="56" height="56"><a class="lang" href="{t['other_href']}" lang="{'en' if lang == 'ar' else 'ar'}">{t['other']}</a></div>
<h1>{e(t['h1'])}</h1><p>{e(t['lead'])}</p><p class="where">{e(t['where'])}</p>
<div class="get"><a href="{PLAY}">{t['play']}</a><a href="{APPLE}">{t['apple']}</a><span>{t['huawei']}</span></div>
<nav aria-label="{e(t['jump'])}">{links}<a href="#developer">{e(t['dev'])}</a></nav></div></header>
<main>{body}</main>
<section class="band dev" id="developer"><div class="in"><img src="{root}img/developer.jpg" alt="" width="148" height="148" loading="lazy">
<div><p class="role">{e(t['dev'])}</p><h2>{e(t['name'])}</h2><p>{e(t['role'])}</p>
<p class="links"><a href="{PORTFOLIO}">{e(t['portfolio'])}</a><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a><a href="mailto:{EMAIL}">{e(t['email'])}</a><a href="{OTHERS}">{e(t['others'])}</a></p></div></div></section>
<footer class="band foot"><div class="in"><h2>{e(t['privacy'])}</h2><p>{e(t['privacy_text'])}</p>
<p><a href="{POLICY}">{e(t['policy'])}</a> &nbsp; <a href="{FORM}">{e(t['ask'])}</a></p><p>{e(t['close'])}</p></div></footer>
</body></html>
"""

os.makedirs(os.path.join(HERE, "en"), exist_ok=True)
for lang, out in (("ar", "index.html"), ("en", "en/index.html")):
    open(os.path.join(HERE, out), "w", encoding="utf-8", newline="\n").write(page(lang))
missing = [f'{v["v"]}_{s[0]}_{l}.jpg' for v in versions for s in v["shots"] for l in T if not os.path.exists(os.path.join(HERE, "img", f'{v["v"]}_{s[0]}_{l}.jpg'))]
print("pictures missing:", missing or "none")
