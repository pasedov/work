# -*- coding: utf-8 -*-
"""Генератор статического сайта «Стерильный мир» (прототип)."""
import os
import json

from _data import (COMPANY, DIRECTIONS, PRODUCTS, PUBLICATIONS, FAQ,
                   LICENSES, SERVICES, STEPS, COMPANY_FACTS)

ROOT = r"C:\Dev\sterileworld.ru\workspace"

PRODUCT_ORDER = {
    "perekis-vodoroda": ["perekis-asepticheskaya", "perekis-medicinskaya",
                         "perekis-dlya-basseynov", "perekis-marka-a", "perekis-marka-b",
                         "perekis-50", "perekis-60", "perekis-reaktivnaya"],
    "naduksusnaya-kislota": ["nuk-5", "nuk-10", "nuk-15", "nuk-15-elektroprovodny"],
    "uksusnaya-kislota": ["uksusnaya-ledyanaya", "uksusnaya-tehnicheskaya",
                          "uksusnaya-pischevaya", "uksusnaya-osobo-chistaya"],
    "promyshlennaya-tara": ["evrokub-1000", "bochka-metallicheskaya",
                            "bochka-polimernaya", "kanistry"],
}

FAQ_RELEVANT = {
    "perekis-vodoroda": [0, 7, 8],
    "naduksusnaya-kislota": [1, 2, 3],
    "uksusnaya-kislota": [4, 7, 8],
    "promyshlennaya-tara": [5, 6, 8],
}

DIR_BY_SLUG = {d["slug"]: d for d in DIRECTIONS}


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", path)


def R(depth):
    return "../" * depth


# ---------------------------------------------------------------------------
# Иконки
# ---------------------------------------------------------------------------
_ICONS = {
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 5L2 7"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
    "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    "flask": '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3"/>',
    "truck": '<path d="M1 4h14v12H1zM15 9h4l4 4v3h-8z"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/>',
    "drop": '<path d="M12 2s6 6.5 6 11a6 6 0 0 1-12 0C6 8.5 12 2 12 2z"/>',
    "award": '<circle cx="12" cy="8" r="6"/><path d="M15.5 13 17 22l-5-3-5 3 1.5-9"/>',
    "factory": '<path d="M2 20h20M4 20V9l6 4V9l6 4V6h4v14"/>',
    "box": '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M19.1 4.9 17 7M7 17l-2.1 2.1"/>',
    "license": '<path d="M12 3 4 6v6c0 5 3.4 8.1 8 9 4.6-.9 8-4 8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "cert": '<circle cx="12" cy="8" r="5"/><path d="M12 13v8M8.5 17.5 12 21l3.5-3.5"/>',
}


def icon(name, cls=""):
    body = _ICONS.get(name, _ICONS["check"])
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true">{body}</svg>')


# ---------------------------------------------------------------------------
# JSON-LD
# ---------------------------------------------------------------------------
def org_jsonld():
    return {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": COMPANY["name"],
        "alternateName": "Стерильный мир",
        "url": COMPANY["site"],
        "logo": COMPANY["site"] + "assets/img/logo.png",
        "email": COMPANY["email"],
        "telephone": COMPANY["phone"],
        "taxID": COMPANY["inn"],
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Дзержинск",
            "addressRegion": "Нижегородская область",
            "streetAddress": "Автозаводское шоссе, 66А",
            "addressCountry": "RU",
        },
    }


def breadcrumb_jsonld(items):
    lst = [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
           for i, (n, u) in enumerate(items)]
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": lst}


def product_jsonld(p, slug, depth):
    d = DIR_BY_SLUG[p["dir"]]
    url = COMPANY["site"] + "produkciya/" + p["dir"] + "/" + slug + ".html"
    bc = breadcrumb_jsonld([
        ("Главная", COMPANY["site"]),
        ("Продукция", COMPANY["site"] + "produkciya.html"),
        (d["name"], COMPANY["site"] + "produkciya/" + d["slug"] + ".html"),
        (p["name"], url),
    ])
    product = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": p["name"],
        "description": p["short"],
        "image": COMPANY["site"] + "assets/img/" + p["img"],
        "brand": {"@type": "Brand", "name": COMPANY["name"]},
        "category": d["name"],
        "offers": {
            "@type": "Offer",
            "priceCurrency": "RUB",
            "availability": "https://schema.org/InStock",
            "description": "Цена по запросу",
        },
    }
    return [product, bc]


def faq_jsonld():
    items = []
    for q, a in FAQ:
        items.append({
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        })
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": items}


def article_jsonld(pub):
    url = COMPANY["site"] + "publikacii/" + pub["slug"] + ".html"
    return {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": pub["title"],
        "description": pub["excerpt"],
        "datePublished": pub["date"],
        "image": COMPANY["site"] + "assets/img/" + pub["img"],
        "author": {"@type": "Organization", "name": COMPANY["name"]},
        "publisher": {"@type": "Organization", "name": COMPANY["name"]},
        "mainEntityOfPage": url,
    }


def ld_script(data):
    return '<script type="application/ld+json">' + \
        json.dumps(data, ensure_ascii=False) + '</script>'


# ---------------------------------------------------------------------------
# Шапка / подвал
# ---------------------------------------------------------------------------
def head(title, desc, depth, ld=()):
    base = R(depth)
    parts = ['<!DOCTYPE html>', '<html lang="ru">', '<head>', '<meta charset="UTF-8">',
             '<meta name="viewport" content="width=device-width, initial-scale=1">',
             f'<title>{title}</title>',
             f'<meta name="description" content="{desc}">',
             f'<link rel="icon" type="image/png" href="{base}assets/img/logo.png">',
             f'<link rel="stylesheet" href="{base}assets/css/style.css">']
    for item in ld:
        parts.append(ld_script(item))
    parts.append('</head>')
    return "\n".join(parts)


def nav_items():
    return [
        ("index", "Главная", "index.html", None),
        ("produkciya", "Продукция", "produkciya.html", "mega"),
        ("proizvodstvo", "Производство", "proizvodstvo.html", None),
        ("expertiza", "Экспертиза", "publikacii.html", [
            ("publikacii", "Публикации", "publikacii.html"),
            ("faq", "Ответы на вопросы", "voprosy-otvety.html"),
            ("licenzii", "Лицензии и сертификаты", "licenzii.html"),
        ]),
        ("about", "О компании", "o-kompanii.html", None),
        ("kontakty", "Контакты", "kontakty.html", None),
    ]


def mega_menu(depth):
    base = R(depth)
    cols = []
    for d in DIRECTIONS:
        slugs = PRODUCT_ORDER[d["slug"]]
        links = []
        for s in slugs:
            p = PRODUCTS[s]
            links.append(
                f'<li><a href="{base}produkciya/{d["slug"]}/{s}.html">{p["name"].split("(")[0].strip()}</a></li>')
        cols.append(
            f'<div><h4><a href="{base}produkciya/{d["slug"]}.html">{d["name"]}</a></h4>'
            f'<ul>{"".join(links)}</ul></div>')
    return (f'<div class="mega">{"".join(cols)}'
            f'<div><a class="mega-all" href="{base}produkciya.html">Весь каталог →</a></div></div>')


def header(depth, active="index"):
    base = R(depth)
    c = COMPANY
    chev = ('<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="2.2"><path d="m6 9 6 6 6-6"/></svg>')
    lis = []
    for key, label, href, sub in nav_items():
        on = key == active or (isinstance(sub, list) and any(s[0] == active for s in sub))
        cls = ' class="on"' if on else ''
        if sub == "mega":
            lis.append(f'<li{cls}><a href="{base}{href}">{label}{chev}</a>')
            lis.append(mega_menu(depth))
            lis.append('</li>')
        elif isinstance(sub, list):
            drop = "".join(f'<li><a href="{base}{h}">{l}</a></li>' for _, l, h in sub)
            lis.append(f'<li{cls}><a href="{base}{href}">{label}{chev}</a><ul class="drop">{drop}</ul></li>')
        else:
            lis.append(f'<li{cls}><a href="{base}{href}">{label}</a></li>')
    nav = "".join(lis)
    return f'''
<header>
  <div class="top">
    <div class="wrap top-in">
      <a href="{c["phone_href"]}">{icon("phone")}{c["phone"]}</a>
      <a href="mailto:{c["email"]}">{icon("mail")}{c["email"]}</a>
      <span class="right"><span>{icon("pin")}{c["city"]}</span></span>
    </div>
  </div>
  <div class="head">
    <div class="wrap head-in">
      <a class="brand" href="{base}index.html">
        <img class="brand-mark" src="{base}assets/img/logo.png" alt="Логотип «Стерильный мир»" width="48" height="48">
        <span><b>{c["short"]}</b><i>{c["tagline"]}</i></span>
      </a>
      <nav class="nav" aria-label="Основное меню">{nav}
        <li class="cta"><a class="btn btn-pri btn-sm" href="{base}kontakty.html#zayavka">Запросить цену</a></li>
      </nav>
      <button class="burger" aria-label="Меню"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>'''


def footer(depth):
    base = R(depth)
    c = COMPANY
    prod_links = "".join(
        f'<li><a href="{base}produkciya/{d["slug"]}.html">{d["name"]}</a></li>'
        for d in DIRECTIONS)
    return f'''
<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <div class="foot-brand">
          <span class="foot-chip"><img src="{base}assets/img/logo.png" alt="Логотип «Стерильный мир»"></span>
          <span><b>{c["short"]}</b><i>{c["tagline"]}</i></span>
        </div>
        <p class="about-txt">Производитель и поставщик химической продукции и промышленной тары. Собственное производство дезинфицирующих и моющих средств в Дзержинске.</p>
      </div>
      <div>
        <h4>Разделы</h4>
        <ul>
          <li><a href="{base}index.html">Главная</a></li>
          <li><a href="{base}produkciya.html">Продукция</a></li>
          <li><a href="{base}proizvodstvo.html">Производство</a></li>
          <li><a href="{base}publikacii.html">Публикации</a></li>
          <li><a href="{base}voprosy-otvety.html">Ответы на вопросы</a></li>
          <li><a href="{base}licenzii.html">Лицензии и сертификаты</a></li>
          <li><a href="{base}o-kompanii.html">О компании</a></li>
          <li><a href="{base}kontakty.html">Контакты</a></li>
        </ul>
      </div>
      <div>
        <h4>Продукция</h4>
        <ul>{prod_links}</ul>
      </div>
      <div>
        <h4>Контакты</h4>
        <div class="foot-c">{icon("phone")}<a href="{c["phone_href"]}">{c["phone"]}</a></div>
        <div class="foot-c">{icon("mail")}<a href="mailto:{c["email"]}">{c["email"]}</a></div>
        <div class="foot-c">{icon("pin")}<span>{c["city"]}</span></div>
        <div class="foot-c">{icon("truck")}<a href="mailto:{c["buyback"]["email"]}">{c["buyback"]["email"]}</a></div>
      </div>
    </div>
    <div class="foot-bot">
      <span>© <span data-year>2026</span> {c["name"]} · ИНН {c["inn"]}</span>
      <span>Информация на сайте не является публичной офертой</span>
    </div>
  </div>
</footer>
<script src="{base}assets/js/main.js"></script>'''


# ---------------------------------------------------------------------------
# Компоненты
# ---------------------------------------------------------------------------
def form_capture(depth, title="Запросить цену",
                 sub="Оставьте контакты — менеджер свяжется с вами и подготовит предложение."):
    base = R(depth)
    opts = "".join(f'<option value="{d["name"]}">{d["name"]}</option>' for d in DIRECTIONS)
    return f'''
<div class="form-card" id="zayavka">
  <h3>{title}</h3>
  <p class="form-sub">{sub}</p>
  <form data-capture novalidate>
    <div class="f-grid">
      <div class="field"><label>Имя <span>*</span></label>
        <input type="text" name="name" placeholder="Ваше имя" data-required></div>
      <div class="field"><label>Телефон <span>*</span></label>
        <input type="tel" name="phone" placeholder="+7 (___) ___-__-__" data-required></div>
      <div class="field"><label>Email</label>
        <input type="email" name="email" placeholder="you@company.ru"></div>
      <div class="field"><label>Компания</label>
        <input type="text" name="company" placeholder="Название компании"></div>
      <div class="field full"><label>Что вас интересует</label>
        <select name="subject"><option value="">— выберите направление —</option>{opts}<option value="Другое">Другое</option></select></div>
      <div class="field full"><label>Сообщение</label>
        <textarea name="message" placeholder="Наименование, объём, город доставки…"></textarea></div>
    </div>
    <p class="agree">Нажимая «Отправить», вы соглашаетесь на обработку персональных данных.</p>
    <button class="btn btn-pri btn-lg" type="submit">Отправить заявку {icon("arrow")}</button>
    <div class="form-ok">{icon("check")}<span>Спасибо! Заявка отправлена — менеджер свяжется с вами в ближайшее время.</span></div>
  </form>
</div>'''


def crumbs(depth, items):
    base = R(depth)
    out = ['<div class="crumbs">']
    for i, (label, href) in enumerate(items):
        if i:
            out.append('<span class="sep">/</span>')
        if href:
            out.append(f'<a href="{base}{href}">{label}</a>')
        else:
            out.append(f'<span>{label}</span>')
    out.append('</div>')
    return "".join(out)


def page_hero(depth, title, lead, crumb_items, eyebrow=None):
    ey = f'<span class="eyebrow">{eyebrow}</span>' if eyebrow else ''
    return f'''
<section class="page-hero">
  <div class="wrap">
    {crumbs(depth, crumb_items)}
    {ey}
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>'''


def prod_card(depth, slug):
    base = R(depth)
    p = PRODUCTS[slug]
    d = DIR_BY_SLUG[p["dir"]]
    return f'''
<article class="prod">
  <a class="pimg" href="{base}produkciya/{d["slug"]}/{slug}.html"><img src="{base}assets/img/{p["img"]}" alt="{p["name"]}"></a>
  <h3><a href="{base}produkciya/{d["slug"]}/{slug}.html">{p["name"]}</a></h3>
  <p>{p["short"]}</p>
  <div class="price">{p.get("price", "Цена по запросу")}</div>
  <a class="prod-more" href="{base}produkciya/{d["slug"]}/{slug}.html">Подробнее {icon("arrow")}</a>
</article>'''


def direction_card(depth, slug):
    base = R(depth)
    d = DIR_BY_SLUG[slug]
    return f'''
<a class="tile" href="{base}produkciya/{slug}.html">
  <img src="{base}assets/img/{d["img"]}" alt="{d["name"]}">
  <div class="tile-b">
    <div><h3>{d["name"]}</h3><small>{d["tagline"]}</small></div>
    <span class="tile-go">{icon("arrow")}</span>
  </div>
</a>'''


def cta_band(depth, title, text, href, label="Получить консультацию"):
    base = R(depth)
    return f'''
<div class="cta-band">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div><a class="btn btn-teal btn-lg" href="{base}{href}">{label} {icon("arrow")}</a></div>
</div>'''


DIR_TAGS = {
    "perekis-vodoroda": "Перекись водорода",
    "naduksusnaya-kislota": "Надуксусная кислота",
    "uksusnaya-kislota": "Уксусная кислота",
    "promyshlennaya-tara": "Промышленная тара",
}


def featured_post(depth, pub):
    base = R(depth)
    return (f'<article class="post-featured">'
            f'<div class="post-img"><img src="{base}assets/img/{pub["img"]}" alt="{pub["title"]}"></div>'
            f'<div class="post-b"><div class="post-meta"><span class="tag">{pub["tag"]}</span><span>{pub["date"]}</span></div>'
            f'<h3><a href="{base}publikacii/{pub["slug"]}.html">{pub["title"]}</a></h3>'
            f'<p>{pub["excerpt"]}</p>'
            f'<a class="lnk" href="{base}publikacii/{pub["slug"]}.html">Читать {icon("arrow")}</a></div></article>')


def publications_block(depth, direction_slug):
    base = R(depth)
    tag = DIR_TAGS.get(direction_slug)
    posts = [p for p in PUBLICATIONS if p["tag"] == tag]
    if not posts:
        return ""
    cards = "".join(featured_post(depth, p) for p in posts)
    return f'''
<section class="section bg">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">Публикации</span><h2>Экспертные материалы по направлению</h2></div>
      <a class="lnk" href="{base}publikacii.html">Все публикации {icon("arrow")}</a>
    </div>
    {cards}
  </div>
</section>'''


DIR_DOCS = {
    "perekis-vodoroda": [
        ("Декларация ТР ТС 029/2012", "Перекись водорода асептическая соответствует требованиям ТР ТС для пищевого применения.", "cert"),
        ("Паспорт качества", "На каждую партию с указанием концентрации и даты изготовления.", "doc"),
        ("Декларации соответствия", "На технические марки А и Б по ГОСТ 177-88.", "cert"),
        ("Документы на перевозку", "Аварийная карточка и сопроводительные документы для опасных грузов.", "truck"),
    ],
    "naduksusnaya-kislota": [
        ("Свидетельство о госрегистрации", "На дезинфицирующие средства на основе НУК для применения в пищепроме.", "cert"),
        ("Паспорт качества", "На каждую партию с показателями и датой изготовления.", "doc"),
        ("Инструкция по применению", "Режимы дозирования и приготовления рабочих растворов.", "doc"),
        ("Документы на перевозку", "Сопроводительные документы для опасных грузов.", "truck"),
    ],
    "uksusnaya-kislota": [
        ("Паспорт качества", "На каждую партию: концентрация и показатели по ГОСТ 19814-74.", "doc"),
        ("Декларации соответствия", "На технические и пищевые марки уксусной кислоты.", "cert"),
        ("Пищевая Е260", "Соответствие требованиям для пищевого применения.", "shield"),
        ("Документы на перевозку", "Сопроводительные документы для опасных грузов.", "truck"),
    ],
    "promyshlennaya-tara": [
        ("Лицензия на отходы I–IV класса", "Право на сбор, транспортирование и утилизацию тары из-под опасных веществ.", "license"),
        ("Сертификат на тару", "На еврокубы, бочки и канистры для химических и пищевых продуктов.", "cert"),
        ("Акты утилизации", "Закрывающие документы при приёмке б/у тары на утилизацию.", "doc"),
        ("Сертификаты ООН (UN)", "Для тары под опасные грузы, где это применимо.", "shield"),
    ],
}


def documents_block(depth, direction_slug):
    base = R(depth)
    docs = DIR_DOCS.get(direction_slug, [])
    if not docs:
        return ""
    cards = "".join(
        f'<div class="doc"><span class="doc-ic">{icon(k)}</span><h3>{t}</h3><p>{x}</p></div>'
        for t, x, k in docs)
    return f'''
<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">Лицензии и сертификаты</span><h2>Документы направления</h2></div>
      <a class="lnk" href="{base}licenzii.html">Все документы {icon("arrow")}</a>
    </div>
    <div class="docs">{cards}</div>
  </div>
</section>'''


def directions_block(depth):
    base = R(depth)
    tiles = "".join(direction_card(depth, d["slug"]) for d in DIRECTIONS)
    return f'''
<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">Направления</span><h2>Наша продукция</h2></div>
      <a class="lnk" href="{base}produkciya.html">Весь каталог {icon("arrow")}</a>
    </div>
    <div class="tiles">{tiles}</div>
  </div>
</section>'''


def publication_related_block(depth, pub):
    base = R(depth)
    direction_slug = None
    for slug, tag in DIR_TAGS.items():
        if tag == pub["tag"]:
            direction_slug = slug
            break
    if not direction_slug:
        return ""
    d = DIR_BY_SLUG[direction_slug]
    slugs = pub.get("products", [])
    cards = "".join(prod_card(depth, s) for s in slugs if s in PRODUCTS)
    return f'''
<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">По теме публикации</span><h2>Направление и товарные позиции</h2></div>
      <a class="lnk" href="{base}produkciya/{direction_slug}.html">Направление «{d["name"]}» {icon("arrow")}</a>
    </div>
    <div class="prods">{cards}</div>
  </div>
</section>'''


# ---------------------------------------------------------------------------
# Страницы
# ---------------------------------------------------------------------------
def render_index():
    depth = 0
    base = R(depth)
    c = COMPANY
    best = ["perekis-asepticheskaya", "nuk-15", "uksusnaya-pischevaya",
            "perekis-marka-a", "evrokub-1000", "bochka-metallicheskaya"]
    stats = "".join(
        f'<div class="hero-stat"><b>{v}<span>{u}</span></b><i>{t}</i></div>'
        for v, u, t in c["stats"])
    tiles = "".join(direction_card(depth, d["slug"]) for d in DIRECTIONS)
    prods = "".join(prod_card(depth, s) for s in best)
    docs = "".join(
        f'<div class="doc"><span class="doc-ic">{icon(k)}</span><h3>{t}</h3><p>{x}</p></div>'
        for t, x, k in LICENSES[:4])
    serv = "".join(
        f'<div class="card"><span class="ic teal">{icon(k)}</span><h3>{t}</h3><p>{x}</p></div>'
        for (t, x), k in zip(SERVICES, ["truck", "drop", "box", "shield"]))
    steps = "".join(
        f'<div class="step"><span class="step-num">0{i+1}</span><span class="step-ic">{icon(k)}</span><h3>{t}</h3><p>{x}</p></div>'
        for i, ((t, x), k) in enumerate(zip(STEPS, ["clock", "doc", "award", "truck"])))
    posts = "".join(
        f'<article class="post"><div class="post-img"><img src="{base}assets/img/{p["img"]}" alt=""></div>'
        f'<div class="post-b"><div class="post-meta"><span class="tag">{p["tag"]}</span><span>{p["date"]}</span></div>'
        f'<h3><a href="{base}publikacii/{p["slug"]}.html">{p["title"]}</a></h3><p>{p["excerpt"]}</p>'
        f'<a class="lnk" href="{base}publikacii/{p["slug"]}.html">Читать {icon("arrow")}</a></div></article>'
        for p in PUBLICATIONS[:3])
    ld = [org_jsonld()]
    html = head("Стерильный мир — химическая продукция и промышленная тара",
                "ООО «Стерильный мир» — производитель и поставщик перекиси водорода, надуксусной и уксусной кислоты, промышленной тары. Собственное производство дезинфицирующих средств в Дзержинске.",
                depth, ld)
    html += header(depth, "index")
    html += f'''
<main>
  <section class="hero">
    <div class="hero-grid">
      <div>
        <span class="hero-tag">{icon("drop")}Собственное производство</span>
        <h1>Химические решения <em>для промышленности</em></h1>
        <p class="lead">Производим и поставляем перекись водорода, надуксусную и уксусную кислоту, промышленную тару. Дезинфицирующие средства собственного производства с паспортом качества на каждую партию.</p>
        <div class="hero-btns">
          <a class="btn btn-teal btn-lg" href="{base}produkciya.html">Каталог продукции {icon("arrow")}</a>
          <a class="btn btn-ghost btn-lg" href="{base}kontakty.html#zayavka">Запросить цену</a>
        </div>
        <div class="hero-stats">{stats}</div>
      </div>
      <div class="hero-vis">
        <img src="{base}assets/img/hero.png" alt="Продукция и производство">
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head">
        <div><span class="eyebrow">Основные направления</span><h2>Что мы производим и поставляем</h2></div>
        <a class="lnk" href="{base}produkciya.html">Весь каталог {icon("arrow")}</a>
      </div>
      <div class="tiles">{tiles}</div>
    </div>
  </section>

  <section class="section bg">
    <div class="wrap">
      <div class="section-head">
        <div><span class="eyebrow">Лучшие предложения</span><h2>Позиции, которые держим на складе</h2></div>
        <a class="lnk" href="{base}produkciya.html">Смотреть все {icon("arrow")}</a>
      </div>
      <div class="prods">{prods}</div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="about">
        <div>
          <span class="eyebrow">О компании</span>
          <h2>Собственное производство в Дзержинске</h2>
          <p class="lead"><b>{c["name"]}</b> — производитель и поставщик химической продукции и промышленной тары. Работаем в Дзержинске Нижегородской области — историческом центре химической отрасли России. У нас собственное производство дезинфицирующих и моющих средств, а также прямые договоры с заводами-изготовителями.</p>
          <p class="lead">Среди клиентов — пищевые, молочные, пивоваренные и мясоперерабатывающие производства, промышленные предприятия и дистрибьюторы России и СНГ.</p>
          <a class="btn btn-pri" href="{base}o-kompanii.html">Подробнее о компании {icon("arrow")}</a>
        </div>
        <div class="about-vis"><img src="{base}assets/img/about.jpg" alt="Производство"></div>
      </div>
    </div>
  </section>

  <section class="section tint">
    <div class="wrap">
      <div class="buy">
        <div>
          <h2>Покупаем б/у еврокубы и бочки по всей России</h2>
          <p>Выкупаем освободившуюся тару от одной машины. Оцениваем по фотографиям, вывозим собственным транспортом, рассчитываемся по договору.</p>
          <ul class="buy-list">
            <li>{icon("check")}Оценка партии по фотографиям в день обращения</li>
            <li>{icon("check")}Вывоз собственным транспортом из любого региона РФ</li>
            <li>{icon("check")}Безналичный расчёт с полным пакетом документов</li>
            <li>{icon("check")}Тара из-под опасных веществ принимается на утилизацию</li>
          </ul>
          <a class="btn btn-teal" href="{base}kontakty.html#zayavka">Оценить стоимость партии</a>
        </div>
        <div class="buy-card">
          <span class="buy-badge">{icon("shield")}Лицензия · отходы I–IV класса</span>
          <h3>Утилизация с закрывающими документами</h3>
          <p>У компании есть лицензия на деятельность по обращению с отходами I–IV классов. По результатам приёмки предоставляем акты утилизации.</p>
          <div class="buy-person">
            <i>{c["buyback"]["label"]}</i>
            <b>{c["buyback"]["phone"]}</b>
            <a href="{c["buyback"]["phone_href"]}">{c["buyback"]["phone"]}</a>
            <a class="mail" href="mailto:{c["buyback"]["email"]}">{c["buyback"]["email"]}</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head">
        <div><span class="eyebrow">Услуги</span><h2>Помимо поставок — логистика и работа с тарой</h2></div>
      </div>
      <div class="cards four">{serv}</div>
    </div>
  </section>

  <section class="section bg">
    <div class="wrap">
      <div class="section-head center">
        <div><span class="eyebrow">Как мы работаем</span><h2>От заявки до отгрузки</h2></div>
      </div>
      <div class="steps">{steps}</div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head">
        <div><span class="eyebrow">Документы</span><h2>Подтверждаем качество и легитимность</h2></div>
        <a class="lnk" href="{base}licenzii.html">Все документы {icon("arrow")}</a>
      </div>
      <div class="docs">{docs}</div>
    </div>
  </section>

  <section class="section tint">
    <div class="wrap">
      <div class="section-head">
        <div><span class="eyebrow">Экспертные материалы</span><h2>Публикации и ответы на вопросы</h2></div>
        <a class="lnk" href="{base}publikacii.html">Все публикации {icon("arrow")}</a>
      </div>
      <div class="posts">{posts}</div>
    </div>
  </section>

  <section class="section bg">
    <div class="wrap">
      <div class="two-col">
        <div>
          <span class="eyebrow">Контакты</span>
          <h2>Запросить цену или консультацию</h2>
          <p class="lead" style="margin-top:14px">Для расчёта достаточно указать наименование, объём и город доставки. Менеджер свяжется с вами в ближайшее время.</p>
          <div class="cont" style="margin-top:22px">
            <div class="ccard"><i>Общий телефон</i><a class="tel" href="{c["phone_href"]}">{c["phone"]}</a></div>
            <div class="ccard"><i>Электронная почта</i><a class="ml" href="mailto:{c["email"]}">{c["email"]}</a></div>
            <div class="ccard"><i>Адрес</i><p>{c["city"]}</p></div>
          </div>
        </div>
        {form_capture(depth)}
      </div>
    </div>
  </section>
</main>'''
    html += footer(depth)
    html += "</body></html>"
    write("index.html", html)


def render_produkciya():
    depth = 0
    base = R(depth)
    blocks = []
    for d in DIRECTIONS:
        slugs = PRODUCT_ORDER[d["slug"]]
        cards = "".join(prod_card(depth, s) for s in slugs)
        blocks.append(f'''
<section class="section{" bg" if DIRECTIONS.index(d) % 2 else ""}">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">{d["formula"]}</span><h2>{d["name"]}</h2>
      <p class="lead">{d["short"]}</p></div>
      <a class="lnk" href="{base}produkciya/{d["slug"]}.html">О направлении {icon("arrow")}</a>
    </div>
    <div class="prods c4">{cards}</div>
  </div>
</section>''')
    html = head("Продукция — каталог химической продукции и тары | Стерильный мир",
                "Каталог продукции: перекись водорода, надуксусная кислота, уксусная кислота, промышленная тара. Отгрузка от канистры до автоцистерны.",
                depth, [breadcrumb_jsonld([("Главная", COMPANY["site"]), ("Продукция", COMPANY["site"] + "produkciya.html")])])
    html += header(depth, "produkciya")
    html += page_hero(depth, "Продукция",
                      "Химическое сырьё, дезинфицирующие и моющие средства, промышленная тара. Отгружаем от канистры до автоцистерны, цены — по запросу.",
                      [("Главная", "index.html"), ("Продукция", None)])
    html += "<main>" + "".join(blocks)
    html += f'''
<section class="section tint">
  <div class="wrap">
    <div class="two-col">
      <div>
        <span class="eyebrow">Не нашли позицию</span>
        <h2>Пришлите спецификацию</h2>
        <p class="lead" style="margin-top:14px">Найдём аналог, подберём поставщика и посчитаем логистику до вашего склада. Работаем с более чем 1000 позиций в наличии и под заказ.</p>
      </div>
      {form_capture(depth, "Отправить запрос", "Пришлите спецификацию или ТУ — подберём аналог и посчитаем поставку.")}
    </div>
  </div>
</section>
</main>'''
    html += footer(depth) + "</body></html>"
    write("produkciya.html", html)


def render_direction(slug):
    depth = 1
    base = R(depth)
    d = DIR_BY_SLUG[slug]
    slugs = PRODUCT_ORDER[slug]
    prods = "".join(prod_card(depth, s) for s in slugs)
    spec_rows = "".join(
        f'<tr><td>{a}</td><td>{b}<span class="sub">{c}</span></td></tr>'
        for a, b, c in d["specs"])
    app_cards = "".join(
        f'<div class="card"><span class="ic teal">{icon(k)}</span><h3>{t}</h3><p>{x}</p></div>'
        for (t, x), k in zip(d["applications"], ["factory", "flask", "truck", "drop", "shield", "box"]))
    benefits = "".join(f'<li>{icon("check")}{b}</li>' for b in d["benefits"])
    faq_idx = FAQ_RELEVANT[slug]
    faq_items = "".join(
        f'<div class="acc-item"><button class="acc-q" type="button"><span class="qic">Q</span>{FAQ[i][0]}<span class="plus"></span></button>'
        f'<div class="acc-a"><div class="acc-a-in"><p>{FAQ[i][1]}</p></div></div></div>'
        for i in faq_idx)
    ld = [breadcrumb_jsonld([
        ("Главная", COMPANY["site"]),
        ("Продукция", COMPANY["site"] + "produkciya.html"),
        (d["name"], COMPANY["site"] + "produkciya/" + slug + ".html")])]
    html = head(f'{d["name"]} ({d["formula"]}) — купить оптом | Стерильный мир',
                d["short"], depth, ld)
    html += header(depth, "produkciya")
    html += page_hero(depth, d["name"], d["tagline"],
                      [("Главная", "index.html"), ("Продукция", "produkciya.html"), (d["name"], None)],
                      eyebrow=d["formula"] or "Направление")
    html += f'''
<main>
  <section class="section">
    <div class="wrap">
      <div class="two-col">
        <div>
          <h2>О направлении</h2>
          {''.join(f'<p class="lead" style="margin-top:14px">{p}</p>' for p in d["intro"])}
        </div>
        <div class="vis"><img src="{base}assets/img/{d["img"]}" alt="{d["name"]}"></div>
      </div>
    </div>
  </section>

  <section class="section bg">
    <div class="wrap">
      <div class="section-head"><div><span class="eyebrow">Товарные позиции</span><h2>Марки и концентрации</h2></div></div>
      <div class="prods c4">{prods}</div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head"><div><span class="eyebrow">Характеристики</span><h2>Ключевые марки направления</h2></div></div>
      <div class="table-wrap"><table><thead><tr><th>Марка</th><th>Описание и применение</th></tr></thead><tbody>{spec_rows}</tbody></table></div>
    </div>
  </section>

  <section class="section bg">
    <div class="wrap">
      <div class="section-head"><div><span class="eyebrow">Применение</span><h2>Где используется {d["name"].lower()}</h2></div></div>
      <div class="cards">{app_cards}</div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="two-col">
        <div>
          <span class="eyebrow">Преимущества</span>
          <h2>Почему работают с нами</h2>
          <ul class="checklist" style="margin-top:20px">{benefits}</ul>
        </div>
        <div>
          <span class="eyebrow">Ответы на вопросы</span>
          <h2>Коротко о главном</h2>
          <div class="acc" style="margin-top:20px">{faq_items}</div>
          <a class="lnk" style="margin-top:16px" href="{base}voprosy-otvety.html">Все вопросы и ответы {icon("arrow")}</a>
        </div>
      </div>
    </div>
  </section>

  {publications_block(depth, slug)}
  {documents_block(depth, slug)}
  <section class="section tint">
    <div class="wrap">
      <div class="two-col">
        <div>
          <span class="eyebrow">Заявка</span>
          <h2>Получить предложение по направлению</h2>
          <p class="lead" style="margin-top:14px">Укажите наименование, объём и город доставки — рассчитаем цену и сроки.</p>
        </div>
        {form_capture(depth)}
      </div>
    </div>
  </section>
</main>'''
    html += footer(depth) + "</body></html>"
    write(f"produkciya/{slug}.html", html)


def render_product(slug):
    depth = 2
    base = R(depth)
    p = PRODUCTS[slug]
    d = DIR_BY_SLUG[p["dir"]]
    spec_rows = "".join(
        (f'<tr><td>{s[0]}</td><td>{s[1]}<span class="sub">{s[2]}</span></td></tr>' if len(s) == 3
         else f'<tr><td>{s[0]}</td><td>{s[1]}</td></tr>')
        for s in p["specs"])
    app_list = "".join(f'<li>{icon("check")}{x}</li>' for x in p["applications"])
    docs = "".join(f'<li>{icon("doc")}{x}</li>' for x in p["docs"])
    related = "".join(prod_card(depth, s) for s in p["related"])
    faq_idx = FAQ_RELEVANT[p["dir"]]
    faq_items = "".join(
        f'<div class="acc-item"><button class="acc-q" type="button"><span class="qic">Q</span>{FAQ[i][0]}<span class="plus"></span></button>'
        f'<div class="acc-a"><div class="acc-a-in"><p>{FAQ[i][1]}</p></div></div></div>'
        for i in faq_idx)
    ld = product_jsonld(p, slug, depth)
    html = head(f'{p["name"]} — купить оптом | Стерильный мир', p["short"], depth, ld)
    html += header(depth, "produkciya")
    html += page_hero(depth, p["name"], p["short"],
                      [("Главная", "index.html"), ("Продукция", "produkciya.html"),
                       (d["name"], f'produkciya/{d["slug"]}.html'), (p["name"], None)],
                      eyebrow=p["mark"])
    html += f'''
<main>
  <section class="section">
    <div class="wrap">
      <div class="two-col">
        <div class="vis"><img src="{base}assets/img/{p["img"]}" alt="{p["name"]}"></div>
        <div>
          <div class="chips"><span class="chip blue">{d["name"]}</span><span class="chip teal">{p["mark"]}</span><span class="chip green">Цена по запросу</span></div>
          {''.join(f'<p class="lead" style="margin-top:16px">{x}</p>' for x in p["description"])}
          <div class="hero-btns" style="margin-top:24px">
            <a class="btn btn-pri btn-lg" href="#zayavka">Запросить цену</a>
            <a class="btn btn-out btn-lg" href="{base}kontakty.html">Консультация</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section bg">
    <div class="wrap">
      <div class="section-head"><div><span class="eyebrow">Характеристики</span><h2>Технические параметры</h2></div></div>
      <div class="table-wrap"><table><thead><tr><th>Параметр</th><th>Значение</th></tr></thead><tbody>{spec_rows}</tbody></table></div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="two-col">
        <div>
          <span class="eyebrow">Применение</span>
          <h2>Области применения</h2>
          <ul class="checklist blue" style="margin-top:20px">{app_list}</ul>
        </div>
        <div>
          <span class="eyebrow">Фасовка и документы</span>
          <h2>Упаковка и сопровождение</h2>
          <p class="lead" style="margin-top:14px"><b>Фасовка:</b> {p["packing"]}</p>
          <ul class="checklist" style="margin-top:16px">{docs}</ul>
        </div>
      </div>
    </div>
  </section>

  <section class="section bg">
    <div class="wrap">
      <div class="two-col">
        <div>
          <span class="eyebrow">Ответы на вопросы</span>
          <h2>Коротко о направлении</h2>
          <div class="acc" style="margin-top:20px">{faq_items}</div>
          <a class="lnk" style="margin-top:16px" href="{base}voprosy-otvety.html">Все вопросы и ответы {icon("arrow")}</a>
        </div>
        {form_capture(depth)}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head"><div><span class="eyebrow">Связанные позиции</span><h2>Похожие товары</h2></div></div>
      <div class="prods">{related}</div>
    </div>
  </section>

  {publications_block(depth, p["dir"])}
</main>'''
    html += footer(depth) + "</body></html>"
    write(f"produkciya/{p['dir']}/{slug}.html", html)


def render_proizvodstvo():
    depth = 0
    base = R(depth)
    facts = "".join(
        f'<div class="card"><span class="num">{i+1:02d}</span><h3>{t}</h3><p>{x}</p></div>'
        for i, (t, x) in enumerate(COMPANY_FACTS))
    faq_items = "".join(
        f'<div class="acc-item"><button class="acc-q" type="button"><span class="qic">Q</span>{FAQ[i][0]}<span class="plus"></span></button>'
        f'<div class="acc-a"><div class="acc-a-in"><p>{FAQ[i][1]}</p></div></div></div>'
        for i in [2, 3, 7])
    html = head("Производство дезинфицирующих средств | Стерильный мир",
                "Собственное производство дезинфицирующих и моющих средств в Дзержинске. Паспорт качества на каждую партию, свидетельство о государственной регистрации.",
                depth, [breadcrumb_jsonld([("Главная", COMPANY["site"]), ("Производство", COMPANY["site"] + "proizvodstvo.html")])])
    html += header(depth, "proizvodstvo")
    html += page_hero(depth, "Производство",
                      "Собственное производство дезинфицирующих и моющих средств для пищевой и перерабатывающей промышленности.",
                      [("Главная", "index.html"), ("Производство", None)],
                      eyebrow="Сделано в Дзержинске")
    html += f'''
<main>
  <section class="section">
    <div class="wrap">
      <div class="about">
        <div>
          <h2>Производство полного цикла</h2>
          <p class="lead" style="margin-top:14px">Компания «Стерильный мир» ведёт собственное производство дезинфицирующих и моющих средств на площадке в Дзержинске — историческом центре химической отрасли России. Мы контролируем качество на каждом этапе: от входного сырья до готовой продукции.</p>
          <p class="lead">Основной продукт собственного производства — дезинфицирующие средства на основе надуксусной кислоты марок НУК 5, НУК 10, НУК 15 и НУК 15 электропроводный, а также щелочные и кислотные составы для CIP-мойки оборудования.</p>
          <a class="btn btn-pri" href="{base}produkciya/naduksusnaya-kislota.html">Продукция собственного производства {icon("arrow")}</a>
        </div>
        <div class="about-vis"><img src="{base}assets/img/about.jpg" alt="Производство"></div>
      </div>
    </div>
  </section>

  <section class="section bg">
    <div class="wrap">
      <div class="section-head"><div><span class="eyebrow">Компетенции</span><h2>Что мы делаем</h2></div></div>
      <div class="cards two">{facts}</div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head"><div><span class="eyebrow">Контроль качества</span><h2>Каждая партия — с документами</h2></div></div>
      <div class="docs">
        <div class="doc"><span class="doc-ic">{icon("doc")}</span><h3>Паспорт качества</h3><p>На каждую партию с показателями и датой изготовления.</p></div>
        <div class="doc"><span class="doc-ic">{icon("award")}</span><h3>Свидетельство о госрегистрации</h3><p>На дезинфицирующие средства на основе НУК.</p></div>
        <div class="doc"><span class="doc-ic">{icon("shield")}</span><h3>Декларации ТР ТС</h3><p>По применимым позициям продукции.</p></div>
        <div class="doc"><span class="doc-ic">{icon("truck")}</span><h3>Документы на перевозку</h3><p>Аварийная карточка для опасных грузов.</p></div>
      </div>
    </div>
  </section>

  <section class="section tint">
    <div class="wrap">
      <div class="two-col">
        <div>
          <span class="eyebrow">Ответы на вопросы</span>
          <h2>О производстве и качестве</h2>
          <div class="acc" style="margin-top:20px">{faq_items}</div>
          <a class="lnk" style="margin-top:16px" href="{base}voprosy-otvety.html">Все вопросы и ответы {icon("arrow")}</a>
        </div>
        {form_capture(depth, "Запросить информацию о производстве")}
      </div>
    </div>
  </section>

  {directions_block(depth)}
</main>'''
    html += footer(depth) + "</body></html>"
    write("proizvodstvo.html", html)


def render_publikacii():
    depth = 0
    base = R(depth)
    posts = "".join(
        f'<article class="post"><div class="post-img"><img src="{base}assets/img/{p["img"]}" alt=""></div>'
        f'<div class="post-b"><div class="post-meta"><span class="tag">{p["tag"]}</span><span>{p["date"]}</span></div>'
        f'<h3><a href="{base}publikacii/{p["slug"]}.html">{p["title"]}</a></h3><p>{p["excerpt"]}</p>'
        f'<a class="lnk" href="{base}publikacii/{p["slug"]}.html">Читать {icon("arrow")}</a></div></article>'
        for p in PUBLICATIONS)
    html = head("Публикации — экспертные материалы | Стерильный мир",
                "Экспертные материалы о перекиси водорода, надуксусной и уксусной кислоте, промышленной таре. Статьи для технологов и закупщиков.",
                depth, [breadcrumb_jsonld([("Главная", COMPANY["site"]), ("Публикации", COMPANY["site"] + "publikacii.html")])])
    html += header(depth, "publikacii")
    html += page_hero(depth, "Публикации",
                      "Экспертные материалы о продукции, технологиях и выборе сырья. Помогаем технологам и закупщикам принимать решения.",
                      [("Главная", "index.html"), ("Публикации", None)],
                      eyebrow="База знаний")
    html += f'''
<main>
  <section class="section">
    <div class="wrap"><div class="posts">{posts}</div></div>
  </section>
  <section class="section tint">
    <div class="wrap">{cta_band(depth, "Нужна консультация технолога?", "Подберём марку и концентрацию под ваш технологический процесс.", "kontakty.html#zayavka")}</div>
  </section>

  {directions_block(depth)}
</main>'''
    html += footer(depth) + "</body></html>"
    write("publikacii.html", html)


def render_article(slug):
    depth = 1
    base = R(depth)
    pub = next(p for p in PUBLICATIONS if p["slug"] == slug)
    body = []
    for block in pub["body"]:
        kind = block[0]
        txt = block[1]
        if kind == "p":
            body.append(f"<p>{txt}</p>")
        elif kind == "h2":
            body.append(f"<h2>{txt}</h2>")
        elif kind == "callout":
            body.append(f'<div class="callout">{txt}</div>')
    others = "".join(
        f'<article class="post"><div class="post-img"><img src="{base}assets/img/{p["img"]}" alt=""></div>'
        f'<div class="post-b"><div class="post-meta"><span class="tag">{p["tag"]}</span><span>{p["date"]}</span></div>'
        f'<h3><a href="{base}publikacii/{p["slug"]}.html">{p["title"]}</a></h3><p>{p["excerpt"]}</p></div></article>'
        for p in PUBLICATIONS if p["slug"] != slug)
    ld = [article_jsonld(pub)]
    html = head(pub["title"] + " | Стерильный мир", pub["excerpt"], depth, ld)
    html += header(depth, "publikacii")
    html += page_hero(depth, pub["title"], pub["excerpt"],
                      [("Главная", "index.html"), ("Публикации", "publikacii.html"), (pub["title"], None)],
                      eyebrow=pub["tag"])
    html += f'''
<main>
  <section class="section">
    <div class="wrap">
      <article class="article">
        <div class="post-meta"><span class="tag">{pub["tag"]}</span><span>{pub["date"]}</span></div>
        {''.join(body)}
      </article>
    </div>
  </section>
  <section class="section bg">
    <div class="wrap">
      <div class="section-head"><div><span class="eyebrow">Ещё по теме</span><h2>Другие публикации</h2></div></div>
      <div class="posts">{others}</div>
    </div>
  </section>
  {publication_related_block(depth, pub)}
  <section class="section tint">
    <div class="wrap">{cta_band(depth, "Остались вопросы по теме?", "Проконсультируем по продукции и подберём оптимальное решение.", "kontakty.html#zayavka")}</div>
  </section>
</main>'''
    html += footer(depth) + "</body></html>"
    write(f"publikacii/{slug}.html", html)


def render_faq():
    depth = 0
    base = R(depth)
    items = "".join(
        f'<div class="acc-item"><button class="acc-q" type="button"><span class="qic">{i+1:02d}</span>{q}<span class="plus"></span></button>'
        f'<div class="acc-a"><div class="acc-a-in"><p>{a}</p></div></div></div>'
        for i, (q, a) in enumerate(FAQ))
    html = head("Ответы на вопросы | Стерильный мир",
                "Ответы на частые вопросы о перекиси водорода, надуксусной и уксусной кислоте, промышленной таре, доставке и документах.",
                depth, [faq_jsonld()])
    html += header(depth, "faq")
    html += page_hero(depth, "Ответы на вопросы",
                      "База ответов на частые вопросы закупщиков и технологов. Удобно для быстрого поиска нужной информации.",
                      [("Главная", "index.html"), ("Ответы на вопросы", None)],
                      eyebrow="Вопрос — ответ")
    html += f'''
<main>
  <section class="section">
    <div class="wrap">
      <div class="acc">{items}</div>
    </div>
  </section>
  <section class="section tint">
    <div class="wrap">
      <div class="two-col">
        <div><span class="eyebrow">Не нашли ответ</span><h2>Задайте вопрос</h2>
        <p class="lead" style="margin-top:14px">Напишите нам — менеджер ответит и, при необходимости, подключит технолога.</p></div>
        {form_capture(depth, "Задать вопрос")}
      </div>
    </div>
  </section>

  {directions_block(depth)}
</main>'''
    html += footer(depth) + "</body></html>"
    write("voprosy-otvety.html", html)


def render_licenzii():
    depth = 0
    base = R(depth)
    cards = "".join(
        f'<div class="doc"><span class="doc-ic">{icon(k)}</span><h3>{t}</h3><p>{x}</p></div>'
        for t, x, k in LICENSES)
    html = head("Лицензии и сертификаты | Стерильный мир",
                "Лицензия на обращение с отходами I–IV классов, свидетельства о государственной регистрации, декларации ТР ТС и паспорта качества.",
                depth, [breadcrumb_jsonld([("Главная", COMPANY["site"]), ("Лицензии и сертификаты", COMPANY["site"] + "licenzii.html")])])
    html += header(depth, "licenzii")
    html += page_hero(depth, "Лицензии и сертификаты",
                      "Прямые сигналы доверия для закупщика. Копии документов предоставляем по запросу до заключения договора.",
                      [("Главная", "index.html"), ("Лицензии и сертификаты", None)],
                      eyebrow="Документы")
    html += f'''
<main>
  <section class="section">
    <div class="wrap"><div class="docs">{cards}</div></div>
  </section>
  <section class="section tint">
    <div class="wrap">{cta_band(depth, "Нужны копии документов?", "Предоставим пакет документов под конкретную поставку до заключения договора.", "kontakty.html#zayavka", "Запросить документы")}</div>
  </section>

  {directions_block(depth)}
</main>'''
    html += footer(depth) + "</body></html>"
    write("licenzii.html", html)


def render_about():
    depth = 0
    base = R(depth)
    c = COMPANY
    stats = "".join(
        f'<div class="stat"><b>{v}<span>{u}</span></b><i>{t}</i></div>'
        for v, u, t in c["stats"])
    serv = "".join(
        f'<div class="card"><span class="ic teal">{icon(k)}</span><h3>{t}</h3><p>{x}</p></div>'
        for (t, x), k in zip(SERVICES, ["truck", "drop", "box", "shield"]))
    html = head("О компании «Стерильный мир» | Стерильный мир",
                "ООО «Стерильный мир» — производитель и поставщик химической продукции и промышленной тары. Собственное производство в Дзержинске.",
                depth, [org_jsonld()])
    html += header(depth, "about")
    html += page_hero(depth, "О компании",
                      "История, команда, компетенции и контакты компании «Стерильный мир».",
                      [("Главная", "index.html"), ("О компании", None)],
                      eyebrow="Кто мы")
    html += f'''
<main>
  <section class="section">
    <div class="wrap">
      <div class="about">
        <div>
          <h2>{c["name"]}</h2>
          <p class="lead" style="margin-top:14px">Производитель и поставщик химической продукции и промышленной тары. Компания работает в Дзержинске Нижегородской области — историческом центре химической отрасли России. У нас собственное производство дезинфицирующих и моющих средств, а также прямые договоры с заводами-изготовителями по остальным позициям.</p>
          <p class="lead">Поставляем химическое сырьё для любой сферы деятельности: перекись водорода всех концентраций, надуксусную и уксусную кислоту, растворители, спирты, гликоли и теплоносители, кислоты и щёлочи. Отдельное направление — промышленная тара.</p>
          <p class="lead">Среди клиентов — пищевые, молочные, пивоваренные и мясоперерабатывающие производства, промышленные предприятия и дистрибьюторы России и СНГ.</p>
        </div>
        <div class="about-vis"><img src="{base}assets/img/about.jpg" alt="О компании"></div>
      </div>
      <div class="stats" style="margin-top:36px">{stats}</div>
    </div>
  </section>

  <section class="section bg">
    <div class="wrap">
      <div class="section-head"><div><span class="eyebrow">Услуги</span><h2>Что мы делаем помимо поставок</h2></div></div>
      <div class="cards four">{serv}</div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head"><div><span class="eyebrow">Команда</span><h2>Контакты отдела продаж</h2></div></div>
      <div class="cont">
        <div class="ccard"><i>{c["sales"]["role"]}</i><div class="nm">{c["sales"]["name"]}</div>
          <a class="tel" href="{c["sales"]["phone_href"]}">{c["sales"]["phone"]}</a><br>
          <a class="ml" href="mailto:{c["sales"]["email"]}">{c["sales"]["email"]}</a></div>
        <div class="ccard"><i>{c["buyback"]["label"]}</i><div class="nm">Отдел закупки тары</div>
          <a class="tel" href="{c["buyback"]["phone_href"]}">{c["buyback"]["phone"]}</a><br>
          <a class="ml" href="mailto:{c["buyback"]["email"]}">{c["buyback"]["email"]}</a></div>
        <div class="ccard"><i>Общие контакты</i><div class="nm">Офис в Дзержинске</div>
          <a class="tel" href="{c["phone_href"]}">{c["phone"]}</a><br>
          <a class="ml" href="mailto:{c["email"]}">{c["email"]}</a></div>
      </div>
    </div>
  </section>

  <section class="section tint">
    <div class="wrap">{cta_band(depth, "Хотите стать клиентом?", "Обсудим задачу, объёмы и условия поставки.", "kontakty.html#zayavka")}</div>
  </section>

  {directions_block(depth)}
</main>'''
    html += footer(depth) + "</body></html>"
    write("o-kompanii.html", html)


def render_kontakty():
    depth = 0
    base = R(depth)
    c = COMPANY
    html = head("Контакты — Стерильный мир | Стерильный мир",
                "Контакты ООО «Стерильный мир»: телефон, электронная почта, адрес в Дзержинске. Запросите цену или консультацию.",
                depth, [breadcrumb_jsonld([("Главная", COMPANY["site"]), ("Контакты", COMPANY["site"] + "kontakty.html")])])
    html += header(depth, "kontakty")
    html += page_hero(depth, "Контакты",
                      "Заявки принимаем по телефону и на электронную почту. Для расчёта достаточно указать наименование, объём и город доставки.",
                      [("Главная", "index.html"), ("Контакты", None)],
                      eyebrow="Свяжитесь с нами")
    html += f'''
<main>
  <section class="section">
    <div class="wrap">
      <div class="cont">
        <div class="ccard"><i>Общий телефон</i><a class="tel" href="{c["phone_href"]}">{c["phone"]}</a></div>
        <div class="ccard"><i>Электронная почта</i><a class="ml" href="mailto:{c["email"]}">{c["email"]}</a></div>
        <div class="ccard"><i>Адрес</i><p>{c["city"]}</p></div>
        <div class="ccard"><i>{c["sales"]["role"]}</i><div class="nm">{c["sales"]["name"]}</div>
          <a class="tel" href="{c["sales"]["phone_href"]}">{c["sales"]["phone"]}</a><br>
          <a class="ml" href="mailto:{c["sales"]["email"]}">{c["sales"]["email"]}</a></div>
        <div class="ccard"><i>{c["buyback"]["label"]}</i><div class="nm">Отдел закупки тары</div>
          <a class="tel" href="{c["buyback"]["phone_href"]}">{c["buyback"]["phone"]}</a><br>
          <a class="ml" href="mailto:{c["buyback"]["email"]}">{c["buyback"]["email"]}</a></div>
        <div class="ccard"><i>Реквизиты</i><div class="nm">{c["name"]}</div><p>ИНН {c["inn"]}</p></div>
      </div>
    </div>
  </section>
  <section class="section bg">
    <div class="wrap">
      <div class="two-col">
        <div>
          <span class="eyebrow">Форма обратной связи</span>
          <h2>Запросить цену или консультацию</h2>
          <p class="lead" style="margin-top:14px">Опишите задачу — менеджер свяжется с вами в рабочее время и подготовит предложение.</p>
        </div>
        {form_capture(depth)}
      </div>
    </div>
  </section>

  {directions_block(depth)}
</main>'''
    html += footer(depth) + "</body></html>"
    write("kontakty.html", html)


def main():
    render_index()
    render_produkciya()
    for d in DIRECTIONS:
        render_direction(d["slug"])
    for slug in PRODUCTS:
        render_product(slug)
    render_proizvodstvo()
    render_publikacii()
    for p in PUBLICATIONS:
        render_article(p["slug"])
    render_faq()
    render_licenzii()
    render_about()
    render_kontakty()
    print("DONE")


if __name__ == "__main__":
    main()
