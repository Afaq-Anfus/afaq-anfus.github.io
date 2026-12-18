# -*- coding: utf-8 -*-
"""Génère la version statique du site, lisible par les moteurs de recherche.

Lit INDEX.md et les articles .md, puis écrit :
  - index.html                  page d'accueil statique (liste de tous les numéros)
  - <categorie>/<slug>.html     une page par article, à côté du .md et du .jpg
  - sitemap.xml, robots.txt, 404.html, .nojekyll

Le style est repris tel quel de lecteur.html, qui reste la version interactive.
Usage : python tools/build_site.py   (depuis la racine du projet)
"""
import html
import json
import os
import re
from datetime import date

from seo import SEO, NOTIONS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Adresse publique du site : seule ligne à changer si le site déménage (organisation, nom de domaine).
BASE = "https://afaq-anfus.github.io/"
PATH = "/" + BASE.split("://", 1)[1].split("/", 1)[1]
SITE = "Âfâq & Anfus"
KALAM_ABOUT = ["À chaque numéro, ce site retient un seul fait scientifique récent (en physique, en médecine, en biologie ou en astronomie) et le relit à la lumière du kalam ash'arite, la théologie rationnelle classique de l'islam sunnite. Ce n'est ni un site de vulgarisation scientifique ni un site de prédication : c'est un exercice de lecture, qui prend au sérieux à la fois l'exigence de la science et celle de la théologie, sans réduire l'une à l'autre.", "Chaque numéro suit le même format en quatre temps. D'abord le fait lui-même, sourcé avec précision (institution, date, revue, DOI quand il existe), choisi de préférence dans des sources primaires (communiqués d'universités, revues à comité de lecture) plutôt que dans la presse généraliste. Ensuite une doctrine ash'arite classique, exposée pour elle-même, sans être encore pliée au fait scientifique (l'école est large : Ghazali et Razi bien sûr, mais aussi Baqillani, Ibn Furak, Amidi, Taftazani, Bajuri, Baghdadi, Sanusi, Iji, Juwayni, et d'autres). Puis le pont entre les deux, qui distingue toujours un lien direct (le fait confirme concrètement la thèse) d'un lien indirect (le fait fait seulement écho à la thèse, sans la démontrer), et qui refuse d'en forcer un là où il ne tient pas. Enfin une synthèse brève.", "Le kalam ash'arite n'est pas une lecture pieuse plaquée sur la science depuis l'extérieur : c'est la théologie rationnelle de l'islam sunnite, au service du Coran et de la Sunna, jamais contre eux. Elle ne renie aucun texte. Elle distingue seulement l'ordre des preuves : l'existence de Dieu, Ses attributs et la véracité du Prophète (paix et bénédictions sur lui) s'établissent d'abord par la raison (al-'aql), puisque c'est sur eux que repose l'autorité de la révélation, et le faire reposer sur la révélation seule serait tourner en rond. Tout le reste de ce que le Prophète a transmis, l'au-delà, la tombe, la balance, le Paradis et l'Enfer (les sam'iyyât), est reçu par le texte et cru tel qu'il est venu. Pour les ash'arites, la raison saine et la révélation authentique ne se contredisent pas : Ghazali le pose dès l'introduction d'al-Iqtisâd fî al-i'tiqâd. C'est précisément ce qui rend légitime de faire dialoguer le kalam avec la science dite mondaine, elle aussi fille de la raison : il ne s'agit pas de forcer l'un dans l'autre deux domaines étrangers, mais de faire travailler ensemble deux usages de la même raison, sous la lumière de la révélation. Chaque numéro reste honnête sur la portée exacte du lien qu'il établit (direct quand le fait confirme concrètement une thèse, indirect quand il n'en est qu'un écho), mais l'entreprise elle-même, penser la science à la lumière du kalam, n'a rien d'une confusion de genres : c'est le projet.", "Le choix du fait scientifique privilégie ce qui touche vraiment à la causalité, à la contingence, à la finalité, à l'origine ou à la conscience, plutôt que l'anecdote. Le kalam ash'arite (et, sur certains points, maturidite) n'est pas ici une école parmi d'autres : pendant plus d'un millénaire, il a constitué l'orthodoxie sunnite dominante, du Maghreb à l'Asie du Sud-Est, bien avant les courants qui le rejettent aujourd'hui. Ce site est un projet personnel, pensé pour une lecture du matin, café en main."]
NAME_ABOUT = ["Pourquoi « Âfâq &amp; Anfus » ? Le nom vient de la sourate Fussilat : « Nous leur montrerons Nos signes dans les horizons et en eux‑mêmes, jusqu'à ce qu'il leur devienne évident que c'est la Vérité » (41:53).<span class='ayah' dir='rtl' lang='ar'>سَنُرِيهِمْ آيَاتِنَا فِي الْآفَاقِ وَفِي أَنفُسِهِمْ حَتَّىٰ يَتَبَيَّنَ لَهُمْ أَنَّهُ الْحَقُّ</span>Âfâq, ce sont les horizons ; anfus, les âmes.", "Les deux onglets du site suivent ce verset. Kalam &amp; Science lit les signes dans les horizons : le cosmos, le vivant et la matière, relus à la lumière du kalam ash'arite. Khawâtir lit les signes dans les âmes : la purification du cœur et le chemin vers Allah. Le but est le même des deux côtés, celui que donne le verset : que la Vérité devienne évidente."]
TAGLINE = ("Un fait scientifique par numéro, relu à la lumière du kalam ash'arite. "
           "À lire avec le premier café.")
MONTHS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
          "septembre", "octobre", "novembre", "décembre"]

CSP = ("default-src 'self'; script-src 'self' 'unsafe-inline'; "
       "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
       "font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self'; "
       "object-src 'none'; base-uri 'self'; form-action 'none'")
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;'
         '9..144,600;9..144,700&family=Literata:ital,wght@0,400;0,500;1,400&family=Manrope:'
         'wght@500;600;700&display=swap" rel="stylesheet">')

THEME_JS = """<script>
(function(){var r=document.documentElement;try{var s=localStorage.getItem("vks-theme");if(s)r.setAttribute("data-theme",s);}catch(e){}
var b=document.getElementById("themeToggle");if(b)b.addEventListener("click",function(){var c=r.getAttribute("data-theme");
var n=c==="dark"?"light":(c==="light"?null:(matchMedia("(prefers-color-scheme: dark)").matches?"light":"dark"));
if(n)r.setAttribute("data-theme",n);else r.removeAttribute("data-theme");try{localStorage.setItem("vks-theme",n||"");}catch(e){}});})();
</script>"""

CUP_HTML = """<div class="progressbar" id="progressbar"></div>
<div class="cupwrap" id="cupwrap">
  <svg viewBox="0 0 60 60" aria-hidden="true">
    <g class="steam"><path d="M22 14 C 20 10, 24 8, 22 4"/><path d="M30 14 C 28 10, 32 8, 30 4"/></g>
    <defs><clipPath id="cupInner"><path d="M16 20 L44 20 L40 49 C40 52 20 52 20 49 Z"/></clipPath></defs>
    <rect id="liquid" x="14" y="20" width="32" height="29" fill="var(--accent)" clip-path="url(#cupInner)"/>
    <path d="M16 20 L44 20 L40 49 C40 52 20 52 20 49 Z" fill="none" stroke="var(--ink)" stroke-width="1.6" stroke-linejoin="round"/>
    <path d="M44 24 C 52 24, 52 38, 44 37" fill="none" stroke="var(--ink)" stroke-width="1.6"/>
    <ellipse cx="30" cy="54" rx="17" ry="3" fill="none" stroke="var(--ink)" stroke-width="1.4" opacity=".6"/>
  </svg>
  <span class="cup-pct" id="cupPct">100%</span>
</div>
<script>
(function(){var L=document.getElementById("liquid"),P=document.getElementById("cupPct"),B=document.getElementById("progressbar");
function u(){var d=document.documentElement,m=d.scrollHeight-d.clientHeight,p=m>0?Math.min(1,Math.max(0,scrollY/m)):0,h=29*(1-p);
L.setAttribute("y",49-h);L.setAttribute("height",h);P.textContent=Math.round((1-p)*100)+"%";B.style.width=(p*100)+"%";}
var t=false;addEventListener("scroll",function(){if(!t){requestAnimationFrame(function(){u();t=false;});t=true;}},{passive:true});u();})();
</script>"""

MOON_HTML = """<div class="progressbar" id="progressbar"></div>
<div class="cupwrap moon" id="cupwrap">
  <svg viewBox="0 0 60 60" aria-hidden="true">
    <defs><filter id="moonGlow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
    <circle cx="30" cy="30" r="20" fill="var(--moon-dark)" stroke="var(--ink)" stroke-width="1.2" opacity=".9"/>
    <path id="moonLit" d="M30 10 A20 20 0 0 1 30 50 A19 20 0 0 0 30 10 Z" fill="#f6e7bd" filter="url(#moonGlow)"/>
  </svg>
  <span class="cup-pct" id="cupPct">0%</span>
</div>
<script>
(function(){var M=document.getElementById("moonLit"),P=document.getElementById("cupPct"),B=document.getElementById("progressbar");
function u(){var d=document.documentElement,m=d.scrollHeight-d.clientHeight,p=m>0?Math.min(1,Math.max(0,scrollY/m)):0,f=Math.max(.04,p),rx=(20*Math.abs(1-2*f)).toFixed(2);
M.setAttribute("d","M30 10 A20 20 0 0 1 30 50 A"+rx+" 20 0 0 "+(f<.5?0:1)+" 30 10 Z");P.textContent=Math.round(p*100)+"%";B.style.width=(p*100)+"%";}
var t=false;addEventListener("scroll",function(){if(!t){requestAnimationFrame(function(){u();t=false;});t=true;}},{passive:true});u();})();
</script>"""


def esc(s):
    return html.escape(s, quote=True)


def inline(s):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc(s))


def date_fr(iso):
    y, m, d = iso.split("-")
    return "%d %s %s" % (int(d), MONTHS[int(m) - 1], y)


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def site_css():
    src = read("lecteur.html")
    css = src[src.index("<style>") + 7:src.index("</style>")]
    extra = """
  .static-foot{max-width:760px;margin:48px auto 64px;padding:0 20px;font-family:"Manrope",sans-serif;
    font-size:13px;color:var(--ink-dim);text-align:center}
  .static-foot a{color:var(--accent)}
  .about-static{max-width:760px;margin:30px auto 8px;padding:0 20px}
  .about-static p{font-size:16px;color:var(--ink);margin:0 0 14px}
"""
    return css + extra


def parse_index():
    rows = []
    for line in read("INDEX.md").splitlines():
        m = re.match(r"^\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*\[[^\]]*\]\(([^)]+)\)\s*\|", line)
        if m:
            rows.append({"date": m.group(1), "cat": m.group(2), "title": m.group(3), "md": m.group(4)})
    return rows


KHAWATIR = "Khawâtir"
KHAWATIR_ABOUT = ["Khawâtir est l'espace personnel de l'auteur du site, à côté de la revue Kalam &amp; Science. Le mot (خواطر) désigne, dans la langue des maîtres du chemin, les pensées qui traversent le cœur : Qushayri leur consacre un chapitre de sa Risala, où il distingue celles qui viennent d'Allah, de l'ange, de l'âme et du diable.", "On y trouve des traités de tazkiya, la purification de l'âme, écrits par l'auteur et nés d'un cheminement personnel. Ils ne prétendent pas à l'autorité d'un savant : ce sont des réflexions ordonnées et sourcées, adossées au Coran, à la Sunna et aux maîtres du soufisme orthodoxe (Ghazali, al-Muhasibi, Qushayri, Ibn 'Ata'illah, Zarruq), dans le cadre de la doctrine ash'arite et du fiqh malikite.", "La revue Kalam &amp; Science part d'un fait scientifique et le relit à la lumière du kalam. Les Khawâtir partent de l'âme et de son chemin vers Allah : se connaître devant Lui, mettre la science du cœur en pratique au quotidien par des exercices simples, et revenir quand on s'est perdu.", "Chaque texte rassemble ses sources en fin de lecture et sépare ce qui vient de la tradition de ce qui relève de la proposition personnelle de l'auteur. Ce qui y est juste vient d'Allah ; ce qui y est erroné vient de l'auteur."]
FIG_RE = re.compile(r"^!\[([^\]]*)\]\(([^)]+)\)$")


def render_article(md):
    """Même rendu que renderArticle() de lecteur.html : résumé, mots clés, sommaire en ancres,
    plus figures, épigraphe et glossaire (section Khawâtir)."""
    first_label = "" if re.search(r"^# Khawâtir", md, re.M) else "Le fait"
    blocks = [b.strip() for b in re.split(r"\n\s*\n", md.replace("\r\n", "\n")) if b.strip()]
    out, toc, h2count = [], [], 0
    state = {"pending": False}

    def open_fact():
        if state["pending"]:
            state["pending"] = False
            out.append("%%TOC%%")
            if first_label:
                out.append('<div class="section-eyebrow" id="sec0">%s</div>' % first_label)
                toc.append(["sec0", first_label, []])

    nsub = 0
    for b in blocks:
        front = (b.startswith("**Résumé") or b.startswith("**Mots clés")
                 or b.startswith("**Texte de l'auteur") or b.startswith("> "))
        if not (b.startswith("# ") or b.startswith("## ")) and not front:
            open_fact()
        if b.startswith("### "):
            sid = "sub%d" % nsub
            nsub += 1
            if toc:
                toc[-1][2].append((sid, b[4:]))
            out.append('<h3 id="%s">%s</h3>' % (sid, inline(b[4:])))
        elif b.startswith("## "):
            heading = b[3:]
            if h2count == 0:
                state["pending"] = True
            else:
                open_fact()
                hid = "sec%d" % h2count
                c = heading.find(":")
                if c > 0:
                    sub = heading[c + 1:].strip()
                    out.append('<div class="section-eyebrow" id="%s">%s</div>' % (hid, esc(heading[:c].strip())))
                    out.append("<h2>%s</h2>" % inline(sub[:1].upper() + sub[1:]))
                    toc.append([hid, heading[:c].strip(), []])
                else:
                    out.append('<h2 class="solo" id="%s">%s</h2>' % (hid, inline(heading)))
                    toc.append([hid, heading, []])
            h2count += 1
        elif b.startswith("# "):
            continue
        elif b.startswith("**Texte de l'auteur"):
            out.append('<p class="author-note">%s</p>' % inline(b))
        elif b.startswith("> "):
            out.append('<blockquote class="epigraph">%s</blockquote>' % inline(re.sub(r"(?m)^> ?", "", b)))
        elif FIG_RE.match(b):
            cap, src = FIG_RE.match(b).groups()
            out.append('<figure class="fig%s"><img src="%s" alt="%s" loading="lazy">%s</figure>'
                       % ("" if cap else " photo", esc(src), esc(cap),
                          "<figcaption>%s</figcaption>" % inline(cap) if cap else ""))
        elif all(l.startswith("- ") for l in b.split("\n")):
            out.append('<ul class="gloss">%s</ul>' % "".join("<li>%s</li>" % inline(l[2:]) for l in b.split("\n")))
        elif b.startswith("**Résumé"):
            out.append('<p class="abstract">%s</p>' % inline(b))
        elif b.startswith("**Mots clés"):
            out.append('<p class="keywords">%s</p>' % inline(b))
        elif b.startswith("*") and b.endswith("*"):
            out.append('<p class="sources">%s</p>' % inline(b[1:-1]))
        else:
            out.append("<p>%s</p>" % inline(b))
    open_fact()
    body = "\n".join(out)
    nav = ""
    if len(toc) > 1 or (toc and toc[0][2]):
        nav = '<nav class="toc" aria-label="Sommaire"><div class="toc-title">Dans cette lecture</div><ol>'
        for hid, title, subs in toc:
            nav += '<li><a href="#%s">%s</a>' % (hid, inline(title))
            if subs:
                nav += "<ol>" + "".join('<li><a href="#%s">%s</a></li>' % (i, inline(t)) for i, t in subs) + "</ol>"
            nav += "</li>"
        nav += "</ol></nav>"
    return body.replace("%%TOC%%", nav, 1)


def plain(s):
    return re.sub(r"\s+", " ", re.sub(r"[*#_`]", "", s)).strip()


def description(md):
    paras = [b.strip() for b in re.split(r"\n\s*\n", md)
             if b.strip() and not b.lstrip().startswith(("#", "**Texte de l'auteur", "> ", "!["))]
    text = plain(paras[0]) if paras else TAGLINE
    text = re.sub(r"^Résumé\.\s*", "", text)
    if len(text) <= 158:
        return text
    cut = text[:155].rsplit(" ", 1)[0].rstrip(",;:(")
    return cut + "…"


def head(title, desc, canonical, og_type="website", image=None, jsonld=None, prefix=""):
    img = image or DEFAULT_IMAGE
    parts = [
        "<!doctype html>", '<html lang="fr">', "<head>", '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<meta http-equiv="Content-Security-Policy" content="%s">' % CSP,
        '<meta name="referrer" content="strict-origin-when-cross-origin">',
        "<title>%s</title>" % esc(title),
        '<meta name="description" content="%s">' % esc(desc),
        '<meta name="robots" content="index, follow, max-image-preview:large">',
        '<link rel="canonical" href="%s">' % esc(canonical),
        '<meta property="og:site_name" content="%s">' % esc(SITE),
        '<meta property="og:locale" content="fr_FR">',
        '<meta property="og:type" content="%s">' % og_type,
        '<meta property="og:title" content="%s">' % esc(title),
        '<meta property="og:description" content="%s">' % esc(desc),
        '<meta property="og:url" content="%s">' % esc(canonical),
        '<meta property="og:image" content="%s">' % esc(img),
        '<meta name="twitter:card" content="summary_large_image">',
        '<link rel="sitemap" type="application/xml" href="%ssitemap.xml">' % prefix,
        FONTS,
    ]
    if jsonld:
        data = json.dumps(jsonld, ensure_ascii=False).replace("</", "<\\/")
        parts.append('<script type="application/ld+json">%s</script>' % data)
    parts.append("<style>%s</style>" % CSS)
    parts.append("</head>")
    return "\n".join(parts)


def chrome(prefix, kh=False):
    home = prefix + ("khawatir/index.html" if kh else "index.html")
    return ('<div class="chrome"><a class="brand" href="%s"><span class="dot"></span><span id="brandText">%s</span></a>'
            '<div class="chrome-right"><nav class="tabs" aria-label="Sections">'
            '<a class="aboutlink tab%s" href="%sindex.html">Kalam &amp; Science</a>'
            '<a class="aboutlink tab%s" href="%skhawatir/index.html">Khawâtir</a></nav>'
            '<a class="aboutlink" href="%s">À propos</a>'
            '<button class="themebtn" id="themeToggle" title="Changer le thème" aria-label="Changer le thème">'
            '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><circle cx="12" cy="12" r="8.5" '
            'fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" '
            'fill="currentColor"/></svg></button></div></div>'
            % (home, "Âfâq &amp; Anfus", "" if kh else " active", prefix,
               " active" if kh else "", prefix, prefix + ("khawatir/apropos.html" if kh else "apropos.html")))


def foot(prefix):
    return ('<footer class="static-foot">%s · <a href="%sindex.html">Tous les numéros</a> · '
            '<a href="%slecteur.html">Lecteur interactif</a></footer>' % (esc(SITE), prefix, prefix))


PUBLISHER = {"@type": "Organization", "name": SITE, "url": BASE}


def seo_key(md_path):
    return re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.basename(md_path)[:-3])


def page_title(t):
    full = "%s | %s" % (t, SITE)
    return full if len(full) <= 72 else t


def notion_of(key):
    for n in NOTIONS:
        if key in n["items"]:
            return n
    return None


def build_article(r):
    md = read(r["md"])
    page = r["md"][:-3] + ".html"
    jpg = r["md"][:-3] + ".jpg"
    has_cover = os.path.exists(os.path.join(ROOT, jpg))
    title = re.search(r"^##\s+(.+)$", md, re.M).group(1).strip()
    key = seo_key(r["md"])
    seo_title, desc = SEO.get(key, (title, description(md)))
    notion = notion_of(key)
    url = BASE + page
    words = len(plain(md).split())
    minutes = max(1, -(-words // 200))
    img_url = BASE + jpg if has_cover else None
    ld = {
        "@context": "https://schema.org", "@type": "Article", "headline": title[:110],
        "description": desc, "datePublished": r["date"], "dateModified": TODAY,
        "inLanguage": "fr", "articleSection": r["cat"], "wordCount": words,
        "mainEntityOfPage": url, "author": PUBLISHER, "publisher": PUBLISHER,
        "keywords": ["kalam", "ash'arisme", "théologie islamique", r["cat"].lower(), "science et foi"],
    }
    if is_kh(r):
        ld["keywords"] = ["tazkiya", "soufisme", "Ghazali", "Ibn 'Ata'illah", "ash'arisme", "Khawâtir"]
        ld["author"] = {"@type": "Person", "name": "L'auteur du site", "url": BASE}
    if img_url:
        ld["image"] = [img_url]
    prefix = "../"
    cover = ('<img class="cover-hero" src="%s" alt="Illustration du numéro : %s">'
             % (esc(os.path.basename(jpg)), esc(title))) if has_cover else ""
    meta = ('<div class="meta-row"><time datetime="%s">%s</time><span class="dot-sep">&middot;</span>'
            '<span class="cat-badge">%s</span><span class="dot-sep">&middot;</span><span>%d min de lecture</span></div>'
            % (r["date"], date_fr(r["date"]), esc(r["cat"]), minutes))
    doc = "\n".join([
        head(page_title(seo_title), desc, url, "article", img_url, ld, prefix),
        "<body>", chrome(prefix, is_kh(r)),
        ('<main class="reader"><a class="backlink" href="index.html">&larr; Tous les textes</a>' if is_kh(r)
         else '<main class="reader"><a class="backlink" href="../index.html">&larr; Tous les numéros</a>'),
        cover,
        '<article class="article"><h1>%s</h1>%s%s</article>%s</main>' % (
            inline(title), meta, render_article(md),
            ('<a class="backlink notion-link" href="../notions/%s.html">Notion : %s &rarr;</a>'
             % (n["slug"], esc(n["h1"]))) if (n := notion) else ""),
        foot(prefix), MOON_HTML if is_kh(r) else CUP_HTML, THEME_JS, "</body></html>", "",
    ])
    write(page, doc)
    return page, title, has_cover


def card(r, page, title, has_cover, prefix=""):
    img = ('<img class="cover" src="%s" alt="" loading="lazy">'
           % esc(prefix + page[:-5] + ".jpg")) if has_cover else ""
    return ('<a class="card" href="%s">%s<div class="body"><div class="meta"><time datetime="%s">%s</time></div>'
            '<h3>%s</h3></div></a>' % (esc(prefix + page), img, r["date"], date_fr(r["date"]), esc(title)))


def is_kh(r):
    return r["md"].startswith("khawatir/")


def build_listing(rows, built, kh):
    prefix = "../" if kh else ""
    by_cat = {}
    for r, (page, title, has_cover) in zip(rows, built):
        if is_kh(r) != kh:
            continue
        by_cat.setdefault(r["cat"], []).append(card(r, page[len("khawatir/"):] if kh else page, title, has_cover))
    if not by_cat:
        return None
    chips = "".join('<a class="chip" href="#cat-%s">%s</a>' % (esc(c.lower()), esc(c)) for c in by_cat)
    groups = "".join('<h2 class="group-label" id="cat-%s">%s</h2><div class="grid">%s</div>'
                     % (esc(c.lower()), esc(c), "".join(cs)) for c, cs in by_cat.items())
    if kh:
        url = BASE + "khawatir/index.html"
        title = "Khawâtir | %s" % SITE
        desc = ("Khawâtir : les traités de tazkiya de l'auteur d'Âfâq & Anfus, adossés au Coran, "
                "à la Sunna et au soufisme orthodoxe ash'arite.")
        ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Khawâtir", "url": url,
              "inLanguage": "fr", "description": desc, "publisher": PUBLISHER}
        hero = ('<header class="hero"><div class="inner"><div class="eyebrow">Textes de l\'auteur</div>'
                "<h1>Khawâtir</h1><p>Les traités de tazkiya de l'auteur : purifier le cœur sur le chemin vers Allah.</p>"
                '<a class="hero-link" href="../lecteur.html#/khawatir">Ouvrir le lecteur interactif &rarr;</a></div></header>')
        about = "".join("<p>%s</p>" % p for p in KHAWATIR_ABOUT)
        out = "khawatir/index.html"
    else:
        url, title = BASE, "%s : kalam, science et tazkiya" % SITE
        desc = ("Un fait scientifique récent relu à la lumière du kalam ash'arite : causalité, contingence, "
                "origine du monde. Physique, médecine, biologie, astronomie.")
        ld = {"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": BASE,
              "inLanguage": "fr", "description": TAGLINE, "publisher": PUBLISHER}
        hero = ('<header class="hero"><div class="inner"><div class="eyebrow">Lecture du matin</div>'
                "<h1>Veille Kalam &amp; Science</h1><p>%s</p>"
                '<a class="hero-link" href="lecteur.html">Ouvrir le lecteur interactif &rarr;</a></div></header>' % esc(TAGLINE))
        about = (
            "<p>Chaque numéro de Veille Kalam &amp; Science retient un fait scientifique récent (physique, médecine, "
            "biologie ou astronomie) et le relit à la lumière du kalam ash'arite, la théologie rationnelle classique "
            "de l'islam sunnite. Chaque numéro expose d'abord le fait, sourcé avec précision, puis la doctrine "
            "ash'arite pour elle-même (Ghazali, Juwayni, Baqillani, Razi, Taftazani, Sanusi, Bajuri et d'autres), "
            "avec ses preuves, ses débats internes et les objections des mu'tazilites et des philosophes.</p>"
            "<p>Le pont entre les deux distingue toujours un lien direct, où le fait illustre concrètement la thèse, "
            "d'un lien indirect, où il n'en est qu'un écho. Aucun lien n'est forcé.</p>")
        out = "index.html"
    doc = "\n".join([
        head(title, desc, url, "website", None, ld, prefix),
        "<body>", chrome(prefix, kh), hero,
        '<section class="about-static" id="apropos">%s</section>' % about,
        ('<main class="wrap"><nav class="filters" aria-label="Catégories">%s</nav>%s</main>' % (chips, groups)) if kh
        else home_main(rows, built, chips, groups),
        foot(prefix), THEME_JS, "</body></html>", "",
    ])
    write(out, doc)
    return out


def home_main(rows, built, chips, groups):
    """Accueil rangé par notion (vue par défaut), avec une bascule vers la vue par discipline."""
    by_key = {seo_key(r["md"]): (r, b) for r, b in zip(rows, built)}
    sections = []
    for n in NOTIONS:
        cards = "".join(card(by_key[k][0], *by_key[k][1]) for k in n["items"])
        sections.append(
            '<h2 class="group-label notion-head" id="notion-%s"><span>%s</span>'
            '<a class="notion-more" href="notions/%s.html">Introduction &rarr;</a></h2><div class="grid">%s</div>'
            % (n["slug"], esc(n["h1"]), n["slug"], cards))
    switch = ('<div class="viewswitch" role="tablist" aria-label="Ranger les numéros">'
              '<button class="chip active" data-view="notion" role="tab">Par notion</button>'
              '<button class="chip" data-view="cat" role="tab">Par discipline</button></div>')
    js = ("<script>(function(){var b=document.querySelectorAll('.viewswitch .chip');"
          "function show(v){document.getElementById('view-notion').hidden=v!=='notion';"
          "document.getElementById('view-cat').hidden=v!=='cat';"
          "b.forEach(function(x){x.classList.toggle('active',x.dataset.view===v);});}"
          "b.forEach(function(x){x.addEventListener('click',function(){show(x.dataset.view);"
          "history.replaceState(null,'',x.dataset.view==='cat'?'#disciplines':'#notions');});});"
          "var h=location.hash;if(h.indexOf('#cat-')===0||h==='#disciplines')show('cat');})();</script>")
    return ('<main class="wrap">%s<div id="view-notion">%s%s</div>'
            '<div id="view-cat" hidden><nav class="filters" aria-label="Disciplines">%s</nav>%s</div></main>%s'
            % (switch, notions_block(""), "".join(sections), chips, groups, js))


def notions_block(prefix):
    cards = "".join(
        '<a class="card notion-card" href="#notion-%s"><div class="body"><div class="meta">%d numéros</div>'
        '<h3>%s</h3></div></a>' % (n["slug"], len(n["items"]), esc(n["h1"])) for n in NOTIONS)
    return '<div class="grid notion-grid" id="notions">%s</div>' % cards


def build_notions(rows, built):
    by_key = {seo_key(r["md"]): (r, b) for r, b in zip(rows, built)}
    out = []
    for n in NOTIONS:
        path = "notions/%s.html" % n["slug"]
        url = BASE + path
        cards, parts = [], []
        for k in n["items"]:
            r, (page, title, has_cover) = by_key[k]
            cards.append(card(r, page, title, has_cover, "../"))
            parts.append({"@type": "ListItem", "position": len(parts) + 1, "url": BASE + page, "name": title})
        ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": n["h1"], "url": url,
              "inLanguage": "fr", "description": n["desc"], "publisher": PUBLISHER,
              "mainEntity": {"@type": "ItemList", "itemListElement": parts}}
        others = "".join('<a class="chip" href="%s.html">%s</a>' % (o["slug"], esc(o["h1"]))
                         for o in NOTIONS if o is not n)
        doc = "\n".join([
            head(page_title(n["title"]), n["desc"], url, "website", None, ld, "../"),
            "<body>", chrome("../"),
            '<header class="hero"><div class="inner"><div class="eyebrow">Notion de kalam</div><h1>%s</h1>'
            '<p>%d numéros de Kalam &amp; Science, du fait scientifique à la doctrine ash\'arite.</p></div></header>'
            % (esc(n["h1"]), len(n["items"])),
            '<section class="about-static">%s</section>' % "".join("<p>%s</p>" % p for p in n["intro"]),
            '<main class="wrap"><h2 class="group-label">Les numéros</h2><div class="grid">%s</div>'
            '<h2 class="group-label">Autres notions</h2><nav class="filters notion-others" aria-label="Autres notions">%s</nav>'
            '<a class="backlink" href="../index.html">&larr; Tous les numéros</a></main>' % ("".join(cards), others),
            foot("../"), THEME_JS, "</body></html>", ""])
        write(path, doc)
        out.append((path, n["h1"], False))
    return out


def sync_notions_js():
    """Recopie la liste des notions dans le lecteur interactif et le gabarit de l'appli."""
    data = json.dumps([{"slug": n["slug"], "h1": n["h1"], "items": n["items"]} for n in NOTIONS],
                      ensure_ascii=False).replace("</", "<\\/")
    for path, href in (("lecteur.html", ""), ("tools/app-tel.template.html", BASE)):
        src = read(path)
        new = re.sub(r"/\*NOTIONS_START\*/.*?/\*NOTIONS_END\*/",
                     lambda m: "/*NOTIONS_START*/var NOTIONS = %s, NOTION_HREF = %s;/*NOTIONS_END*/" % (data, json.dumps(href)),
                     src, count=1, flags=re.S)
        if new != src:
            write(path, new)


def sync_lecteur_canonical():
    src = read("lecteur.html")
    new = re.sub(r'(<link rel="canonical" href=")[^"]*(">)', r"\g<1>%s\g<2>" % BASE, src, count=1)
    if new != src:
        write("lecteur.html", new)


def build_about(kh):
    prefix = "../" if kh else ""
    out = "khawatir/apropos.html" if kh else "apropos.html"
    if kh:
        eyebrow, h1, sub = ("Pourquoi Khawâtir", "Khawâtir, les pensées du cœur",
                            "Des traités de tazkiya écrits par l'auteur, sourcés, à côté de la revue Kalam &amp; Science.")
        paras, back = KHAWATIR_ABOUT, '<a class="backlink" href="index.html">&larr; Tous les textes</a>'
    else:
        eyebrow, h1, sub = ("Pourquoi ce site", "Kalam &amp; Science",
                            "Un fait scientifique, une doctrine ash'arite classique, et le pont (direct ou indirect) entre les deux.")
        paras, back = KALAM_ABOUT, '<a class="backlink" href="index.html">&larr; Tous les numéros</a>'
    title = "À propos%s | %s" % (" de Khawâtir" if kh else "", SITE)
    desc = "Pourquoi Âfâq & Anfus : le nom vient de Fussilat 41:53, les signes dans les horizons et dans les âmes."
    doc = "\n".join([
        head(title, desc, BASE + out, "website", None, None, prefix),
        "<body>", chrome(prefix, kh),
        '<header class="hero"><div class="inner"><div class="eyebrow">%s</div><h1>%s</h1><p>%s</p></div></header>' % (eyebrow, h1, sub),
        '<main class="wrap"><div class="about-body">%s%s</div></main>' % ("".join("<p>%s</p>" % p for p in NAME_ABOUT + paras), back),
        foot(prefix), THEME_JS, "</body></html>", "",
    ])
    write(out, doc)
    return out


def build_extras(built):
    urls = [(BASE, TODAY, "weekly", "1.0")] + [
        (BASE + p, PAGE_DATES.get(p, TODAY), "monthly", "0.9" if p.startswith("notions/") else "0.8")
        for p, _, _ in built]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, lm, cf, pr in urls:
        sm.append("  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>%s</changefreq><priority>%s</priority></url>"
                  % (esc(u), lm, cf, pr))
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: %ssitemap.xml\n" % BASE)
    write(".nojekyll", "")
    doc = "\n".join([
        head("Page introuvable | %s" % SITE, "Cette page n'existe pas.", BASE + "404.html", prefix=PATH)
        .replace('content="index, follow, max-image-preview:large"', 'content="noindex"'),
        "<body>", chrome(PATH),
        '<main class="wrap"><div class="empty"><h1>Page introuvable</h1>'
        '<p><a class="backlink" href="%sindex.html">&larr; Tous les numéros</a></p></div></main>' % PATH,
        THEME_JS, "</body></html>", ""])
    write("404.html", doc)


TODAY = date.today().isoformat()
PAGE_DATES = {}
DEFAULT_IMAGE = BASE + "biologie/2026-11-17-corneilles-regard-humain.jpg"
CSS = site_css()

if __name__ == "__main__":
    rows = parse_index()
    for r in rows:
        if os.path.exists(os.path.join(ROOT, r["md"][:-3] + ".jpg")):
            DEFAULT_IMAGE = BASE + r["md"][:-3] + ".jpg"
            break
    built = [build_article(r) for r in rows]
    PAGE_DATES = {b[0]: r["date"] for r, b in zip(rows, built)}
    notion_pages = build_notions(rows, built)
    build_listing(rows, built, False)
    for kh_about in (False, True):
        built.append((build_about(kh_about), "À propos", False))
    kh = build_listing(rows, built, True)
    if kh:
        built.append((kh, "Khawâtir", False))
    build_extras(built + notion_pages)
    sync_lecteur_canonical()
    sync_notions_js()
    print("OK : %d pages d'article, index.html, sitemap.xml, robots.txt, 404.html" % len(built))
