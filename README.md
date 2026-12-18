# websanya.github.io

Root hub and origin-level SEO/GEO infrastructure for Alexander Goncharov (`websanya`) open-source projects hosted on GitHub Pages.

Live hub is at [websanya.github.io](https://websanya.github.io/) (EN) and [websanya.github.io/ru/](https://websanya.github.io/ru/) (RU), plus the personal site [websanya.ru](https://websanya.ru/).

## What lives here

- Bilingual static landing pages (`site/index.html`, `site/ru/index.html`) and Markdown mirrors (`site/index.md`, `site/ru/index.md`) generated deterministically by `scripts/build-site.py`. Projects are split into three categories in `GROUPS` (muOS handhelds, macOS and system tools, AI agents and bots). Each group renders as a mosaic of color slabs: every `PROJECTS` entry carries a matching `group` slug, an `icon` (a file in `scripts/icons`), and a `span` (its width in columns of 12 on desktop), and its color lives in `site/styles.css` as `.slab-<slug>`.
- Origin-level `site/robots.txt` (RFC 9309 §2.1) with `Sitemap: https://websanya.github.io/sitemap.xml`, AI crawler access, and `.md` crawl restriction rules for Googlebot, Bingbot, and YandexBot.
- Root `site/sitemap.xml` (`<sitemapindex>`) aggregating `hub-sitemap.xml` and all project sitemaps (currently 11 Pages projects). `<lastmod>` is set only on the hub entry, so foreign project sitemaps never inherit the hub date.
- Root `site/llms.txt` following `llmstxt.org` grammar with an `### Identity and disambiguation` preamble, `##` sections per project group, and an `## Optional` section holding RU landings, project llms.txt files, and GitHub repository links so the main sections stay clean.
- Host-level favicons (`favicon.ico`, `favicon-48x48.png`, `favicon.svg`, `apple-touch-icon.png`, `site.webmanifest` with `lang` and `scope`), `site/404.html` (`noindex`, skip-link, generated list of every project that has a Pages site), and canonical Schema.org JSON-LD on both hub pages (`Person`, a single stable `WebSite` named "websanya Open Source", `CollectionPage` with `dateModified`, and an `ItemList` of every project as `SoftwareSourceCode` entries with `description` and `codeRepository`).

## Adding a new OSS project

1. Add the group slug to `GROUPS` when the category is new, then add the project entry to `PROJECTS` in `scripts/build-site.py` with the matching `group` value. Projects with GitHub Pages get `url_en`, `url_ru`, `llms_txt`, and `sitemap`; repo-only projects point `url_en` and `url_ru` at the GitHub repo and leave `llms_txt` and `sitemap` empty.
   Give it an `icon` (copy a Phosphor bold SVG into `scripts/icons`) and a `span` so its row adds up to 12, add its card images to `scripts/media.py`, and add a `.slab-<slug>` color to `site/styles.css`.
2. Regenerate all static files and verify parity:
   ```bash
   python3 scripts/build-site.py
   python3 scripts/build-site.py --check
   ```
3. Commit and push to `main`. GitHub Actions verifies JS syntax, HTML5 validity (`vnu`), and deterministic generator output before publishing.

## Credits

Color-slab hub redesign by [Dmitrii Kopenkin](https://github.com/kopenkinda) ([#1](https://github.com/websanya/websanya.github.io/pull/1)).

## License

[MIT](LICENSE)
