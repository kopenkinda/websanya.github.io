#!/usr/bin/env python3
"""Generate all static HTML, JSON-LD @graph, robots.txt, sitemap index, llms.txt,
Markdown mirrors, site.webmanifest, and 404.html for websanya.github.io.

Usage:
  python3 scripts/build-site.py          # write generated files into site/
  python3 scripts/build-site.py --check  # verify site/ matches generated output (for CI)
"""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = REPO_ROOT / "site"

ORIGIN = "https://websanya.github.io/"
RU_URL = "https://websanya.github.io/ru/"
LASTMOD = "2026-12-13"

PERSON_ID = "https://websanya.ru/#/schema/person/d2396e7429f1981ab0b746873ae3a117"
EXTERNAL_PROFILES = [
    "https://github.com/websanya",
    "https://t.me/websanya",
    "https://habr.com/ru/users/websanya/",
    "https://contacts.usetech.ru/websanya/",
]
REL_ME_PROFILES = ["https://websanya.ru/", *EXTERNAL_PROFILES]

CSP_POLICY = (
    "default-src 'self'; "
    "script-src 'self'; "
    "style-src 'self'; "
    "font-src 'self'; "
    "img-src 'self' data:; "
    "object-src 'none'; "
    "base-uri 'self'; "
    "form-action 'none';"
)

PROJECTS = [
    {
        "slug": "muos-neoretro",
        "name_en": "NeoRetro for muOS",
        "name_ru": "NeoRetro для muOS",
        "tags": ["muOS Andromeda", "5 resolutions", "MIT / GPL-3.0"],
        "url_en": "https://websanya.github.io/muos-neoretro/",
        "url_ru": "https://websanya.github.io/muos-neoretro/ru/",
        "repo": "https://github.com/websanya/muos-neoretro",
        "llms_txt": "https://websanya.github.io/muos-neoretro/llms.txt",
        "sitemap": "https://websanya.github.io/muos-neoretro/sitemap.xml",
        "desc_en": (
            "Dark and Light theme pair for muOS (MustardOS) 2606.0 Andromeda with separate native layouts "
            "across five handheld resolutions (640x480 to 1280x720), horizontal Explore carousel, opaque "
            "in-game HUD overlays, and an optional no-SSH Companion pack."
        ),
        "desc_ru": (
            "Темная и светлая темы для muOS (MustardOS) 2606.0 Andromeda с отдельной версткой под пять "
            "родных разрешений (от 640x480 до 1280x720), каруселью Explore, непрозрачными HUD-оверлеями "
            "и опциональным пакетом Companion без SSH."
        ),
        "llms_summary": "Dark and Light themes for muOS 2606.0 Andromeda across 5 native resolutions plus optional Companion pack",
    },
    {
        "slug": "muos-observer",
        "name_en": "muos-observer",
        "name_ru": "muos-observer",
        "tags": ["Go", "SQLite", "MIT"],
        "url_en": "https://websanya.github.io/muos-observer/",
        "url_ru": "https://websanya.github.io/muos-observer/ru/",
        "repo": "https://github.com/websanya/muos-observer",
        "llms_txt": "https://websanya.github.io/muos-observer/llms.txt",
        "sitemap": "https://websanya.github.io/muos-observer/sitemap.xml",
        "desc_en": (
            "Self-hosted Go and pure-Go SQLite playtime tracker, 1080x1350 shareable summary card generator, "
            "RetroAchievements Web API v1 sync, and overnight sleep battery drain telemetry for muOS Andromeda "
            "handhelds with zero microSD writes."
        ),
        "desc_ru": (
            "Локальный трекер игрового времени на Go и SQLite для консолей на muOS Andromeda: итоговые карточки "
            "1080x1350, синхронизация RetroAchievements, замер ночного разряда батареи во сне и экспорт в "
            "Prometheus, Grafana, Zabbix и Loki без записи на microSD."
        ),
        "llms_summary": "Self-hosted Go playtime tracker, 1080x1350 summary cards, RetroAchievements sync, and sleep battery telemetry for muOS Andromeda",
    },
    {
        "slug": "throne-sentinel",
        "name_en": "throne-sentinel",
        "name_ru": "throne-sentinel",
        "tags": ["Rust", "macOS PF", "MIT"],
        "url_en": "https://websanya.github.io/throne-sentinel/",
        "url_ru": "https://websanya.github.io/throne-sentinel/ru/",
        "repo": "https://github.com/websanya/throne-sentinel",
        "llms_txt": "https://websanya.github.io/throne-sentinel/llms.txt",
        "sitemap": "https://websanya.github.io/throne-sentinel/sitemap.xml",
        "desc_en": (
            "Fail-closed macOS PF firewall guard, menu-bar controller, localhost Battle-Card UI, CLI, "
            "and SHA-256 verified release updater for Throne headless, built in Rust with zero Electron."
        ),
        "desc_ru": (
            "Fail-closed PF-страж для macOS, контроллер в меню-баре, локальный Battle-Card интерфейс, CLI "
            "и апдейтер с проверкой SHA-256 для Throne headless. Написан на Rust без Electron."
        ),
        "llms_summary": "Rust fail-closed macOS PF guard, menu-bar controller, Battle-Card UI, CLI, and verified updater for Throne headless",
    },
    {
        "slug": "drawio-diagrams",
        "name_en": "drawio-diagrams",
        "name_ru": "drawio-diagrams",
        "tags": ["Agent Skill", "draw.io", "Python", "MIT"],
        "url_en": "https://websanya.github.io/drawio-diagrams/",
        "url_ru": "https://websanya.github.io/drawio-diagrams/ru/",
        "repo": "https://github.com/websanya/drawio-diagrams",
        "llms_txt": "https://websanya.github.io/drawio-diagrams/llms.txt",
        "sitemap": "https://websanya.github.io/drawio-diagrams/sitemap.xml",
        "desc_en": (
            "Agent skill for building editable .drawio architecture, DFD, UML sequence, workflow, and slide "
            "diagrams with non-crossing orthogonal routing, native Electron XML, --export-only edit preservation, "
            "and macOS Launch Services crash fix. Included in Agentic Awesome Skills."
        ),
        "desc_ru": (
            "Навык для ИИ-агентов по сборке редактируемых схем архитектуры, DFD, UML sequence и слайдов в формате "
            ".drawio с непересекающейся трассировкой, нативным Electron XML, режимом --export-only и обходом краша "
            "macOS. Включен в каталог Agentic Awesome Skills."
        ),
        "llms_summary": "Agent skill for editable .drawio diagrams with non-crossing routing, native Electron XML, --export-only, and macOS crash fix (included in Agentic Awesome Skills)",
    },
]

COPY = {
    "en": {
        "title": "websanya Open Source | Projects on GitHub Pages",
        "description": (
            "Open-source projects by Alexander Goncharov (websanya): NeoRetro themes and muos-observer "
            "telemetry for muOS Andromeda handhelds, plus developer tools."
        ),
        "og_alt": "websanya Open Source hub listing NeoRetro for muOS, muos-observer, and developer tools",
        "skip": "Skip to main content",
        "eyebrow": "Alexander Goncharov / websanya",
        "h1": "Open-source projects by websanya",
        "lead": (
            "Small self-contained tools built for my own handhelds, homelab, and engineering workflows. "
            "Everything below is source-available on GitHub with no cloud accounts or tracking."
        ),
        "cta_site": "websanya.ru",
        "cta_github": "GitHub profile",
        "section_projects": "Active projects",
        "link_landing": "Landing & docs",
        "link_repo": "GitHub repo",
        "link_llms": "llms.txt",
        "section_index": "Machine-readable endpoints",
        "index_items": [
            ("Root llms.txt", "llms.txt", "Structured directory of projects and canonical links for AI tools."),
            ("Sitemap index", "sitemap.xml", "Aggregated XML sitemap covering this hub and project sites."),
            ("Markdown mirror (EN)", "index.md", "Plain Markdown copy of this page."),
            ("Author llms.txt", "https://websanya.ru/llms.txt", "Primary identity, consulting, and writing index on websanya.ru."),
        ],
        "theme_system": "Auto",
        "theme_light": "Light",
        "theme_dark": "Dark",
        "footer_copy": "Alexander Goncharov (websanya). Static HTML, self-hosted fonts, zero trackers.",
    },
    "ru": {
        "title": "Открытые проекты websanya на GitHub Pages",
        "description": (
            "Открытые проекты Александра Гончарова (websanya): темы NeoRetro и телеметрия muos-observer "
            "для консолей на muOS Andromeda, а также инструменты разработки."
        ),
        "og_alt": "Каталог открытых проектов websanya: NeoRetro для muOS, muos-observer и инструменты разработки",
        "skip": "Перейти к основному содержимому",
        "eyebrow": "Александр Гончаров / websanya",
        "h1": "Открытые проекты websanya",
        "lead": (
            "Небольшие автономные инструменты, которые я делаю для своих портативных консолей, домашнего сервера "
            "и рабочих инженерных задач. Все исходники открыты на GitHub, без облачных аккаунтов и трекеров."
        ),
        "cta_site": "websanya.ru",
        "cta_github": "Профиль GitHub",
        "section_projects": "Активные проекты",
        "link_landing": "Сайт и описание",
        "link_repo": "Репозиторий GitHub",
        "link_llms": "llms.txt",
        "section_index": "Машиночитаемые индексы",
        "index_items": [
            ("Корневой llms.txt", "../llms.txt", "Структурированный каталог проектов и канонических ссылок для ИИ."),
            ("Индекс карт сайта", "../sitemap.xml", "Общий XML sitemapindex для хаба и лендингов проектов."),
            ("Markdown-зеркало (RU)", "index.md", "Чистая текстовая версия этой страницы."),
            ("llms.txt автора", "https://websanya.ru/llms.txt", "Основной профиль, статьи и консультации на websanya.ru."),
        ],
        "theme_system": "Авто",
        "theme_light": "Светлая",
        "theme_dark": "Темная",
        "footer_copy": "Александр Гончаров (websanya). Статический HTML, локальные шрифты, без трекеров.",
    },
}


def e(val: str) -> str:
    return html.escape(str(val), quote=True)


def plain_ascii_spaces(val: str) -> str:
    return str(val).replace("\u00a0", " ").replace("\u202f", " ")


def build_json_ld(lang: str) -> str:
    is_ru = lang == "ru"
    c = COPY[lang]
    page_url = RU_URL if is_ru else ORIGIN
    og_img = f"{ORIGIN}og-image-ru.png" if is_ru else f"{ORIGIN}og-image.png"
    person_name = "Александр Гончаров" if is_ru else "Alexander Goncharov"
    all_names = ["websanya", "Александр Гончаров", "Alexander Goncharov", "Вебсаня"]
    alt_names = [n for n in all_names if n != person_name]

    item_list = []
    for idx, proj in enumerate(PROJECTS, start=1):
        item_list.append(
            {
                "@type": "ListItem",
                "position": idx,
                "name": proj["name_ru"] if is_ru else proj["name_en"],
                "url": proj["url_ru"] if is_ru else proj["url_en"],
            }
        )

    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Person",
                "@id": PERSON_ID,
                "name": person_name,
                "alternateName": alt_names,
                "url": "https://websanya.ru/",
                "sameAs": EXTERNAL_PROFILES,
            },
            {
                "@type": "WebSite",
                "@id": f"{ORIGIN}#website",
                "url": ORIGIN,
                "name": "Открытые проекты websanya" if is_ru else "websanya Open Source",
                "alternateName": "websanya.github.io",
                "inLanguage": ["en", "ru"],
                "author": {"@id": PERSON_ID},
            },
            {
                "@type": "CollectionPage",
                "@id": f"{page_url}#webpage",
                "url": page_url,
                "name": plain_ascii_spaces(c["title"]),
                "description": plain_ascii_spaces(c["description"]),
                "inLanguage": "ru" if is_ru else "en",
                "isPartOf": {"@id": f"{ORIGIN}#website"},
                "author": {"@id": PERSON_ID},
                "relatedLink": ["https://websanya.ru/", "https://github.com/websanya"],
                "primaryImageOfPage": {
                    "@type": "ImageObject",
                    "url": og_img,
                    "width": 1200,
                    "height": 630,
                },
                "mainEntity": {
                    "@type": "ItemList",
                    "itemListElement": item_list,
                },
            },
        ],
    }
    return json.dumps(graph, ensure_ascii=False, indent=2).replace("</", "<\\/")


def build_html(lang: str) -> str:
    is_ru = lang == "ru"
    c = COPY[lang]
    prefix = "../" if is_ru else ""
    page_url = RU_URL if is_ru else ORIGIN
    md_url = f"{RU_URL}index.md" if is_ru else f"{ORIGIN}index.md"
    og_img = f"{ORIGIN}og-image-ru.png" if is_ru else f"{ORIGIN}og-image.png"
    og_locale = "ru_RU" if is_ru else "en_US"
    og_locale_alt = "en_US" if is_ru else "ru_RU"

    title_clean = plain_ascii_spaces(c["title"])
    desc_clean = plain_ascii_spaces(c["description"])
    og_alt_clean = plain_ascii_spaces(c["og_alt"])

    rel_me_tags = "\n".join(f'  <link rel="me" href="{u}">' for u in REL_ME_PROFILES)
    lang_nav = (
        '<a class="seg-btn" href="../" hreflang="en" lang="en">EN</a>\n'
        '          <a class="seg-btn" href="./" aria-current="page">RU</a>'
        if is_ru
        else '<a class="seg-btn" href="./" aria-current="page">EN</a>\n'
        '          <a class="seg-btn" href="ru/" hreflang="ru" lang="ru">RU</a>'
    )

    cards_html = []
    for proj in PROJECTS:
        p_name = proj["name_ru"] if is_ru else proj["name_en"]
        p_desc = proj["desc_ru"] if is_ru else proj["desc_en"]
        p_url = proj["url_ru"] if is_ru else proj["url_en"]
        pills = "".join(
            f'<span class="pill{" pill-jade" if i == 0 else ""}">{e(tag)}</span>'
            for i, tag in enumerate(proj["tags"])
        )
        links = []
        if p_url != proj["repo"]:
            links.append(f'<a href="{e(p_url)}">{e(c["link_landing"])}</a>')
        links.append(f'<a href="{e(proj["repo"])}">{e(c["link_repo"])}</a>')
        if proj["llms_txt"]:
            links.append(f'<a href="{e(proj["llms_txt"])}">{e(c["link_llms"])}</a>')

        cards_html.append(
            f"""        <article class="card">
          <div class="card-meta">{pills}</div>
          <h2>{e(p_name)}</h2>
          <p>{e(p_desc)}</p>
          <div class="card-links">
            {" ".join(links)}
          </div>
        </article>"""
        )

    index_items_html = "\n".join(
        f'          <li><a href="{e(href)}">{e(label)}</a>: {e(note)}</li>'
        for label, href, note in c["index_items"]
    )
    json_ld = build_json_ld(lang)

    return f"""<!DOCTYPE html>
<html lang="{lang}" data-theme="light" data-asset-base="{prefix}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy" content="{CSP_POLICY}">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="google-site-verification" content="3adb2zyZYNtIUCqPmPe_yVdtgQ4dGTIL8eCQJGRgu1c">
  <meta name="msvalidate.01" content="7539AB6FBFF2CF8A264C9520A8C27C46">
  <meta name="yandex-verification" content="02b0524043097f63">
  <title>{e(title_clean)}</title>
  <meta name="description" content="{e(desc_clean)}">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#f4ede0" id="meta-theme-color">

  <link rel="canonical" href="{page_url}">
  <link rel="alternate" hreflang="en" href="{ORIGIN}">
  <link rel="alternate" hreflang="ru" href="{RU_URL}">
  <link rel="alternate" hreflang="x-default" href="{ORIGIN}">
  <link rel="alternate" type="text/markdown" href="{md_url}">
{rel_me_tags}

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="websanya Open Source">
  <meta property="og:locale" content="{og_locale}">
  <meta property="og:locale:alternate" content="{og_locale_alt}">
  <meta property="og:url" content="{page_url}">
  <meta property="og:title" content="{e(title_clean)}">
  <meta property="og:description" content="{e(desc_clean)}">
  <meta property="og:image" content="{og_img}">
  <meta property="og:image:type" content="image/png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(og_alt_clean)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title_clean)}">
  <meta name="twitter:description" content="{e(desc_clean)}">
  <meta name="twitter:image" content="{og_img}">
  <meta name="twitter:image:alt" content="{e(og_alt_clean)}">

  <link rel="icon" href="{prefix}favicon.ico" sizes="32x32">
  <link rel="icon" type="image/png" sizes="48x48" href="{prefix}favicon-48x48.png">
  <link rel="icon" type="image/svg+xml" href="{prefix}favicon.svg" sizes="any">
  <link rel="apple-touch-icon" sizes="180x180" href="{prefix}apple-touch-icon.png">
  <link rel="manifest" href="{prefix}site.webmanifest">

  <script type="application/ld+json">
{json_ld}
  </script>

  <script src="{prefix}theme-init.js"></script>
  <link rel="stylesheet" href="{prefix}styles.css">
</head>
<body>
  <a class="skip-link" href="#main-content">{e(c["skip"])}</a>

  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="./">
        <img src="{prefix}favicon.svg" alt="" width="24" height="24">
        <span>websanya.github.io</span>
      </a>
      <div class="controls">
        <nav class="segmented" aria-label="Language">
          {lang_nav}
        </nav>
        <div class="segmented" role="group" aria-label="Theme">
          <button type="button" class="seg-btn" data-theme-btn="system" aria-pressed="true">{e(c["theme_system"])}</button>
          <button type="button" class="seg-btn" data-theme-btn="light" aria-pressed="false">{e(c["theme_light"])}</button>
          <button type="button" class="seg-btn" data-theme-btn="dark" aria-pressed="false">{e(c["theme_dark"])}</button>
        </div>
      </div>
    </div>
  </header>

  <main id="main-content">
    <div class="container">
      <section class="hero">
        <span class="eyebrow">{e(c["eyebrow"])}</span>
        <h1>{e(c["h1"])}</h1>
        <p class="lead">{e(c["lead"])}</p>
        <div class="hero-links">
          <a class="btn btn-primary" href="https://websanya.ru/">{e(c["cta_site"])}</a>
          <a class="btn" href="https://github.com/websanya">{e(c["cta_github"])}</a>
        </div>
      </section>

      <section aria-labelledby="projects-heading">
        <h2 id="projects-heading" class="section-title">{e(c["section_projects"])}</h2>
        <div class="project-grid">
{chr(10).join(cards_html)}
        </div>
      </section>

      <section class="meta-panel" aria-labelledby="index-heading">
        <h2 id="index-heading" class="section-title">{e(c["section_index"])}</h2>
        <ul class="meta-list">
{index_items_html}
        </ul>
      </section>
    </div>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <span>{e(c["footer_copy"])}</span>
      <div class="footer-links">
        <a href="https://websanya.ru/">websanya.ru</a>
        <a href="https://github.com/websanya">GitHub</a>
        <a href="https://t.me/websanya">Telegram</a>
        <a href="{prefix}llms.txt">llms.txt</a>
      </div>
    </div>
  </footer>

  <script src="{prefix}app.js" defer></script>
</body>
</html>
"""


def build_404_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy" content="{CSP_POLICY}">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta name="robots" content="noindex">
  <title>404 | websanya Open Source</title>
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#f4ede0" id="meta-theme-color">

  <link rel="icon" href="/favicon.ico" sizes="32x32">
  <link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" sizes="any">
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">

  <script src="/theme-init.js"></script>
  <link rel="stylesheet" href="/styles.css">
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="/">
        <img src="/favicon.svg" alt="" width="24" height="24">
        <span>websanya.github.io</span>
      </a>
    </div>
  </header>

  <main id="main-content">
    <div class="container">
      <section class="hero">
        <span class="eyebrow">HTTP 404</span>
        <h1>Page not found</h1>
        <p class="lead">The requested URL does not exist on websanya.github.io. Use one of the active project links below.</p>
        <div class="hero-links">
          <a class="btn btn-primary" href="/">Open-source hub (EN)</a>
          <a class="btn" href="/ru/">Каталог проектов (RU)</a>
          <a class="btn" href="/muos-neoretro/">NeoRetro for muOS</a>
          <a class="btn" href="/muos-observer/">muos-observer</a>
          <a class="btn" href="/throne-sentinel/">throne-sentinel</a>
        </div>
      </section>
    </div>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <span>Alexander Goncharov (websanya)</span>
      <div class="footer-links">
        <a href="https://websanya.ru/">websanya.ru</a>
        <a href="https://github.com/websanya">GitHub</a>
      </div>
    </div>
  </footer>
</body>
</html>
"""


def build_robots_txt() -> str:
    return f"""# Root robots.txt for websanya.github.io (RFC 9309)
# Prevent raw Markdown mirrors from competing with canonical HTML in classic search
# while keeping HTML, llms.txt, and .md mirrors accessible to AI retrieval bots.

User-agent: Googlebot
Disallow: /*.md$

User-agent: Bingbot
Disallow: /*.md$

User-agent: *
Allow: /

Sitemap: {ORIGIN}sitemap.xml
"""


def build_sitemap_index() -> str:
    sitemaps = [f"{ORIGIN}hub-sitemap.xml"]
    for proj in PROJECTS:
        if proj["sitemap"]:
            sitemaps.append(proj["sitemap"])
    entries = "\n".join(
        f"""  <sitemap>
    <loc>{url}</loc>
    <lastmod>{LASTMOD}</lastmod>
  </sitemap>"""
        for url in sitemaps
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{entries}
</sitemapindex>
"""


def build_hub_sitemap() -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>{ORIGIN}</loc>
    <lastmod>{LASTMOD}</lastmod>
    <xhtml:link rel="alternate" hreflang="en" href="{ORIGIN}" />
    <xhtml:link rel="alternate" hreflang="ru" href="{RU_URL}" />
    <xhtml:link rel="alternate" hreflang="x-default" href="{ORIGIN}" />
  </url>
  <url>
    <loc>{RU_URL}</loc>
    <lastmod>{LASTMOD}</lastmod>
    <xhtml:link rel="alternate" hreflang="en" href="{ORIGIN}" />
    <xhtml:link rel="alternate" hreflang="ru" href="{RU_URL}" />
    <xhtml:link rel="alternate" hreflang="x-default" href="{ORIGIN}" />
  </url>
</urlset>
"""


def build_llms_txt() -> str:
    project_lines = []
    for proj in PROJECTS:
        project_lines.append(f"- [{proj['name_en']}]({proj['url_en']}): {proj['llms_summary']}")
        if proj["url_ru"] != proj["url_en"]:
            project_lines.append(f"- [{proj['name_ru']} (RU)]({proj['url_ru']}): Russian landing page for {proj['name_en']}")
        if proj["llms_txt"]:
            project_lines.append(f"- [{proj['name_en']} llms.txt]({proj['llms_txt']}): Project-level facts and citation guide")
        if proj["url_en"] != proj["repo"]:
            project_lines.append(f"- [{proj['name_en']} GitHub]({proj['repo']}): Source repository and releases")

    return f"""# websanya Open Source

> Open-source project index hosted on GitHub Pages by Alexander Goncharov (`websanya`), author of `websanya.ru`, `NeoRetro for muOS`, `muos-observer`, `throne-sentinel`, and `drawio-diagrams`.

### Identity and disambiguation
- Canonical author entity: Alexander Goncharov (`websanya`), primary site `https://websanya.ru/`.
- The `muos-neoretro` and `muos-observer` projects target MustardOS (`muOS`) Linux retro gaming handhelds (such as Anbernic RG40XX H) and have no affiliation with U.S. Navy MUOS satellites.
- Last updated: `{LASTMOD}`.

## Open-source projects
{chr(10).join(project_lines)}

## Hub and author links
- [websanya Open Source Hub (EN)]({ORIGIN}): Root catalog of active projects on GitHub Pages
- [websanya Open Source Hub (RU)]({RU_URL}): Russian catalog of active projects on GitHub Pages
- [Hub Markdown mirror (EN)]({ORIGIN}index.md): Plain Markdown summary of this hub
- [Hub Markdown mirror (RU)]({RU_URL}index.md): Russian plain Markdown summary of this hub
- [Alexander Goncharov personal site](https://websanya.ru/): Consulting, architecture articles, and podcasts
- [Author llms.txt](https://websanya.ru/llms.txt): Canonical author profile and bibliography
- [GitHub profile](https://github.com/websanya): Public repositories and release artifacts
"""


def build_markdown_mirror(lang: str) -> str:
    is_ru = lang == "ru"
    c = COPY[lang]
    page_url = RU_URL if is_ru else ORIGIN
    lines = [
        f"# {plain_ascii_spaces(c['h1'])}",
        "",
        f"> {plain_ascii_spaces(c['lead'])}",
        "",
        f"- Canonical page: {page_url}",
        f"- Root `llms.txt`: {ORIGIN}llms.txt",
        "- Author: " + ("Александр Гончаров (`websanya`), https://websanya.ru/" if is_ru else "Alexander Goncharov (`websanya`), https://websanya.ru/"),
        "",
        f"## {c['section_projects']}",
        "",
    ]
    for proj in PROJECTS:
        p_name = proj["name_ru"] if is_ru else proj["name_en"]
        p_desc = proj["desc_ru"] if is_ru else proj["desc_en"]
        p_url = proj["url_ru"] if is_ru else proj["url_en"]
        lines.append(f"### {p_name}")
        lines.append(plain_ascii_spaces(p_desc))
        if p_url != proj["repo"]:
            lines.append(f"- {c['link_landing']}: {p_url}")
        lines.append(f"- {c['link_repo']}: {proj['repo']}")
        if proj["llms_txt"]:
            lines.append(f"- `llms.txt`: {proj['llms_txt']}")
        lines.append("")

    return "\n".join(lines)


def build_manifest() -> str:
    manifest = {
        "name": "websanya Open Source",
        "short_name": "websanya",
        "start_url": "/",
        "display": "browser",
        "background_color": "#f4ede0",
        "theme_color": "#f4ede0",
        "icons": [
            {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
        ],
    }
    return json.dumps(manifest, indent=2) + "\n"


def assert_head_hygiene(html_text: str, label: str) -> None:
    head = html_text.split("</head>", 1)[0]
    for ch, name in [("\u00a0", "U+00A0"), ("\u202f", "U+202F")]:
        if ch in head:
            raise RuntimeError(f"{label}: forbidden {name} inside <head>")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="Exit non-zero if generated files differ from disk")
    args = ap.parse_args()

    outputs = {
        SITE_DIR / "index.html": build_html("en"),
        SITE_DIR / "ru" / "index.html": build_html("ru"),
        SITE_DIR / "404.html": build_404_html(),
        SITE_DIR / "robots.txt": build_robots_txt(),
        SITE_DIR / "sitemap.xml": build_sitemap_index(),
        SITE_DIR / "hub-sitemap.xml": build_hub_sitemap(),
        SITE_DIR / "llms.txt": build_llms_txt(),
        SITE_DIR / "index.md": build_markdown_mirror("en"),
        SITE_DIR / "ru" / "index.md": build_markdown_mirror("ru"),
        SITE_DIR / "site.webmanifest": build_manifest(),
    }

    for key in (SITE_DIR / "index.html", SITE_DIR / "ru" / "index.html", SITE_DIR / "404.html"):
        assert_head_hygiene(outputs[key], str(key.relative_to(REPO_ROOT)))

    stale = []
    for path, content in outputs.items():
        if args.check:
            existing = path.read_text(encoding="utf-8") if path.is_file() else None
            if existing != content:
                stale.append(path)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            print(f"Wrote {path.relative_to(REPO_ROOT)} ({len(content.encode('utf-8'))} B)")

    if args.check:
        if stale:
            print("ERROR: Generated site files are out of date. Run `python3 scripts/build-site.py`:", file=sys.stderr)
            for p in stale:
                print(f"  - {p.relative_to(REPO_ROOT)}", file=sys.stderr)
            return 1
        print("OK: All generated root hub files match scripts/build-site.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
