# -*- coding: utf-8 -*-
import re, os, json, datetime, math, html
BASE = os.path.dirname(os.path.abspath(__file__))
BUILD_DATE = datetime.date.today().isoformat()

def bi(ar, en):
    return '<span data-l="ar">%s</span><span data-l="en">%s</span>' % (ar, en)

SITE_URL = "https://mohamedaldesouky.github.io"  # change here when the site gets its own domain

# Google Analytics 4 (gtag.js). Measurement ID for the "أرشيف تحليلي" web stream.
# Invisible to visitors: no visual element, only the measurement script.
GA_ID = "G-13PZ5MDLD5"
GA_SNIPPET = ('<!-- Google tag (gtag.js) -->\n'
              '<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>\n'
              '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
              'gtag("js",new Date());gtag("config","%s");</script>\n' % (GA_ID, GA_ID))

NAME = bi("محمد سعد الدسوقي", "Mohamed Saad El-Desouky")
BRAND = bi("أرشيف تحليلي", "Analytical Archive")
MONO = "أ ت"

NAV = [
    ("home", "index.html", "رئيسية", "Home"),
    ("articles", "articles.html", "المقالات", "Articles"),
    ("research", "research.html", "أبحاث ودراسات", "Research"),
    ("about", "about.html", "عني", "About"),
    ("submit", "submit.html", "أرسل عملك", "Submit"),
]

def badge_svg(gid="lgHero"):
    """Full lockup: «أرشيف تحليلي» in Aref Ruqaa (vector paths) inside the octagonal gold frame."""
    s = open(os.path.join(BASE, "logo", "badge_ruqaa.svg"), encoding="utf-8").read()
    return s.replace("lgHero", gid)

def logo_svg(gid="lgMark", nav=False):
    """Diamond seal with the «أت» monogram in Aref Ruqaa (vector paths)."""
    s = open(os.path.join(BASE, "logo", "seal_ruqaa.svg"), encoding="utf-8").read()
    return s.replace("lgNav", gid)

def header(active):
    links = "".join(
        '      <a href="%s"%s>%s</a>\n' % (href, ' class="active"' if key == active else "", bi(ar, en))
        for key, href, ar, en in NAV)
    return ('<header>\n  <div class="wrap nav">\n'
            '    <a href="index.html" class="logo">%s%s</a>\n'
            '    <nav class="links" aria-label="Main">\n%s    </nav>\n'
            '    <div class="sbox" id="searchBox"></div>\n'
            '    <button class="btn ghost lang" id="langBtn" type="button" aria-label="Change language">English</button>\n'
            '  </div>\n</header>\n' % (logo_svg("lgNav", nav=True), BRAND, links))

ICONS_LI = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM10 9h3.8v1.7h.05a4.2 4.2 0 0 1 3.75-2.05c4 0 4.75 2.6 4.75 6V21h-4v-5.5c0-1.3-.03-3-1.85-3-1.85 0-2.13 1.44-2.13 2.9V21h-4z"/></svg>'
ICONS_FB = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M22 12a10 10 0 1 0-11.56 9.88v-6.99H7.9V12h2.54V9.8c0-2.5 1.49-3.89 3.77-3.89 1.09 0 2.24.2 2.24.2v2.46h-1.26c-1.24 0-1.63.77-1.63 1.56V12h2.78l-.45 2.89h-2.33v6.99A10 10 0 0 0 22 12z"/></svg>'
ICONS_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4.5 7.5 12 13l7.5-5.5"/></svg>'

SOCIAL = [
    ("mailto:mohamedaldesouky99@gmail.com", "البريد الإلكتروني", "Email", False, ICONS_MAIL),
    ("https://www.linkedin.com/in/mohamed-saad-aldesouky/", "لينكد إن", "LinkedIn", True, ICONS_LI),
    ("https://www.facebook.com/share/191LCxY9io/", "فيسبوك", "Facebook", True, ICONS_FB),
]

FOOTER = ('<footer><div class="wrap">\n'
          '  <div class="social">\n%s  </div>\n'
          '  <p>\u00a9 2026 %s</p>\n'
          '</div></footer>\n'
          % ("".join('    <a href="%s" aria-label="%s" title="%s"%s>%s</a>\n'
                     % (href, ar, ar, ' target="_blank" rel="noopener"' if ext else "", icon)
                     for href, ar, en, ext, icon in SOCIAL),
             NAME))

SITE_DESC = "مقالات وأبحاث في السياسة والاقتصاد والقانون الدولي، بقلم محمد سعد الدسوقي."

# WebSite structured data for the home page (Google site names).
# Google asks for this on the home page only: "you only need to add this markup
# to the home page of your site".
_PERSON = {
    "@type": "Person",
    "@id": SITE_URL + "/#person",
    "name": "محمد سعد الدسوقي",
    "alternateName": "Mohamed Saad El-Desouky",
    "url": SITE_URL + "/about.html",
}
SITE_JSONLD = json.dumps({
    "@context": "https://schema.org",
    "@type": "WebSite",
    "@id": SITE_URL + "/#website",
    "name": "أرشيف تحليلي",
    "alternateName": ["Analytical Archive", "أرشيف تحليلي — محمد سعد الدسوقي"],
    "url": SITE_URL + "/",
    "inLanguage": "ar",
    "description": SITE_DESC,
    "publisher": _PERSON,
    "author": _PERSON,
}, ensure_ascii=False, indent=2)
SITE_JSONLD_HTML = '<script type="application/ld+json">\n%s\n</script>\n' % SITE_JSONLD
DEFAULT_IMG = "covers/cover-brand.jpg"
# Bump this when a cover image changes: social platforms cache preview cards by URL,
# so a new query string makes them fetch the new picture instead of the cached one.
COVER_VER = "4"

def short_desc(txt, n=200):
    txt = re.sub(r"\s+", " ", (txt or "")).strip()
    if len(txt) <= n:
        return txt
    cut = txt[:n].rsplit(" ", 1)[0]
    return cut.rstrip("،,. ") + "…"

def page(slug, title, body, active, reading=False, desc=None, image=None,
         ogtype="website", url=None, extra_head="", og_title=None, og_desc=None,
         og_image=None):
    prog = ('<div class="rprog" id="rprog" aria-hidden="true"><i></i></div>\n' if reading else '')
    abs_url = url or (SITE_URL + "/" if slug == "index" else SITE_URL + "/" + slug + ".html")
    abs_img = SITE_URL + "/" + (og_image or image or DEFAULT_IMG) + "?v=" + COVER_VER
    og_title = og_title or title.replace(" — أرشيف تحليلي", "")
    d = short_desc(desc or SITE_DESC)
    od = og_desc or d
    e = lambda v: html.escape(v, quote=True)
    meta = ('<meta name="description" content="%s">\n'
            '<meta property="og:type" content="%s">\n'
            '<meta property="og:site_name" content="%s">\n'
            '<meta property="og:locale" content="ar_AR">\n'
            '<meta property="og:title" content="%s">\n'
            '<meta property="og:description" content="%s">\n'
            '<meta property="og:url" content="%s">\n'
            '<meta property="og:image" content="%s">\n'
            '<meta property="og:image:alt" content="%s">\n'
            '<meta name="twitter:card" content="summary_large_image">\n'
            '<meta name="twitter:title" content="%s">\n'
            '<meta name="twitter:description" content="%s">\n'
            '<meta name="twitter:image" content="%s">\n'
            '<link rel="canonical" href="%s">\n'
            % (e(d), e(ogtype), e("أرشيف تحليلي"), e(og_title), e(od), e(abs_url),
               e(abs_img), e(og_title), e(og_title), e(od), e(abs_img), e(abs_url)))
    return ('<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            + GA_SNIPPET +
            '<title>%s</title>\n%s%s'
            '<link rel="stylesheet" href="fonts.css">\n<link rel="stylesheet" href="style.css">\n'
            '</head>\n<body>\n%s%s\n<main>\n%s</main>\n%s'
            '<script id="searchIndex" type="application/json">%s</script>\n'
            '<script src="app.js"></script>\n</body>\n</html>\n'
            % (title, meta, extra_head, prog, header(active), body, FOOTER,
               json.dumps(SEARCH, ensure_ascii=False)))


ARTICLES = json.load(open(os.path.join(BASE, "articles.json"), encoding="utf-8"))

# Split news from articles. An item is news only when it carries "type": "news";
# anything else, or no field at all, is an article. Nothing in articles.json has to change
# for the pieces already published, so both existing pieces stay articles.
NEWS = [a for a in ARTICLES if a.get("type") == "news"]
POSTS = [a for a in ARTICLES if a.get("type") != "news"]

# The news nav link only appears once at least one news item exists,
# so the site never points at an empty section.
if NEWS:
    NAV.insert(1, ("news", "news.html", "الأخبار", "News"))

RESEARCH = json.load(open(os.path.join(BASE, "research.json"), encoding="utf-8"))
PAPER = json.load(open(os.path.join(BASE, "paper.json"), encoding="utf-8"))
GCLASS = "g3" if len(RESEARCH) >= 3 else "g2"

ROUTES = {"index.html": "/", "articles.html": "/articles", "research.html": "/research",
          "about.html": "/about", "article.html": "/article", "paper.html": "/paper",
          "mauritania.html": "/mauritania"}

def plain(x):
    return " ".join(re.sub(r"<[^>]+>", " ", x).split())

def build_search():
    items = []
    for a in ARTICLES:
        if a.get("items"):
            body = " ".join(it.get("x", "") for it in a["items"])
        else:
            body = " ".join(a.get("body", []))
        href = a.get("href", "article.html")
        items.append({"t": a["t"][0], "s": a["s"][0], "c": a["cat"][0], "d": a["date"][0],
                      "u": href, "r": ROUTES.get(href, "/"),
                      "k": "خبر" if a.get("type") == "news" else "مقال", "x": plain(body)})
    for r in RESEARCH:
        href = r.get("href", "paper.html")
        body = " ".join(it.get("x", "") for it in PAPER["body"]) if href == "paper.html" else ""
        items.append({"t": r["t"][0], "s": r["s"][0], "c": r["kind"][0], "d": str(r["year"]),
                      "u": href, "r": ROUTES.get(href, "/"), "k": "بحث", "x": plain(body)})
    return items

SEARCH = build_search()
open(os.path.join(BASE, "search-index.json"), "w", encoding="utf-8").write(
    json.dumps(SEARCH, ensure_ascii=False))

AUTHOR_DEFAULT = ["محمد سعد الدسوقي", "Mohamed Saad Eldesouky"]

# ---------- ornamental gold divider between sections ----------
_orn_n = [0]
def ornament():
    _orn_n[0] += 1
    gid = "orn%d" % _orn_n[0]
    return ('    <div class="orn" aria-hidden="true"><svg viewBox="0 0 320 18" preserveAspectRatio="xMidYMid meet">'
            '<defs><linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="320" y2="0">'
            '<stop offset="0" stop-color="#c9a24b" stop-opacity="0"/>'
            '<stop offset=".3" stop-color="#c9a24b" stop-opacity=".55"/>'
            '<stop offset=".5" stop-color="#f2dfae"/>'
            '<stop offset=".7" stop-color="#c9a24b" stop-opacity=".55"/>'
            '<stop offset="1" stop-color="#c9a24b" stop-opacity="0"/></linearGradient></defs>'
            '<path d="M2 9h124" stroke="url(#%s)" stroke-width="1.2" stroke-linecap="round"/>'
            '<path d="M194 9h124" stroke="url(#%s)" stroke-width="1.2" stroke-linecap="round"/>'
            '<circle cx="134" cy="9" r="1.8" fill="#c9a24b" fill-opacity=".85"/>'
            '<circle cx="186" cy="9" r="1.8" fill="#c9a24b" fill-opacity=".85"/>'
            '<path d="M160 2.2 167 9l-7 6.8L153 9z" fill="#c9a24b"/>'
            '<path d="M160 5.6 163.4 9l-3.4 3.4L156.6 9z" fill="#08101f"/>'
            '</svg></div>\n' % (gid, gid, gid))

def author_bi(item, role_ar, role_en):
    au = item.get("author", AUTHOR_DEFAULT)
    r = item.get("author_role", [role_ar, role_en])
    return bi(r[0] + ": " + au[0], r[1] + ": " + au[1])

GC_SHORTNAME = "analytical-archive"

def gc_comments(uid):
    """GraphComment thread for one page; uid keeps a separate thread per page."""
    return ('      <section class="cmt-wrap" id="comments" aria-label="التعليقات">\n'
            '        <h2 class="cmt-h">التعليقات</h2>\n'
            '        <div id="graphcomment"></div>\n'
            '      </section>\n'
            '      <script type="text/javascript">\n'
            '        var __semio__params = {\n'
            '          graphcommentId: "%s",\n'
            '          behaviour: {\n'
            '            uid: "%s"\n'
            '          }\n'
            '        };\n'
            '        function __semio__onload() { __semio__gc_graphlogin(__semio__params) }\n'
            '        (function() {\n'
            '          var gc = document.createElement("script"); gc.type = "text/javascript"; gc.async = true;\n'
            '          gc.onload = __semio__onload; gc.defer = true;\n'
            '          gc.src = "https://integration.graphcomment.com/gc_graphlogin.js?" + Date.now();\n'
            '          (document.getElementsByTagName("head")[0] || document.getElementsByTagName("body")[0]).appendChild(gc);\n'
            '        })();\n'
            '      </script>\n' % (GC_SHORTNAME, uid))

def cover_img(item, cls="c-img"):
    cv = item.get("cover")
    if not cv:
        return ""
    return ('        <a class="%s" href="%s"><img src="%s" alt="%s" loading="lazy" /></a>\n'
            % (cls, item.get("href", "article.html"), cv, item["t"][0]))

def share_mini(item):
    return ('        <div class="share-mini" data-title="%s" data-href="%s"></div>\n'
            % (item["t"][0], item.get("href", "article.html")))

CONTACT_MAIL = "mohamedaldesouky99@gmail.com"

def share_row(title_ar):
    return ('      <div class="share-row" data-title="%s" data-mail="%s"></div>\n'
            % (html.escape(title_ar, quote=True), CONTACT_MAIL))

def art_card(a, with_cmt=True):
    return ('      <article class="c art">\n'
            '%s'
            '        <div class="c-b">\n'
            '        <div class="meta"><span class="cat">%s</span><span>%s</span><span class="auth">%s</span></div>\n'
            '        <h3>%s</h3>\n        <p>%s</p>\n'
            '        <div class="c-actions"><a class="btn solid sm" href="%s">%s</a>\n'
            '%s'
            '        </div>\n'
            '%s'
            '        </div>\n'
            '      </article>\n'
            % (cover_img(a), bi(*a["cat"]), bi(*a["date"]), author_bi(a, "الكاتب والباحث", "Author and researcher"),
               bi(*a["t"]), bi(*a["s"]), a.get("href", "article.html"),
               bi("اقرأ الخبر", "Read the news") if a.get("type") == "news" else bi("اقرأ المقال", "Read article"),
               share_mini(a), ""))

def research_card(r):
    return ('      <article class="c pp">\n'
            '%s'
            '        <div class="c-b">\n'
            '        <div class="meta"><span class="cat">%s</span><span>%s</span><span>%s</span><span>%s</span><span class="auth">%s</span></div>\n'
            '        <h3>%s</h3>\n        <p>%s</p>\n'
            '        <div class="pa"><a class="btn solid sm" href="%s">%s</a>\n'
            '%s'
            '        </div>\n'
            '%s'
            '        </div>\n'
            '      </article>\n'
            % (cover_img(r), bi(*r["kind"]), author_bi(r, "الباحث", "Researcher"), r["year"],
               bi(r["pages"][0] + " صفحة", r["pages"][1] + " pages"),
               bi(r["refs"][0] + " مرجعًا", r["refs"][1] + " references"),
               bi(*r["t"]), bi(*r["s"]), r.get("href", "article.html"),
               bi("اقرأ البحث", "Read the paper"), share_mini(r), ""))

def more_row(href, ar, en):
    return ('    <div class="more-row"><a class="btn ghost" href="%s">%s</a></div>\n' % (href, bi(ar, en)))

# ---------- home ----------
HERO = '''<section class="hero solo">
  <div class="wrap">
    <div class="hg">
      <div>
        <h1>%s</h1>
        <div class="role">%s</div>
        <p class="in">%s</p>
        <div class="cta">
          <a class="btn solid" href="articles.html">%s</a>
        </div>
        <p class="hero-note">%s</p>
      </div>
      <div class="ph">%s</div>
    </div>
  </div>
</section>

''' % (BRAND,
       bi("تحليلات ودراسات في السياسة", "Analysis and studies in politics"),
       bi("ننشر تحليلات ودراسات موثّقة في السياسة، بمنطق البحث لا بالانطباع.",
          "We publish documented analysis and studies in politics, built on research rather than impression."),
       bi("أحدث الأخبار والمقالات", "Latest news and articles"),
       bi("موقع شخصي لمحمد سعد الدسوقي، طالب العلوم السياسية بجامعة الإسكندرية: أنشر فيه تحليلات ومقالات وأبحاثًا في السياسة والاقتصاد والقانون الدولي.",
          "A personal site by Mohamed Saad Eldesouky, political science student at Alexandria University: analysis, articles and research on politics, economy and international law."),
       badge_svg("lgHero"))

home_body = HERO
home_body += ('<section id="articles">\n  <div class="wrap">\n    <h2>%s</h2>\n    <div class="%s">\n%s    </div>\n  </div>\n</section>\n'
              % (bi("أحدث الأخبار والمقالات", "Latest news and articles"), GCLASS,
                 "".join(art_card(a, with_cmt=False) for a in ARTICLES[:3])))
home_body += ('<section id="research-latest">\n  <div class="wrap">\n    <h2>%s</h2>\n    <div class="%s">\n%s    </div>\n  </div>\n</section>\n'
              % (bi("أحدث الأبحاث", "Latest research"), GCLASS,
                 "".join(research_card(r) for r in RESEARCH[:3])))

open(os.path.join(BASE, "index.html"), "w", encoding="utf-8").write(
    page("index", "أرشيف تحليلي — تحليلات وأبحاث في السياسة والقانون", home_body, "home",
         desc="أرشيف تحليلي: مقالات وأبحاث ودراسات في السياسة والاقتصاد والقانون الدولي، بقلم محمد سعد الدسوقي.",
         og_desc="أرشيف تحليلي: مقالات وأبحاث ودراسات في السياسة والقانون، بقلم محمد سعد الدسوقي.",
         extra_head=SITE_JSONLD_HTML))

# ---------- articles page ----------
body = ('<section class="page-hero"><div class="wrap">\n'
        '  <h1>%s</h1>\n</div></section>\n\n'
        '<section class="sec"><div class="wrap">\n  <div class="g2">\n%s  </div>\n</div></section>\n'
        % (bi("المقالات", "Articles"),
           "".join(art_card(a) for a in POSTS)))
open(os.path.join(BASE, "articles.html"), "w", encoding="utf-8").write(
    page("articles", "المقالات — أرشيف تحليلي", body, "articles",
         desc="كل المقالات المنشورة على أرشيف تحليلي: السياسة، والاقتصاد، والأمن، والقانون الدولي.",
         og_desc="كل المقالات المنشورة على أرشيف تحليلي في السياسة والقانون والأمن."))

# ---------- news page (same shell, same cards, different list and heading) ----------
news_body = ('<section class="page-hero"><div class="wrap">\n'
             '  <h1>%s</h1>\n</div></section>\n\n'
             '<section class="sec"><div class="wrap">\n  <div class="g2">\n%s  </div>\n</div></section>\n'
             % (bi("الأخبار", "News"),
                "".join(art_card(a) for a in NEWS)))
if not NEWS:
    news_body = news_body.replace('  <div class="g2">\n',
                                  '  <div class="g2">\n    <p class="in">%s</p>\n'
                                  % bi("لا توجد أخبار منشورة بعد.", "No news published yet."))
open(os.path.join(BASE, "news.html"), "w", encoding="utf-8").write(
    page("news", "الأخبار — أرشيف تحليلي", news_body, "news",
         desc="آخر الأخبار المنشورة على أرشيف تحليلي.",
         og_desc="آخر الأخبار المنشورة على أرشيف تحليلي."))

# ---------- research page ----------
body = ('<section class="page-hero"><div class="wrap">\n'
        '  <h1>%s</h1>\n</div></section>\n\n'
        '<section class="sec"><div class="wrap"><div class="%s">\n%s</div></div></section>\n'
        % (bi("أبحاث ودراسات", "Research &amp; studies"), GCLASS,
           "".join(research_card(r) for r in RESEARCH)))
open(os.path.join(BASE, "research.html"), "w", encoding="utf-8").write(
    page("research", "أبحاث ودراسات — أرشيف تحليلي", body, "research",
         desc="الأبحاث والدراسات المنشورة على أرشيف تحليلي، ومنها الأوراق الأكاديمية في القانون الدولي.",
         og_desc="الأبحاث والدراسات المنشورة على أرشيف تحليلي، ومنها الأوراق الأكاديمية."))

# ---------- about page (CV) ----------
def cv_item(date, role, org, extra=()):
    d = ('    <div class="cv-item">\n      <span class="cv-date">%s</span>\n'
         '      <div class="cv-role">%s</div>\n' % (bi(*date), bi(*role)))
    if org:
        d += '      <div class="cv-org">%s</div>\n' % bi(*org)
    if extra and all(isinstance(x, str) for x in extra):
        d += '      <p class="cv-desc">%s</p>\n' % bi(*extra)
    elif extra:
        d += '      <ul>\n%s      </ul>\n' % "".join("        <li>%s</li>\n" % bi(*b) for b in extra)
    return d + '    </div>\n'

def cv_grid(items):
    return '<div class="cv-grid">\n%s</div>\n' % "".join(cv_item(*i) for i in items)

EDU = [
    (("سبتمبر 2025 – 2029 (متوقع)", "Sep 2025 – 2029 (Expected)"),
     ("بكالوريوس العلوم السياسية", "B.A. in Political Science"),
     ("جامعة الإسكندرية، كلية الدراسات الاقتصادية والعلوم السياسية",
      "Alexandria University, Faculty of Economic Studies and Political Science"), ()),
    (("سبتمبر 2024 – سبتمبر 2025", "Sep 2024 – Sep 2025"),
     ("إدارة الأعمال (دراسة سابقة)", "Business Administration (Previous Studies)"),
     ("جامعة الجلالة، كلية العلوم الإدارية", "Galala University, Faculty of Administrative Sciences"), ()),
]

EXP = [
    (("ديسمبر 2026 – الآن", "Dec 2026 – Present"),
     ("عضو مجلس الأمن — نموذج محاكاة الأمم المتحدة (AUMUN)",
      "Security Council Member — Alexandria University Model United Nations (AUMUN)"),
     ("جامعة الإسكندرية", "Alexandria University"), ()),
    (("أكتوبر 2026 – الآن", "Oct 2026 – Present"),
     ("عضو لجنة الموارد البشرية — فريق البحث (الموسم السابع)", "HR Committee Member — Research Team (Season 7)"),
     ("كلية الدراسات الاقتصادية والعلوم السياسية، جامعة الإسكندرية",
      "Faculty of Economic Studies and Political Science, Alexandria University"), ()),
    (("أكتوبر 2026 – الآن", "Oct 2026 – Present"),
     ("مندوب وعضو لجنة الموارد البشرية — نموذج جامعة الدول العربية (MAL)",
      "Delegate &amp; HR Committee Member — Model Arab League (MAL)"),
     ("جامعة الإسكندرية", "Alexandria University"), ()),
    (("أكتوبر 2025 – يوليو 2026", "Oct 2025 – Jul 2026"),
     ("عضو فريق البحث (الموسم السادس)", "Research Team Member (Season 6)"),
     ("كلية الدراسات الاقتصادية والعلوم السياسية، جامعة الإسكندرية",
      "Faculty of Economic Studies and Political Science, Alexandria University"),
     ("باحث في قسم الفقرات الإضافية (الشأن الأوروبي)، وعضو نادي الكتب، وعضو لجنة الجودة.",
      "Researcher in the Additional Paragraphs Department (European Affairs), Book Club member, and Quality Committee member.")),
]

PROG = [
    (("2024 – الآن", "2024 – Present"), ("منحة USAID", "USAID Scholarship"),
     ("اختير لمنحة أكاديمية وقيادية تنافسية ممولة من الولايات المتحدة تدعم الدراسة الجامعية والتطوير المهني.",
      "Selected for a competitive U.S.-funded academic and leadership scholarship supporting undergraduate studies and professional development."), ()),
    (("فبراير 2025", "Feb 2025"), ("برنامج إعداد قادة مصر 2030", "Egypt 2030 Leaders Preparation Program"),
     ("أكاديمية انطلاقة", "Entlaka Academy"), ()),
    (("سبتمبر 2024", "Sep 2024"), ("معهد البحث الصيفي Summer@AUC لمبادرة رواد مصر من USAID",
      "Summer@AUC Research Institute for USAID Egyptian Pioneers"),
     ("الجامعة الأمريكية بالقاهرة", "The American University in Cairo"),
     [(("أتمّ تدريبًا مكثفًا في مناهج البحث الأكاديمي وقدّم مشروع بحث ختامي.",
        "Completed intensive training in academic research methodologies and delivered a capstone research project."))]),
]

CERT = [
    (("ديسمبر 2026", "Dec 2026"), ("مقدمة في العلاقات الدولية", "Introducing International Relations"),
     ("الجامعة المفتوحة (OpenLearn) — شهادة مشاركة، 8 ساعات",
      "The Open University (OpenLearn) — Statement of participation, 8 hours")),
    (("نوفمبر 2026", "Nov 2026"), ("علم النفس الاستراتيجي", "Strategic Psychology"),
     ("مركز الرؤية للدراسات السياسية والاستراتيجية", "Al-Roya Center for Political and Strategic Studies")),
    (("أبريل 2026", "Apr 2026"), ("استراتيجيات القوة: البعد الأمني والعسكري في العلاقات الدولية",
      "Power Strategies: Security and Military Dimension in International Relations"), ("MEGAS", "MEGAS")),
    (("فبراير 2025", "Feb 2025"), ("الماجستير التنفيذي في القيادة والإدارة (شهادة مهنية، الدفعة 46)",
      "Executive Master of Leadership and Management (Professional Certificate, Class 46)"),
     ("أكاديمية انطلاقة", "Entlaka Academy")),
    (("فبراير 2025", "Feb 2025"), ("مدرب معتمد — تنمية مهارات القيادة والإدارة (رخصة تدريب)",
      "Certified Trainer — Leadership and Management Skills Development (Training License)"),
     ("أكاديمية انطلاقة", "Entlaka Academy")),
    (("فبراير 2025", "Feb 2025"), ("الحاسب الآلي ومايكروسوفت أوفيس 2021", "Computer and Microsoft Office 2021"),
     ("أكاديمية انطلاقة", "Entlaka Academy")),
]

SKILLS = [
    (("البحث والدبلوماسية", "Research &amp; Diplomacy"),
     [("الكتابة السياسية والتحليلية", "Political &amp; Analytical Writing"), ("البحث الأكاديمي", "Academic Research"),
      ("التفاوض الدبلوماسي", "Diplomatic Negotiation"), ("الخطابة", "Public Speaking"), ("ضمان الجودة", "Quality Assurance")]),
    (("الإدارة والموارد البشرية", "Management &amp; HR"),
     [("تنسيق الموارد البشرية", "Human Resources Coordination"), ("المقابلات وتقييم الأداء", "Interviewing &amp; Performance Evaluation"),
      ("تطوير الفرق", "Team Development"), ("القيادة", "Leadership")]),
    (("الرقمي والتقني", "Digital &amp; Technical"),
     [("التسويق الرقمي", "Digital Marketing"), ("إدارة وسائل التواصل الاجتماعي", "Social Media Management"),
      ("مونتاج الفيديو", "Video Editing"), ("البرمجة", "Programming"), ("حزمة مايكروسوفت أوفيس (وورد، باوربوينت، إكسل)", "Microsoft Office Suite (Word, PowerPoint, Excel)")]),
    (("اللغات", "Languages"),
     [("العربية (اللغة الأم)", "Arabic (Native)"), ("الإنجليزية (B1 – متوسط)", "English (B1 – Intermediate)")]),
]

skills_html = ""
for label, items in SKILLS:
    line = '<span class="sep">·</span>'.join(bi(*i) for i in items)
    skills_html += ('    <div class="skill-group">\n      <h3>%s</h3>\n      <p class="skills-line">%s</p>\n    </div>\n'
                    % (bi(*label), line))

PROFILE = ("طالب بجامعة الإسكندرية، وحاصل على منحة USAID، مع خبرة عملية في البحث الجيوسياسي والمحاكاة الدبلوماسية وتنسيق الموارد البشرية. كتب أوراقًا في الشؤون الأوروبية، وراجع أوراقًا أكاديمية، وشارك في تقييم أعضاء فرق طلابية في مبادرات جامعية. يطمح لبناء مسار مهني في العلاقات الدولية والشؤون الخارجية والسلك الدبلوماسي.",
           "Student at Alexandria University and USAID Scholarship recipient with hands-on experience in geopolitical research, diplomatic simulation, and HR coordination. Has authored papers on European affairs, reviewed academic papers, and evaluated student team members across university initiatives. Aspiring to build a career in international relations, foreign affairs, and diplomatic service.")

body = ('<section class="page-hero"><div class="wrap"><div class="hg">\n  <div>\n'
        '    <h1>%s</h1>\n    <p class="in">%s</p>\n  </div>\n'
        '  <div class="ph"><img src="photo.jpg" alt="محمد سعد الدسوقي" loading="eager" /></div>\n</div></div></section>\n\n'
        '<section class="sec"><div class="wrap cv">\n'
        '  <h2>%s</h2>\n%s'
        '  <h2>%s</h2>\n%s'
        '  <h2>%s</h2>\n%s'
        '  <h2>%s</h2>\n%s'
        '  <h2>%s</h2>\n%s'
        '</div></section>\n'
        % (bi("عني", "About"), bi(*PROFILE),
           bi("التعليم", "Education"), cv_grid(EDU),
           bi("الأنشطة والخبرة", "Activities and experience"), cv_grid(EXP),
           bi("البرامج والمنح", "Programs and scholarships"), cv_grid(PROG),
           bi("الشهادات والتدريب", "Certificates and training"), cv_grid(CERT),
           bi("المهارات واللغات", "Skills and languages"), skills_html))
open(os.path.join(BASE, "about.html"), "w", encoding="utf-8").write(
    page("about", "عني — أرشيف تحليلي", body, "about",
         desc="محمد سعد الدسوقي: باحث في العلاقات الدولية والشؤون الخارجية، طالب بجامعة الإسكندرية وحاصل على منحة USAID."))

# ---------- submit page ----------
FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSekRR2q-HbztQ6ym-F-m5VlXg6eKwcFTBmw1W_UwMQ-50373Q/viewform?hl=ar"
submit_body = (
    '<section class="page-hero"><div class="wrap">\n'
    '  <h1>%s</h1>\n'
    '  <p class="in">%s</p>\n</div></section>\n\n'
    '<section class="sec send-sec"><div class="wrap">\n'
    '  <div class="send-card">\n'
    '    <p>%s</p>\n'
    '    <a class="btn solid" href="%s" target="_blank" rel="noopener">%s</a>\n'
    '  </div>\n'
    '</div></section>\n'
    % (bi("أرسل عملك", "Send your work"),
       bi("باب مفتوح للمشاركة: لو عندك مقال أو بحث أو خبر عايز تنشره على الموقع، ابعتلي من هنا.",
          "An open door: if you have an article, a study or a news piece you would like published here, send it from this page."),
       bi("كل اللي بيوصل بيتقرأ بنفسي قبل النشر، ومش كل عمل بيتنشر: بختار اللي يناسب خط الموقع وطريقة تحريره.",
          "I read everything that arrives before publishing, and not everything gets published: I pick what fits the site's line and editing."),
       FORM_URL, bi("افتح نموذج الإرسال", "Open the submission form")))
open(os.path.join(BASE, "submit.html"), "w", encoding="utf-8").write(
    page("submit", "أرسل عملك — أرشيف تحليلي", submit_body, "submit",
         desc="أرسل مقالك أو بحثك للنشر على أرشيف تحليلي. كل ما يصل يُقرأ قبل النشر."))
print("submit page written")

# ---------- 404 page ----------
# GitHub Pages serves this file for any unknown path under the project, so every
# asset and internal link is rewritten to an absolute URL: relative paths would
# break for a missing page nested several folders deep.
nf_body = (
    '<section class="page-hero"><div class="wrap">\n'
    '  <div class="kicker">%s</div>\n'
    '  <h1>%s</h1>\n'
    '  <p class="in">%s</p>\n</div></section>\n\n'
    '<div class="wrap nf">\n'
    '  <a class="btn solid" href="index.html">%s</a>\n'
    '</div>\n'
    % (bi("خطأ ٤٠٤", "Error 404"),
       bi("الصفحة غير موجودة", "Page not found"),
       bi("الرابط اللي فتحته مش موجود على الموقع. ممكن يكون اتغيّر أو اتشال، أو فيه حرف ناقص في العنوان.",
          "The link you opened is not on the site. It may have changed or been removed, or there is a typo in the address."),
       bi("ارجع للرئيسية", "Back to the homepage")))
nf_html = page("404", "الصفحة غير موجودة — أرشيف تحليلي", nf_body, "",
               desc="الصفحة المطلوبة غير موجودة على أرشيف تحليلي.")
nf_html = re.sub(r'(href|src)="(?!https?:|//|/|#|mailto:|tel:|data:)([^"]+)"',
                 lambda m: '%s="%s/%s"' % (m.group(1), SITE_URL, m.group(2)), nf_html)
open(os.path.join(BASE, "404.html"), "w", encoding="utf-8").write(nf_html)
print("404 page written")

# ---------- research paper page ----------
paper = PAPER
c = paper["cover"]
students = "".join('        <tr><td>%s</td><td>%s</td></tr>\n' % (n, seat) for n, seat in c["students"])
cover_html = ('<section class="paper-cover"><div class="wrap">\n'
              '  <div class="uni">%s</div>\n'
              '  <div class="dept">%s</div>\n'
              '  <div class="kicker">%s</div>\n'
              '  <h1>%s</h1>\n'
              '  <div class="byline"><span class="av">%s</span><span>%s</span></div>\n'
              '  <div class="sup"><b>تحت إشراف</b>%s</div>\n'
              '  <div class="lbl">%s</div>\n'
              '  <table><thead><tr><th>الاسم</th><th>رقم الجلوس</th></tr></thead><tbody>\n%s  </tbody></table>\n'
              '</div></section>\n\n'
              % (c["faculty"], c["dept"], c["kicker"], c["title"],
                 c.get("author", AUTHOR_DEFAULT)[0][:1].upper(),
                 author_bi(c, "الباحث", "Researcher"),
                 "<br />".join(c["supervisors"]), c["students_label"], students))

def render_paper_item(it):
    if it["t"] == "h2":
        if it.get("sid"):
            return '    <h2 id="%s">%s</h2>\n%s' % (it["sid"], it["x"], ornament())
        return '    <h2>%s</h2>\n%s' % (it["x"], ornament())
    if it["t"] == "h3":
        return '    <h3>%s</h3>\n' % it["x"]
    if it["t"] == "lead":
        return '    <p class="plead">%s</p>\n' % it["x"]
    if it["t"] == "fn":
        return '    <p class="fn">%s</p>\n' % it["x"]
    return '    <p>%s</p>\n' % it["x"]

def with_section_ids(body):
    out, toc, n = [], [], 0
    for it in body:
        if it["t"] == "h2":
            n += 1
            sid = "s%d" % n
            toc.append((sid, it["x"]))
            out.append(dict(it, sid=sid))
        else:
            out.append(it)
    return out, toc

pitems, ptoc = with_section_ids(paper["body"])
toc_html = ('<nav class="toc" aria-label="فهرس المحتويات">\n'
            '  <div class="toc-t">%s</div>\n  <ol>\n%s  </ol>\n</nav>\n'
            % (bi("فهرس المحتويات", "Table of contents"),
               "".join('    <li><a href="#%s">%s</a></li>\n' % (sid, txt) for sid, txt in ptoc)))

paper_cv = ('<div class="wrap"><figure class="art-cover">'
            '<img src="%s" alt="%s" /></figure></div>\n\n'
            % (paper["cover_img"], c["title"])) if paper.get("cover_img") else ""
paper_body = (cover_html + paper_cv +
              '<section class="sec"><div class="wrap"><div class="paper-layout">\n%s'
              '  <article class="prose paper">\n%s  </article>\n</div></div></section>\n'
              '<div class="wrap">%s</div>\n\n'
              '<div class="wrap">\n%s</div>\n'
              % (toc_html, "".join(render_paper_item(it) for it in pitems), share_row(c["title"]),
                 gc_comments("/paper.html")))
open(os.path.join(BASE, "paper.html"), "w", encoding="utf-8").write(
    page("research", c["title"] + " — أرشيف تحليلي", paper_body, "research", True,
         desc=RESEARCH[0]["s"][0], image=paper.get("cover_img"), ogtype="article",
         og_title="قانون البحار: النشأة والتطور والأبعاد القانونية والاقتصادية",
         og_desc="ورقة جماعية مقدَّمة لجامعة الإسكندرية: النشأة العرفية، والتدوين، والنطاقات البحرية، والاقتصاد الأزرق، ووضع الدول الحبيسة.",
         og_image="covers/cover-sea-preview.jpg",
         url=SITE_URL + "/paper.html"))
print("paper page written")


# ---------- article pages ----------
for idx, a in enumerate(ARTICLES):
    if a.get("items"):
        prose = "".join(render_paper_item(it) for it in a["items"])
    else:
        prose = "".join("    <p>%s</p>\n" % p for p in a["body"])
    cv_html = ('<div class="wrap"><figure class="art-cover"><img src="%s" alt="%s" /></figure></div>\n\n'
               % (a["cover"], a["t"][0])) if a.get("cover") else ""
    out_fn = a.get("href") or "article.html"
    art_body = ('<section class="art-hero"><div class="wrap">\n'
                '  <div class="meta"><span class="cat">%s</span><span>%s</span></div>\n'
                '  <h1>%s</h1>\n'
                '  <div class="byline"><span class="av">%s</span><span>%s</span></div>\n</div></section>\n\n'
                '%s'
                '<div class="wrap">\n  <article class="prose">\n%s  </article>\n</div>\n\n'
                '<div class="wrap">%s</div>\n\n'
                '<div class="wrap">\n%s</div>\n'
                % (bi(*a["cat"]), bi(*a["date"]),
                   bi(*a["t"]), a.get("author", AUTHOR_DEFAULT)[0][:1].upper(),
                   author_bi(a, "الكاتب والباحث", "Author and researcher"),
                   cv_html, prose,
                   share_row(a["t"][0]), gc_comments("/" + out_fn)))
    out_fn = a.get("href") or "article.html"
    open(os.path.join(BASE, out_fn), "w", encoding="utf-8").write(
        page("articles", a["t"][0] + " — أرشيف تحليلي", art_body,
             "news" if a.get("type") == "news" else "articles", True,
             desc=a["s"][0], image=a.get("cover"), ogtype="article",
             url=SITE_URL + "/" + out_fn))
    print("article page written:", out_fn, len(prose), "chars")


# ---------- sitemap.xml + robots.txt ----------
def build_sitemap():
    """Every public page, regenerated on every build so new articles appear automatically.
    panel.html is left out on purpose: it is the private publishing page and is noindex."""
    pages = [("index.html", "1.0"), ("articles.html", "0.8"),
             ("research.html", "0.8"), ("about.html", "0.6"),
             ("submit.html", "0.6")]
    if NEWS:
        pages.append(("news.html", "0.8"))
    for a in ARTICLES:
        pages.append((a.get("href") or "article.html", "0.7"))
    for r in RESEARCH:
        pages.append((r.get("href") or "paper.html", "0.7"))

    seen, urls = set(), []
    for href, prio in pages:
        if href in seen or href == "panel.html":
            continue
        seen.add(href)
        loc = SITE_URL + "/" if href == "index.html" else SITE_URL + "/" + href
        urls.append("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n"
                    "    <changefreq>weekly</changefreq>\n    <priority>%s</priority>\n  </url>"
                    % (loc, BUILD_DATE, prio))

    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n'
           % "\n".join(urls))
    open(os.path.join(BASE, "sitemap.xml"), "w", encoding="utf-8").write(xml)

    robots = ("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE_URL)
    open(os.path.join(BASE, "robots.txt"), "w", encoding="utf-8").write(robots)
    print("sitemap.xml + robots.txt written:", len(urls), "pages")

build_sitemap()
