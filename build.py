"""Makes the website in Arabic and English.

index.html, en/index.html                      what Ghaith does (features.json, questions.json)
whats-new/index.html, en/whats-new/index.html  what changed in each version (versions.json)

A new version: add it at the top of versions.json, put its pictures in img/ as <version>_<name>_ar.jpg and _en.jpg
(480 px wide), run `python build.py`, commit and push. "state": "all" (in every store), "play", "apple" or "soon".
A new feature: add it to features.json with pictures img/f_<name>_ar.jpg and _en.jpg. "android": true gives it the
label "On Android now, on iPhone soon"; remove it when the App Store has the version, and correct "where" and "note" below.
"""
import html, json, os

T = {
 "ar": dict(dir="rtl", other="English", title="غيث: القرآن ومواقيت الصلاة والأذكار", h1="غيث",
   lead="القرآن ومواقيت الصلاة والأذكار في تطبيق واحد، مجاني وبدون إعلانات، ويعمل بدون إنترنت.",
   news_title="الجديد في غيث: كل إصدار وما تغيّر فيه", news_h1="الجديد في غيث", news_lead="ما تغيّر في كل إصدار، من الأحدث إلى الأقدم.",
   play="Google Play", apple="App Store", huawei="AppGallery: قريبًا", ask="اكتب لنا رأيك أو مشكلة",
   about="عن غيث", features="ماذا يفعل غيث؟", news="الجديد", questions="أسئلة", dev="المطوّر", versions="الإصدارات", next="على أندرويد الآن، وقريبًا على آيفون",
   soon="قريبًا", on_play="على Google Play", on_apple="على App Store", on_all="في المتاجر",
   where="على Google Play الآن الإصدار 1.1.2، وعلى App Store الإصدار 1.0.5. يصل الجديد إلى آيفون في تحديث واحد قريبًا.",
   note="الإصدار 1.1.2 متاح الآن على Google Play، والصور منه. ما عليه علامة «قريبًا على آيفون» لم يصل إلى آيفون بعد.",
   newest="أحدث إصدار", all_news="كل ما تغيّر في كل إصدار",
   privacy="الخصوصية", privacy_text="صلواتك وعلاماتك وملاحظاتك وموقعك تبقى على هاتفك. لا إعلانات ولا حسابات ولا تحليلات. وهذا الموقع لا يجمع أي بيانات عنك.",
   policy="سياسة الخصوصية", close="نسأل الله أن يجعله صدقة جارية، ولا تنسونا من صالح دعائكم.", shots="صور: ",
   name="أحمد الجندي", role="مهندس برمجيات ومطوّر تطبيقات الهواتف", portfolio="معرض الأعمال", email="البريد الإلكتروني", others="تطبيقات أخرى على Google Play"),
 "en": dict(dir="ltr", other="العربية", title="Ghaith: Quran, prayer times and adhkar", h1="Ghaith",
   lead="The Quran, prayer times and adhkar in one app. Free, with no ads, and it works without internet.",
   news_title="What's new in Ghaith: every version", news_h1="What's new in Ghaith", news_lead="What changed in each version, newest first.",
   play="Google Play", apple="App Store", huawei="AppGallery: coming soon", ask="Send an idea or a problem",
   about="About Ghaith", features="What does Ghaith do?", news="What's new", questions="Questions", dev="Developer", versions="Versions", next="On Android now, on iPhone soon",
   soon="Coming soon", on_play="On Google Play", on_apple="On the App Store", on_all="In the stores",
   where="Google Play has version 1.1.2 now, and the App Store has 1.0.5. The new features come to iPhone soon, in one update.",
   note="Version 1.1.2 is now on Google Play, and the pictures are from it. Parts with the label “on iPhone soon” are not on iPhone yet.",
   newest="Newest version", all_news="Everything that changed in each version",
   privacy="Privacy", privacy_text="Your prayers, bookmarks, notes and location stay on your phone. No ads, no accounts, no analytics. This website collects nothing about you either.",
   policy="Privacy policy", close="May Allah make it a lasting charity. Please remember us in your duas.", shots="Pictures: ",
   name="Ahmed El Gendy", role="Software engineer and mobile app developer", portfolio="Portfolio", email="Email", others="Other apps on Google Play"),
}
SITE = "https://ahmed-el-gendy.github.io/ghaith-app/"
PLAY = "https://play.google.com/store/apps/details?id=com.sagendy.ghaith"
APPLE = "https://apps.apple.com/app/id6846068490"
FORM = "https://forms.gle/tyzg1H7dpSLF4vVm9"
POLICY = "https://sites.google.com/view/appghaith/"
OTHERS = "https://play.google.com/store/apps/dev?id=8927498897955912153"
PORTFOLIO = "https://ahmed.sagendy.com"
LINKEDIN = "https://linkedin.com/in/ahmed-elgendy56"
GITHUB = "https://github.com/Ahmed-El-Gendy"
EMAIL = "ahmed.abdulkader.elgendy@gmail.com"
# The widgets, drawn by the app itself: file, width, height
WIDGETS = {"ar": [("w_next_ar", 520, 340), ("w_times_ar", 520, 446), ("w_tracker_ar", 520, 323)], "en": [("w_next_en", 919, 525)]}
HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda name: json.load(open(os.path.join(HERE, name), encoding="utf-8"))
versions, features, questions = load("versions.json"), load("features.json"), load("questions.json")
e = html.escape
needed = set()

def picture(root, name, text, h):
    needed.add(name)
    return (f'<figure><img src="{root}img/{name}.jpg" alt="{e(text)}" width="480" height="{h}" loading="lazy">'
            f'<figcaption>{e(text)}</figcaption></figure>')

def row(label, figures):
    return f'<div class="shots" tabindex="0" role="group" aria-label="{e(label)}">{"".join(figures)}</div>' if figures else ""

def feature(f, lang, i):
    t, root = T[lang], "" if lang == "ar" else "../"
    figs = [picture(root, f"f_{n}_{lang}", ar if lang == "ar" else en, 1037) for n, ar, en in f["shots"]]
    if f.get("widgets"):
        side = '<div class="widgets">' + "".join(
            f'<img src="{root}img/{n}.png" alt="" width="{w}" height="{h}" loading="lazy">' for n, w, h in WIDGETS[lang]) + "</div>"
    else:
        side = row(t["shots"] + f["title"][lang], figs)
    chip = f'<p class="tag"><span class="wait">{e(t["next"])}</span></p>' if f.get("android") else ""
    points = "".join(f"<li>{e(p[lang])}</li>" for p in f["points"])
    return (f'<section class="band{" mint" if i % 2 else ""}" id="{f["id"]}"><div class="in feature n{len(figs)}">'
            f'<div class="words">{chip}<h2>{e(f["title"][lang])}</h2><p>{e(f["text"][lang])}</p><ul>{points}</ul></div>{side}</div></section>')

def version(v, lang, i):
    t, root = T[lang], "../" if lang == "ar" else "../../"
    state = {"soon": t["soon"], "play": t["on_play"], "apple": t["on_apple"], "all": t["on_all"]}[v["state"]]
    figs = [picture(root, f'{v["v"]}_{n}_{lang}', ar if lang == "ar" else en, 1067) for n, ar, en in v["shots"]]
    items = "".join(f"<li>{e(x[lang])}</li>" for x in v["items"])
    return (f'<section class="band{" mint" if i % 2 else ""}" id="v{v["v"].replace(".", "")}"><div class="in">'
            f'<p class="tag"><b dir="ltr">{v["v"]}</b><span class="{"wait" if v["state"] == "soon" else "out"}">{e(state)}</span></p>'
            f'<h2>{e(v["title"][lang])}</h2><ul>{items}</ul>{row(t["shots"] + v["v"], figs)}</div></section>')

def frame(lang, news, header, main):
    """The parts that both pages have. [news]: the What's new page."""
    t, o = T[lang], "en" if lang == "ar" else "ar"
    root = ("" if lang == "ar" else "../") + ("../" if news else "")
    base = {"ar": "", "en": "en/"}
    here, there = ("whats-new/" if news else ""), root + base[o] + ("whats-new/" if news else "")
    home, new = root + base[lang], root + base[lang] + "whats-new/"
    title, lead = (t["news_title"], t["news_lead"]) if news else (t["title"], t["lead"])
    tabs = "".join(f'<a href="{href or "./"}"{" aria-current=page" if on else ""}>{e(x)}</a>' for href, x, on in ((home, t["about"], not news), (new, t["news"], news)))
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{t['dir']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(lead)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(lead)}">
<meta property="og:image" content="{SITE}img/icon.png"><link rel="canonical" href="{SITE}{base[lang]}{here}">
<link rel="icon" href="{root}img/icon.png"><link rel="alternate" hreflang="{o}" href="{SITE}{base[o]}{here}">
<link rel="preload" href="{root}fonts/regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}style.css"></head><body>
<header class="band top"><div class="in">
<div class="bar"><img src="{root}img/icon.png" alt="" width="48" height="48"><div class="tabs">{tabs}</div><a class="lang" href="{there or './'}" lang="{o}">{t['other']}</a></div>
{header}</div></header>
<main>{main}</main>
<footer class="band foot"><div class="in"><h2>{e(t['privacy'])}</h2><p>{e(t['privacy_text'])}</p>
<p class="links"><a href="{POLICY}">{e(t['policy'])}</a><a href="{FORM}">{e(t['ask'])}</a></p><p>{e(t['close'])}</p></div></footer>
</body></html>
"""

def home(lang):
    t, root, newest = T[lang], "" if lang == "ar" else "../", versions[0]
    links = "".join(f'<a href="#{f["id"]}">{e(f["title"][lang])}</a>' for f in features if f["id"] != "more")
    needed.add(f"f_home_{lang}")
    header = f"""<div class="hero"><div><h1>{e(t['h1'])}</h1><p class="lead">{e(t['lead'])}</p>
<div class="get"><a href="{PLAY}">{t['play']}</a><a href="{APPLE}">{t['apple']}</a><span>{t['huawei']}</span></div>
<p class="where">{e(t['note'])}</p></div>
<img src="{root}img/f_home_{lang}.jpg" alt="" width="480" height="1037"></div>"""
    contents = f"""<section class="band contents"><div class="in"><h2>{e(t['features'])}</h2><nav aria-label="{e(t['features'])}">{links}<a href="#questions">{e(t['questions'])}</a><a href="#developer">{e(t['dev'])}</a></nav></div></section>"""
    news = f"""<section class="band sand"><div class="in"><p class="tag">{e(t['newest'])} <b dir="ltr">{newest['v']}</b></p><h2>{e(newest['title'][lang])}</h2>
<p><a class="go" href="whats-new/">{e(t['all_news'])}</a></p></div></section>"""
    asked = "".join(f'<details><summary>{e(q["q"][lang])}</summary><p>{e(q["a"][lang])}</p></details>' for q in questions)
    asked = f'<section class="band" id="questions"><div class="in"><h2>{e(t["questions"])}</h2>{asked}</div></section>'
    dev = f"""<section class="band sand" id="developer"><div class="in dev"><img src="{root}img/developer.jpg" alt="" width="148" height="148" loading="lazy">
<div><p class="role">{e(t['dev'])}</p><h2>{e(t['name'])}</h2><p>{e(t['role'])}</p>
<p class="links"><a href="{PORTFOLIO}">{e(t['portfolio'])}</a><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a><a href="mailto:{EMAIL}">{e(t['email'])}</a><a href="{OTHERS}">{e(t['others'])}</a></p></div></div></section>"""
    return frame(lang, False, header, contents + "".join(feature(f, lang, i) for i, f in enumerate(features)) + news + asked + dev)

def whats_new(lang):
    t = T[lang]
    links = "".join(f'<a href="#v{v["v"].replace(".", "")}" dir="ltr">{v["v"]}</a>' for v in versions)
    header = f"""<h1>{e(t['news_h1'])}</h1><p class="lead">{e(t['news_lead'])}</p><p class="where">{e(t['where'])}</p>
<div class="get"><a href="{PLAY}">{t['play']}</a><a href="{APPLE}">{t['apple']}</a><span>{t['huawei']}</span></div>
<nav aria-label="{e(t['versions'])}">{links}</nav>"""
    return frame(lang, True, header, "".join(version(v, lang, i) for i, v in enumerate(versions)))

for out, text in (("index.html", home("ar")), ("en/index.html", home("en")), ("whats-new/index.html", whats_new("ar")), ("en/whats-new/index.html", whats_new("en"))):
    path = os.path.join(HERE, out)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8", newline="\n").write(text)
print("pictures missing:", [n for n in sorted(needed) if not os.path.exists(os.path.join(HERE, "img", n + ".jpg"))] or "none")
