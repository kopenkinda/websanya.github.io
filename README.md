# websanya.github.io

Root hub and origin-level SEO/GEO infrastructure for Alexander Goncharov (`websanya`) open-source projects hosted on GitHub Pages.

Live hub: [websanya.github.io](https://websanya.github.io/) (EN) · [websanya.github.io/ru/](https://websanya.github.io/ru/) (RU) · [websanya.ru](https://websanya.ru/)

## What lives here

- Bilingual static landing pages (`site/index.html`, `site/ru/index.html`) and Markdown mirrors (`site/index.md`, `site/ru/index.md`) generated deterministically by `scripts/build-site.py`.
- Origin-level `site/robots.txt` (RFC 9309 §2.1) with `Sitemap: https://websanya.github.io/sitemap.xml`, AI crawler access, and `.md` deduplication rules for classic search engines.
- Root `site/sitemap.xml` (`<sitemapindex>`) aggregating `hub-sitemap.xml` and project sitemaps (`/muos-neoretro/sitemap.xml`, `/muos-observer/sitemap.xml`).
- Root `site/llms.txt` following `llmstxt.org` grammar, linking all OSS projects and `https://websanya.ru/llms.txt`.
- Host-level favicons (`favicon.ico`, `favicon-48x48.png`, `favicon.svg`, `apple-touch-icon.png`, `site.webmanifest`), `site/404.html` (`noindex`), and canonical Schema.org `WebSite` + `Person` JSON-LD.

## Adding a new OSS project

1. Add the project entry in `PROJECTS` inside `scripts/build-site.py` (include `sitemapUrl` if it publishes GitHub Pages).
2. Regenerate all static files and verify parity:
   ```bash
   python3 scripts/build-site.py
   python3 scripts/build-site.py --check
   ```
3. Commit and push to `main`. GitHub Actions verifies JS syntax, HTML5 validity (`vnu`), and deterministic generator output before publishing.

## License

[MIT](LICENSE)
