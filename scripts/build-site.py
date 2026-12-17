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

from media import PROJECTS as MEDIA_PROJECTS

CARD_IMAGES = {slug: (light, dark) for slug, light, dark, _, _ in MEDIA_PROJECTS}

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = REPO_ROOT / "site"

ORIGIN = "https://websanya.github.io/"
RU_URL = "https://websanya.github.io/ru/"
LASTMOD = "2026-12-18"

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
    "media-src 'self'; "
    "object-src 'none'; "
    "base-uri 'self'; "
    "form-action 'none';"
)

LLMS_QUOTE = (
    "Index of open-source projects by Alexander Goncharov (websanya), covering muOS handheld themes and "
    "telemetry tools, a fail-closed Rust macOS PF guard, a Homebrew tap, an agent skill for draw.io "
    "diagrams, Rust Telegram bots, a smart-speaker MCP and LED suite, and an MTProto RSS bridge. "
    "Everything ships as static GitHub Pages or open GitHub repos with no tracking."
)

GROUPS = [
    {"slug": "muos", "name_en": "muOS handhelds", "name_ru": "Консоли на muOS"},
    {"slug": "macos-system", "name_en": "macOS and system tools", "name_ru": "macOS и системные утилиты"},
    {"slug": "ai-bots", "name_en": "AI agents and bots", "name_ru": "ИИ-агенты и боты"},
]

PROJECTS = [
    {
        "slug": "muos-neoretro",
        "group": "muos",
        "name_en": "NeoRetro for muOS",
        "name_ru": "NeoRetro для muOS",
        "tags": ["muOS Andromeda", "5 resolutions", "MIT / GPL-3.0"],
        "tags_ru": ["muOS Andromeda", "5 разрешений", "MIT / GPL-3.0"],
        "url_en": "https://websanya.github.io/muos-neoretro/",
        "url_ru": "https://websanya.github.io/muos-neoretro/ru/",
        "repo": "https://github.com/websanya/muos-neoretro",
        "llms_txt": "https://websanya.github.io/muos-neoretro/llms.txt",
        "sitemap": "https://websanya.github.io/muos-neoretro/sitemap.xml",
        "desc_en": (
            "Dark and Light theme pair for muOS (MustardOS) 2606.0 Andromeda with separate native layouts "
            "across five handheld resolutions (640x480 to 1280x720), horizontal Explore carousel, opaque "
            "in-game HUD overlays, and an optional Companion pack installed without SSH."
        ),
        "desc_ru": (
            "Темная и светлая темы для muOS (MustardOS) 2606.0 Andromeda с отдельной версткой под пять "
            "нативных разрешений экрана (от 640x480 до 1280x720), каруселью Explore, непрозрачными "
            "HUD-оверлеями и пакетом Companion, который ставится без SSH."
        ),
        "llms_summary": "Dark and Light themes for muOS 2606.0 Andromeda across 5 native resolutions plus optional Companion pack installed without SSH",
    },
    {
        "slug": "muos-observer",
        "group": "muos",
        "name_en": "muos-observer",
        "name_ru": "muos-observer",
        "tags": ["Go", "SQLite", "MIT"],
        "url_en": "https://websanya.github.io/muos-observer/",
        "url_ru": "https://websanya.github.io/muos-observer/ru/",
        "repo": "https://github.com/websanya/muos-observer",
        "llms_txt": "https://websanya.github.io/muos-observer/llms.txt",
        "sitemap": "https://websanya.github.io/muos-observer/sitemap.xml",
        "desc_en": (
            "Self-hosted playtime tracker for muOS Andromeda handhelds, written in Go with SQLite. "
            "Renders shareable 1080x1350 summary cards, syncs RetroAchievements, and measures overnight "
            "battery drain in sleep mode. Exports to Prometheus, Grafana, Zabbix, and Loki without "
            "microSD writes."
        ),
        "desc_ru": (
            "Трекер игрового времени для своего сервера и консолей на muOS Andromeda, на Go и SQLite. "
            "Рендерит карточки 1080x1350, синхронизирует RetroAchievements, замеряет разряд батареи за "
            "ночь в режиме сна. Экспорт в Prometheus, Grafana, Zabbix и Loki без записи на microSD."
        ),
        "llms_summary": "Self-hosted Go playtime tracker for muOS Andromeda, 1080x1350 summary cards, RetroAchievements sync, and overnight sleep battery drain, with exports to Prometheus, Grafana, Zabbix, and Loki",
    },
    {
        "slug": "muos-theme-lint",
        "group": "muos",
        "name_en": "muos-theme-lint",
        "name_ru": "muos-theme-lint",
        "tags": ["Python CLI", "GitHub Action", "MIT"],
        "url_en": "https://github.com/websanya/muos-theme-lint",
        "url_ru": "https://github.com/websanya/muos-theme-lint",
        "repo": "https://github.com/websanya/muos-theme-lint",
        "llms_txt": "",
        "sitemap": "",
        "desc_en": (
            "Static validator and PlutoSVG glyph compatibility linter for muOS themes. Ships as a Python "
            "CLI and a GitHub Action with no runtime dependencies."
        ),
        "desc_ru": (
            "Статический валидатор тем muOS и линтер совместимости глифов PlutoSVG. Python CLI и GitHub "
            "Action без зависимостей в рантайме."
        ),
        "llms_summary": "Static muOS theme validator and PlutoSVG glyph compatibility linter as a Python CLI and GitHub Action, no runtime dependencies",
    },
    {
        "slug": "muos-device-lab",
        "group": "muos",
        "name_en": "muos-device-lab",
        "name_ru": "muos-device-lab",
        "tags": ["Python 3.12+", "E2E QA", "MIT"],
        "url_en": "https://github.com/websanya/muos-device-lab",
        "url_ru": "https://github.com/websanya/muos-device-lab",
        "repo": "https://github.com/websanya/muos-device-lab",
        "llms_txt": "",
        "sitemap": "",
        "desc_en": (
            "Dependency-free remote E2E QA harness on Python 3.12+ for muOS handhelds over SSH. Drives "
            "input via evemu-event and captures screens via screen.sh. Verified on Anbernic RG40XX H."
        ),
        "desc_ru": (
            "Стенд для удаленных E2E-тестов консолей на muOS по SSH, Python 3.12+, без зависимостей. "
            "Управляет вводом через evemu-event и снимает экран через screen.sh. Проверен на Anbernic "
            "RG40XX H."
        ),
        "llms_summary": "Dependency-free Python 3.12+ remote E2E QA harness for muOS handhelds over SSH via evemu-event and screen.sh, verified on Anbernic RG40XX H",
    },
    {
        "slug": "throne-sentinel",
        "group": "macos-system",
        "name_en": "throne-sentinel",
        "name_ru": "throne-sentinel",
        "tags": ["Rust", "macOS PF", "MIT"],
        "url_en": "https://websanya.github.io/throne-sentinel/",
        "url_ru": "https://websanya.github.io/throne-sentinel/ru/",
        "repo": "https://github.com/websanya/throne-sentinel",
        "llms_txt": "https://websanya.github.io/throne-sentinel/llms.txt",
        "sitemap": "https://websanya.github.io/throne-sentinel/sitemap.xml",
        "desc_en": (
            "Fail-closed PF firewall guard for macOS that blocks network traffic on failure, with a menu-bar "
            "controller, localhost Battle-Card UI, CLI, and SHA-256 verified release updater for Throne "
            "headless. Written in Rust, no Electron."
        ),
        "desc_ru": (
            "Утилита для macOS, которая блокирует сетевой трафик через PF при сбое (fail-closed). Контроллер в "
            "строке меню, интерфейс Battle-Card на localhost, CLI и апдейтер с проверкой SHA-256 для "
            "Throne headless. Написан на Rust без Electron."
        ),
        "llms_summary": "Rust fail-closed macOS PF guard, menu-bar controller, localhost Battle-Card UI, CLI, and SHA-256 verified updater for Throne headless",
    },
    {
        "slug": "homebrew-tap",
        "group": "macos-system",
        "name_en": "homebrew-tap",
        "name_ru": "homebrew-tap",
        "tags": ["Ruby", "Homebrew", "MIT"],
        "url_en": "https://github.com/websanya/homebrew-tap",
        "url_ru": "https://github.com/websanya/homebrew-tap",
        "repo": "https://github.com/websanya/homebrew-tap",
        "llms_txt": "",
        "sitemap": "",
        "desc_en": (
            "Homebrew tap for my tools. For now it ships only throne-sentinel (brew install "
            "websanya/tap/throne-sentinel)."
        ),
        "desc_ru": (
            "Homebrew-tap с моими утилитами. Пока в нем только throne-sentinel (brew install "
            "websanya/tap/throne-sentinel)."
        ),
        "llms_summary": "Homebrew tap for websanya tools, for now shipping only throne-sentinel via brew install websanya/tap/throne-sentinel",
    },
    {
        "slug": "backup-proof",
        "group": "macos-system",
        "name_en": "backup-proof",
        "name_ru": "backup-proof",
        "tags": ["Python 3.12+", "Restic", "Prometheus", "MIT"],
        "url_en": "https://websanya.github.io/backup-proof/",
        "url_ru": "https://websanya.github.io/backup-proof/ru/",
        "repo": "https://github.com/websanya/backup-proof",
        "llms_txt": "https://websanya.github.io/backup-proof/llms.txt",
        "sitemap": "https://websanya.github.io/backup-proof/sitemap.xml",
        "desc_en": (
            "Zero-dependency Python 3.12+ CLI that verifies Restic snapshot freshness, checks required "
            "files inside the latest snapshot, and flags local config drift. Outputs JSON, Prometheus "
            "textfile metrics, and no-redirect Healthchecks pings."
        ),
        "desc_ru": (
            "Python 3.12+ CLI без сторонних зависимостей для проверки свежести снимков Restic, "
            "наличия обязательных файлов внутри снимка и дрейфа локальных конфигов. Отдает JSON, "
            "метрики Prometheus textfile и пинги Healthchecks без редиректов."
        ),
        "llms_summary": "Zero-dependency Python 3.12+ CLI verifying Restic snapshot freshness, required files inside the snapshot, and local config drift with JSON, Prometheus textfile, and Healthchecks outputs",
    },
    {
        "slug": "fleet-vpn-telemetry",
        "group": "macos-system",
        "name_en": "fleet-vpn-telemetry",
        "name_ru": "fleet-vpn-telemetry",
        "tags": ["Python 3.12+", "WireGuard / AWG", "VLESS / TrustTunnel", "MIT"],
        "url_en": "https://websanya.github.io/fleet-vpn-telemetry/",
        "url_ru": "https://websanya.github.io/fleet-vpn-telemetry/ru/",
        "repo": "https://github.com/websanya/fleet-vpn-telemetry",
        "llms_txt": "https://websanya.github.io/fleet-vpn-telemetry/llms.txt",
        "sitemap": "https://websanya.github.io/fleet-vpn-telemetry/sitemap.xml",
        "desc_en": (
            "Zero-dependency Python 3.12+ collector normalizing per-client VPN telemetry across "
            "WireGuard, AmneziaWG, Xray/VLESS, and TrustTunnel with direct/relay path separation, "
            "JSON, Zabbix LLD, and Prometheus textfile outputs."
        ),
        "desc_ru": (
            "Python 3.12+ сборщик без сторонних зависимостей для единой поклиентской телеметрии "
            "WireGuard, AmneziaWG, Xray/VLESS и TrustTunnel с разделением direct/relay, JSON, "
            "Zabbix LLD и Prometheus textfile."
        ),
        "llms_summary": "Zero-dependency Python 3.12+ collector normalizing per-client VPN telemetry across WireGuard, AmneziaWG, Xray/VLESS, and TrustTunnel with JSON, Zabbix LLD, and Prometheus textfile outputs",
    },
    {
        "slug": "grafana-dashboard-linter",
        "group": "macos-system",
        "name_en": "grafana-dashboard-linter",
        "name_ru": "grafana-dashboard-linter",
        "tags": ["Python 3.12+", "Grafana", "GitHub Action", "SARIF", "MIT"],
        "url_en": "https://websanya.github.io/grafana-dashboard-linter/",
        "url_ru": "https://websanya.github.io/grafana-dashboard-linter/ru/",
        "repo": "https://github.com/websanya/grafana-dashboard-linter",
        "llms_txt": "https://websanya.github.io/grafana-dashboard-linter/llms.txt",
        "sitemap": "https://websanya.github.io/grafana-dashboard-linter/sitemap.xml",
        "desc_en": (
            "Zero-dependency Python 3.12+ static linter, GitHub Action, and pre-commit hook for Grafana "
            "dashboard JSON files. Catches broken /d/<uid> links, gridPos overlaps, datasource issues, "
            "Light/Dark contrast hazards, and opt-in 390px mobile rules with SARIF 2.1.0 output."
        ),
        "desc_ru": (
            "Статический линтер JSON-дашбордов Grafana на Python 3.12+ без зависимостей: CLI, GitHub "
            "Action и pre-commit хук. Проверяет битые ссылки /d/<uid>, перекрытия gridPos, датасорсы, "
            "контраст Light/Dark и опциональные мобильные правила 390px с выводом в SARIF 2.1.0."
        ),
        "llms_summary": "Zero-dependency Python 3.12+ static linter, GitHub Action, and pre-commit hook for Grafana dashboard JSON with broken link, gridPos, Light/Dark contrast, mobile 390px rules, and SARIF 2.1.0 output",
    },
    {
        "slug": "drawio-diagrams",
        "group": "ai-bots",
        "name_en": "drawio-diagrams",
        "name_ru": "drawio-diagrams",
        "tags": ["Agent Skill", "draw.io", "Python", "MIT"],
        "tags_ru": ["Навык для агентов", "draw.io", "Python", "MIT"],
        "url_en": "https://websanya.github.io/drawio-diagrams/",
        "url_ru": "https://websanya.github.io/drawio-diagrams/ru/",
        "repo": "https://github.com/websanya/drawio-diagrams",
        "llms_txt": "https://websanya.github.io/drawio-diagrams/llms.txt",
        "sitemap": "https://websanya.github.io/drawio-diagrams/sitemap.xml",
        "desc_en": (
            "Agent skill for building editable .drawio diagrams: architecture, DFD, UML sequence, "
            "workflow, and slide decks. Non-crossing orthogonal routing, native Electron XML, "
            "--export-only edit preservation, and a fix for the macOS Launch Services crash. Included in "
            "Agentic Awesome Skills."
        ),
        "desc_ru": (
            "Навык для ИИ-агентов по сборке редактируемых схем архитектуры, DFD, UML sequence, workflow и "
            "слайдов в формате .drawio с непересекающейся трассировкой, нативным Electron XML, режимом "
            "--export-only и обходом падения Launch Services на macOS. Включен в каталог Agentic Awesome "
            "Skills."
        ),
        "llms_summary": "Agent skill for editable .drawio diagrams with non-crossing routing, native Electron XML, --export-only, and a fix for the macOS Launch Services crash (included in Agentic Awesome Skills)",
    },
    {
        "slug": "slovobot-pro",
        "group": "ai-bots",
        "name_en": "slovobot-pro",
        "name_ru": "slovobot-pro",
        "tags": ["Rust", "PostgreSQL 19", "Telegram bot", "MIT"],
        "tags_ru": ["Rust", "PostgreSQL 19", "Telegram-бот", "MIT"],
        "url_en": "https://websanya.github.io/slovobot-pro/",
        "url_ru": "https://websanya.github.io/slovobot-pro/ru/",
        "repo": "https://github.com/websanya/slovobot-pro",
        "llms_txt": "https://websanya.github.io/slovobot-pro/llms.txt",
        "sitemap": "https://websanya.github.io/slovobot-pro/sitemap.xml",
        "desc_en": (
            "Telegram group bot written in Rust on PostgreSQL 19. 45 commands across seven modules "
            "covering analytics, reputation, quote stickers rendered on CPU, daily awards, challenges, "
            "and privacy controls."
        ),
        "desc_ru": (
            "Групповой Telegram-бот на Rust и PostgreSQL 19, 45 команд в семи модулях. Аналитика, "
            "репутация, стикеры-цитаты, которые рендерятся на CPU, ежедневные награды, испытания и "
            "управление приватностью."
        ),
        "llms_summary": "Rust Telegram group bot on PostgreSQL 19 with 45 commands across seven modules, analytics, reputation, quote stickers rendered on CPU, daily awards, challenges, and privacy controls",
    },
    {
        "slug": "ironscribe",
        "group": "ai-bots",
        "name_en": "Ironscribe",
        "name_ru": "Ironscribe",
        "tags": ["Rust", "D&D 5e", "Telegram bot", "MIT / Apache-2.0"],
        "tags_ru": ["Rust", "D&D 5e", "Telegram-бот", "MIT / Apache-2.0"],
        "url_en": "https://websanya.github.io/ironscribe/",
        "url_ru": "https://websanya.github.io/ironscribe/ru/",
        "repo": "https://github.com/websanya/ironscribe",
        "llms_txt": "https://websanya.github.io/ironscribe/llms.txt",
        "sitemap": "https://websanya.github.io/ironscribe/sitemap.xml",
        "desc_en": (
            "Self-hosted AI Dungeon Master bot in Rust for async D&D 5e games in Telegram chats. "
            "Deterministic CSPRNG dice, clear turn windows with /pause and /resume, SQLite or "
            "PostgreSQL 19 storage, Foundry and D&D Beyond JSON import, and 2D PNG battlemaps."
        ),
        "desc_ru": (
            "Открытый ИИ-мастер на Rust для асинхронных партий D&D 5e в группах Telegram. "
            "Честные кубы CSPRNG, окна хода с паузой и догонялкой, SQLite или PostgreSQL 19, "
            "импорт листов из Foundry и D&D Beyond и 2D-карты боя в PNG."
        ),
        "llms_summary": "Self-hosted Rust AI Dungeon Master Telegram bot for async D&D 5e with deterministic CSPRNG dice, turn windows, SQLite or PostgreSQL 19, Foundry/D&D Beyond JSON import, and PNG battlemaps",
    },
    {
        "slug": "station-suite",
        "group": "ai-bots",
        "name_en": "station-suite",
        "name_ru": "station-suite",
        "tags": ["Rust", "MCP", "Smart Speaker", "MIT"],
        "tags_ru": ["Rust", "MCP", "Умные колонки", "MIT"],
        "url_en": "https://websanya.github.io/station-suite/",
        "url_ru": "https://websanya.github.io/station-suite/ru/",
        "repo": "https://github.com/websanya/station-suite",
        "llms_txt": "https://websanya.github.io/station-suite/llms.txt",
        "sitemap": "https://websanya.github.io/station-suite/sitemap.xml",
        "desc_en": (
            "Rust workspace for custom smart speakers: a hardware LED and telemetry daemon for Yandex "
            "Station Midi and Lite 2 with ambient weather and European AQI cycling, plus a 10-tool "
            "companion MCP server with RSS digests, Open-Meteo forecasts, and an optional two-way "
            "Telegram pager."
        ),
        "desc_ru": (
            "Набор Rust-сервисов для кастомных умных колонок: аппаратный демон LED-панели и телеметрии "
            "для Яндекс Станции Миди и Лайт 2 с циклом погоды и индекса AQI, плюс MCP-сервер на 10 "
            "инструментов с дайджестами RSS, прогнозом Open-Meteo и опциональным Telegram-пейджером."
        ),
        "llms_summary": "Rust workspace for Yandex Station Midi and Lite 2 with LED ambient weather/AQI daemon and a 10-tool MCP companion server with RSS digests and optional two-way Telegram pager",
    },
    {
        "slug": "tg-mtproto-rss",
        "group": "ai-bots",
        "name_en": "tg-mtproto-rss",
        "name_ru": "tg-mtproto-rss",
        "tags": ["Rust", "MTProto", "RSS", "MIT"],
        "tags_ru": ["Rust", "MTProto", "RSS", "MIT"],
        "url_en": "https://websanya.github.io/tg-mtproto-rss/",
        "url_ru": "https://websanya.github.io/tg-mtproto-rss/ru/",
        "repo": "https://github.com/websanya/tg-mtproto-rss",
        "llms_txt": "https://websanya.github.io/tg-mtproto-rss/llms.txt",
        "sitemap": "https://websanya.github.io/tg-mtproto-rss/sitemap.xml",
        "desc_en": (
            "Read-only Telegram MTProto-to-RSS 2.0 bridge written in Rust on grammers. Serves public "
            "and private channels over loopback HTTP with an encrypted session file, per-channel TTL "
            "cache, and Prometheus metrics."
        ),
        "desc_ru": (
            "Read-only мост из Telegram MTProto в RSS 2.0 на Rust и grammers. Отдает публичные и "
            "приватные каналы по локальному HTTP с зашифрованным файлом сессии, кэшем с TTL на канал "
            "и метриками Prometheus."
        ),
        "llms_summary": "Read-only Rust Telegram MTProto-to-RSS 2.0 bridge on grammers for public and private channels over loopback HTTP with encrypted session and Prometheus metrics",
    },
]

PAGES_COUNT = sum(1 for p in PROJECTS if p["url_en"] != p["repo"])

COPY = {
    "en": {
        "title": "websanya Open Source | muOS, Rust, Go & Python Projects",
        "description": (
            "Open-source projects by websanya. muOS themes and telemetry, a Rust PF guard for macOS, a "
            "Telegram bot, Homebrew tooling, and draw.io Agent Skills."
        ),
        "og_alt": "websanya Open Source hub with muOS themes and telemetry, a Rust macOS PF guard, a Telegram bot, and Agent Skills",
        "skip": "Skip to main content",
        "eyebrow": "Alexander Goncharov / websanya",
        "h1": "Open-source projects by websanya",
        "lead": (
            "Small self-contained tools built for my own handhelds, homelab, and engineering workflows. "
            "Everything below is open source on GitHub with no cloud accounts or tracking."
        ),
        "cta_site": "websanya.ru",
        "cta_github": "GitHub profile",
        "group_nav_label": "Project groups",
        "aria_language": "Language",
        "aria_theme": "Theme",
        "aria_footer": "Links",
        "group_projects": "projects",
        "link_landing": "Landing & docs",
        "link_repo": "GitHub repo",
        "link_llms": "llms.txt",
        "section_index": "Machine-readable endpoints",
        "index_items": [
            ("Root llms.txt", "llms.txt", "structured directory of projects and canonical links for AI tools"),
            ("Sitemap index", "sitemap.xml", f"aggregated XML sitemap covering the hub and all {PAGES_COUNT} project sites"),
            ("Markdown mirror (EN)", "index.md", "plain Markdown copy of this page"),
            ("Author llms.txt", "https://websanya.ru/llms.txt", "primary identity, consulting, and writing index on websanya.ru"),
        ],
        "theme_system": "Auto",
        "theme_light": "Light",
        "theme_dark": "Dark",
        "reel_caption": "8 projects in 16s",
        "reel_pause": "Pause",
        "reel_play": "Play",
        "video_name": "websanya Open Source project reel",
        "video_desc": "16-second overview of all eight active open-source projects by Alexander Goncharov across muOS handhelds, macOS tools, AI agents, and Telegram bots.",
        "footer_copy": "Alexander Goncharov (websanya). Static HTML, self-hosted fonts, zero trackers.",
    },
    "ru": {
        "title": "Открытые проекты websanya | muOS, Rust, Go и Python",
        "description": (
            "Открытые проекты Александра Гончарова. Темы и телеметрия для muOS, Rust-страж PF на macOS, "
            "Telegram-бот, Homebrew-tap и навыки ИИ-агентов для draw.io."
        ),
        "og_alt": "Каталог открытых проектов websanya с темами и телеметрией для muOS, Rust-стражем PF, Telegram-ботом и навыками для ИИ-агентов",
        "skip": "Перейти к основному содержимому",
        "eyebrow": "Александр Гончаров / websanya",
        "h1": "Открытые проекты websanya",
        "lead": (
            "Небольшие самодостаточные инструменты, которые я делаю для своих портативных консолей, "
            "домашнего сервера и рабочих задач. Все исходники открыты на GitHub, без облачных аккаунтов "
            "и трекеров."
        ),
        "cta_site": "websanya.ru",
        "cta_github": "Профиль GitHub",
        "group_nav_label": "Группы проектов",
        "aria_language": "Язык",
        "aria_theme": "Тема",
        "aria_footer": "Ссылки",
        "group_projects": "проекта",
        "link_landing": "Сайт и описание",
        "link_repo": "Репозиторий GitHub",
        "link_llms": "llms.txt",
        "section_index": "Машиночитаемые индексы",
        "index_items": [
            ("Корневой llms.txt", "../llms.txt", "структурированный каталог проектов и канонических ссылок для ИИ"),
            ("Индекс карт сайта", "../sitemap.xml", f"карты сайта для каталога и всех {PAGES_COUNT} сайтов проектов"),
            ("Markdown-зеркало (RU)", "index.md", "чистая текстовая версия этой страницы"),
            ("llms.txt автора", "https://websanya.ru/llms.txt", "основной профиль, статьи и консультации на websanya.ru"),
        ],
        "theme_system": "Авто",
        "theme_light": "Светлая",
        "theme_dark": "Темная",
        "reel_caption": "8 проектов за 16 с",
        "reel_pause": "Пауза",
        "reel_play": "Смотреть",
        "video_name": "Обзор открытых проектов websanya",
        "video_desc": "16-секундный обзор восьми активных открытых проектов Александра Гончарова для консолей на muOS, macOS, ИИ-агентов и Telegram.",
        "footer_copy": "Александр Гончаров (websanya). Статический HTML, локальные шрифты, без трекеров.",
    },
}


def e(val: str) -> str:
    return html.escape(str(val), quote=True)


def plain_ascii_spaces(val: str) -> str:
    return str(val).replace("\u00a0", " ").replace("\u202f", " ")


def projects_in_group(slug: str) -> list[dict]:
    return [proj for proj in PROJECTS if proj["group"] == slug]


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
                "item": {
                    "@type": "SoftwareSourceCode",
                    "name": proj["name_ru"] if is_ru else proj["name_en"],
                    "description": proj["desc_ru"] if is_ru else proj["desc_en"],
                    "url": proj["url_ru"] if is_ru else proj["url_en"],
                    "codeRepository": proj["repo"],
                },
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
                "jobTitle": "Deputy CTO",
                "url": "https://websanya.ru/",
                "sameAs": EXTERNAL_PROFILES,
            },
            {
                "@type": "WebSite",
                "@id": f"{ORIGIN}#website",
                "url": ORIGIN,
                "name": "websanya Open Source",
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
                "dateModified": LASTMOD,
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
            {
                "@type": "VideoObject",
                "@id": f"{page_url}#showcase-video",
                "name": plain_ascii_spaces(c["video_name"]),
                "description": plain_ascii_spaces(c["video_desc"]),
                "thumbnailUrl": f"{ORIGIN}assets/hero-showcase.webp",
                "contentUrl": f"{ORIGIN}assets/hero-showcase.mp4",
                "uploadDate": LASTMOD,
                "duration": "PT16S",
                "inLanguage": "ru" if is_ru else "en",
                "author": {"@id": PERSON_ID},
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

    group_nav_html = "\n".join(
        f'        <a class="group-pill" href="#group-{g["slug"]}">'
        f'{e(g["name_ru"] if is_ru else g["name_en"])}</a>'
        for g in GROUPS
    )

    groups_html = []
    for g in GROUPS:
        gname = g["name_ru"] if is_ru else g["name_en"]
        cards = []
        for proj in projects_in_group(g["slug"]):
            p_name = proj["name_ru"] if is_ru else proj["name_en"]
            p_desc = proj["desc_ru"] if is_ru else proj["desc_en"]
            p_url = proj["url_ru"] if is_ru else proj["url_en"]
            tags = proj.get("tags_ru") if is_ru and proj.get("tags_ru") else proj["tags"]
            pills = "\n".join(
                f'            <li><span class="pill{" pill-jade" if i == 0 else ""}">{e(tag)}</span></li>'
                for i, tag in enumerate(tags)
            )
            links = []
            if p_url != proj["repo"]:
                links.append(
                    f'<li><a href="{e(p_url)}">{e(c["link_landing"])}'
                    f'<span class="visually-hidden">: {e(p_name)}</span></a></li>'
                )
            links.append(
                f'<li><a href="{e(proj["repo"])}">{e(c["link_repo"])}'
                f'<span class="visually-hidden">: {e(p_name)}</span></a></li>'
            )
            if proj["llms_txt"]:
                links.append(
                    f'<li><a href="{e(proj["llms_txt"])}">{e(c["link_llms"])}'
                    f'<span class="visually-hidden">: {e(p_name)}</span></a></li>'
                )
            links_html = "\n".join(f"            {ln}" for ln in links)

            light_image, dark_image = CARD_IMAGES[proj["slug"]]
            images = f'<img src="{prefix}assets/cards/{light_image}" alt="" width="960" height="540" loading="lazy" decoding="async"'
            if light_image == dark_image:
                images += ">"
            else:
                images += f' data-card-theme="light"><img src="{prefix}assets/cards/{dark_image}" alt="" width="960" height="540" loading="lazy" decoding="async" data-card-theme="dark">'

            cards.append(
                f"""        <article class="card">
          <h3>{e(p_name)}</h3>
          <a class="card-media" href="{e(p_url)}" tabindex="-1" aria-hidden="true">
            {images}
          </a>
          <ul class="card-meta">
{pills}
          </ul>
          <p>{e(p_desc)}</p>
          <ul class="card-links">
{links_html}
          </ul>
        </article>"""
            )

        count_label = f"{len(cards)} {c['group_projects']}"
        groups_html.append(
            f"""      <section class="project-group" id="group-{g["slug"]}" aria-labelledby="group-{g["slug"]}-title">
        <h2 id="group-{g["slug"]}-title" class="group-title">{e(gname)} <span class="group-count" aria-hidden="true">{len(cards)}</span><span class="visually-hidden"> {count_label}</span></h2>
        <div class="project-grid">
{chr(10).join(cards)}
        </div>
      </section>"""
        )

    index_items_html = "\n".join(
        f'          <li><a href="{e(href)}">{e(label)}</a> ({e(note)}).</li>'
        for label, href, note in c["index_items"]
    )
    json_ld = build_json_ld(lang)

    return f"""<!DOCTYPE html>
<html lang="{lang}" data-asset-base="{prefix}">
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

  <link rel="preload" as="image" href="{prefix}assets/hero-showcase.webp" fetchpriority="high">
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
        <nav class="segmented" aria-label="{e(c["aria_language"])}">
          {lang_nav}
        </nav>
        <div class="segmented" role="group" aria-label="{e(c["aria_theme"])}">
          <button type="button" class="seg-btn" data-theme-btn="system" aria-pressed="true">{e(c["theme_system"])}</button>
          <button type="button" class="seg-btn" data-theme-btn="light" aria-pressed="false">{e(c["theme_light"])}</button>
          <button type="button" class="seg-btn" data-theme-btn="dark" aria-pressed="false">{e(c["theme_dark"])}</button>
        </div>
      </div>
    </div>
  </header>

  <main id="main-content">
    <div class="container">
      <section class="hero" aria-labelledby="hero-title">
        <div class="hero-copy">
          <p class="eyebrow">{e(c["eyebrow"])}</p>
          <h1 id="hero-title">{e(c["h1"])}</h1>
          <p class="lead">{e(c["lead"])}</p>
          <div class="hero-links">
            <a class="btn btn-primary" href="https://websanya.ru/">{e(c["cta_site"])}</a>
            <a class="btn" href="https://github.com/websanya">{e(c["cta_github"])}</a>
          </div>
        </div>
        <figure class="hero-reel">
          <img class="reel-poster" data-reel-poster="light" src="{prefix}assets/hero-showcase.webp" alt="" width="960" height="608">
          <img class="reel-poster" data-reel-poster="dark" src="{prefix}assets/hero-showcase-dark.webp" alt="" width="960" height="608">
          <video class="reel-video" muted loop playsinline preload="none" width="960" height="608" poster="{prefix}assets/hero-showcase.webp" data-poster-light="{prefix}assets/hero-showcase.webp" data-poster-dark="{prefix}assets/hero-showcase-dark.webp" data-video-light="{prefix}assets/hero-showcase.mp4" data-video-dark="{prefix}assets/hero-showcase-dark.mp4" data-hero-video>
            <source src="{prefix}assets/hero-showcase.mp4" type="video/mp4">
          </video>
          <figcaption class="reel-bar">
            <span class="reel-caption">{e(c["reel_caption"])}</span>
            <button type="button" class="reel-toggle" hidden data-reel-toggle data-label-pause="{e(c["reel_pause"])}" data-label-play="{e(c["reel_play"])}">{e(c["reel_pause"])}</button>
          </figcaption>
        </figure>
      </section>

      <nav class="group-nav" aria-label="{e(c["group_nav_label"])}">
{group_nav_html}
      </nav>

{chr(10).join(groups_html)}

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
      <nav class="footer-links" aria-label="{e(c["aria_footer"])}">
        <a href="https://websanya.ru/">websanya.ru</a>
        <a href="https://github.com/websanya">GitHub</a>
        <a href="https://t.me/websanya">Telegram</a>
        <a href="{prefix}llms.txt">llms.txt</a>
      </nav>
    </div>
  </footer>

  <script src="{prefix}app.js" defer></script>
</body>
</html>
"""


def build_404_html() -> str:
    project_links = "\n".join(
        f'          <li><a class="btn" href="{e(proj["url_en"])}">{e(proj["name_en"])}</a></li>'
        for proj in PROJECTS
        if proj["url_en"] != proj["repo"]
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy" content="{CSP_POLICY}">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta name="robots" content="noindex">
  <title>404 | websanya Open Source</title>
  <meta name="description" content="404 page of websanya.github.io. Try the open-source hub or one of the project pages.">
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
  <a class="skip-link" href="#main-content">Skip to main content</a>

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
      <section class="hero" aria-labelledby="hero-title">
        <p class="eyebrow">HTTP 404</p>
        <h1 id="hero-title">Page not found</h1>
        <p class="lead">The requested URL does not exist on websanya.github.io. Try one of these.</p>
        <nav aria-label="Projects">
          <ul class="hero-links">
            <li><a class="btn btn-primary" href="/">Open-source hub (EN)</a></li>
            <li><a class="btn" href="/ru/" lang="ru">Каталог проектов (RU)</a></li>
{project_links}
          </ul>
        </nav>
      </section>
    </div>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <span>Alexander Goncharov (websanya)</span>
      <nav class="footer-links" aria-label="Links">
        <a href="https://websanya.ru/">websanya.ru</a>
        <a href="https://github.com/websanya">GitHub</a>
      </nav>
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

User-agent: YandexBot
Disallow: /*.md$

User-agent: *
Allow: /

Sitemap: {ORIGIN}sitemap.xml
"""


def build_sitemap_index() -> str:
    entries = [
        f"""  <sitemap>
    <loc>{ORIGIN}hub-sitemap.xml</loc>
    <lastmod>{LASTMOD}</lastmod>
  </sitemap>"""
    ]
    for proj in PROJECTS:
        if proj["sitemap"]:
            entries.append(
                f"""  <sitemap>
    <loc>{proj["sitemap"]}</loc>
  </sitemap>"""
            )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(entries)}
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
    def main_bullet(proj: dict) -> str:
        url = proj["repo"] if proj["url_en"] == proj["repo"] else proj["url_en"]
        return f"- [{proj['name_en']}]({url}): {proj['llms_summary']}"

    def optional_bullets(proj: dict) -> list[str]:
        if proj["url_en"] == proj["repo"]:
            return []
        return [
            f"- [{proj['name_en']} (RU)]({proj['url_ru']}): Russian landing page for {proj['name_en']}",
            f"- [{proj['name_en']} llms.txt]({proj['llms_txt']}): Project-level facts and citation guide",
            f"- [{proj['name_en']} GitHub]({proj['repo']}): Source repository and releases",
        ]

    sections = []
    for group in GROUPS:
        bullets = [main_bullet(proj) for proj in projects_in_group(group["slug"])]
        sections.append("## " + group["name_en"] + "\n" + "\n".join(bullets))

    sections.append(
        """## Hub and author links
- [websanya Open Source Hub (EN)](https://websanya.github.io/): Root catalog of active projects on GitHub Pages
- [websanya Open Source Hub (RU)](https://websanya.github.io/ru/): Russian catalog of active projects on GitHub Pages
- [Hub Markdown mirror (EN)](https://websanya.github.io/index.md): Plain Markdown summary of this hub
- [Hub Markdown mirror (RU)](https://websanya.github.io/ru/index.md): Russian plain Markdown summary of this hub
- [Alexander Goncharov personal site](https://websanya.ru/): Consulting, architecture articles, and podcasts
- [Author llms.txt](https://websanya.ru/llms.txt): Canonical author profile and bibliography
- [GitHub profile](https://github.com/websanya): Public repositories and release artifacts"""
    )

    optional_lines: list[str] = []
    for proj in PROJECTS:
        optional_lines.extend(optional_bullets(proj))
    sections.append("## Optional\n" + "\n".join(optional_lines))

    body = "\n\n".join(sections)

    return f"""# websanya Open Source

> {LLMS_QUOTE}

### Identity and disambiguation
- Canonical author entity Alexander Goncharov (`websanya`), main site `https://websanya.ru/`.
- The `muos-neoretro`, `muos-observer`, `muos-theme-lint`, and `muos-device-lab` projects target MustardOS (`muOS`) Linux retro gaming handhelds (such as Anbernic RG40XX H) and have no affiliation with U.S. Navy MUOS satellites.

Last updated `{LASTMOD}`.

{body}
"""


def build_markdown_mirror(lang: str) -> str:
    is_ru = lang == "ru"
    c = COPY[lang]
    page_url = RU_URL if is_ru else ORIGIN
    if is_ru:
        canonical_label = "Каноническая страница"
        llms_label = "Корневой llms.txt"
        author_line = "- Автор Александр Гончаров (`websanya`), сайт [websanya.ru](https://websanya.ru/)"
    else:
        canonical_label = "Canonical page"
        llms_label = "Root llms.txt"
        author_line = "- Author Alexander Goncharov (`websanya`), site [websanya.ru](https://websanya.ru/)"

    lines = [
        f"# {plain_ascii_spaces(c['h1'])}",
        "",
        f"> {plain_ascii_spaces(c['lead'])}",
        "",
        f"- [{canonical_label}]({page_url})",
        f"- [{llms_label}]({ORIGIN}llms.txt)",
        author_line,
        "",
    ]

    for group in GROUPS:
        gname = group["name_ru"] if is_ru else group["name_en"]
        lines.append(f"## {gname}")
        lines.append("")
        for proj in projects_in_group(group["slug"]):
            p_name = proj["name_ru"] if is_ru else proj["name_en"]
            p_desc = proj["desc_ru"] if is_ru else proj["desc_en"]
            p_url = proj["url_ru"] if is_ru else proj["url_en"]
            lines.append(f"### {p_name}")
            lines.append("")
            lines.append(p_desc)
            lines.append("")
            if p_url != proj["repo"]:
                lines.append(f"- [{c['link_landing']}]({p_url})")
            lines.append(f"- [{c['link_repo']}]({proj['repo']})")
            if proj["llms_txt"]:
                lines.append(f"- [{c['link_llms']}]({proj['llms_txt']})")
            lines.append("")

    return "\n".join(lines)


def build_manifest() -> str:
    manifest = {
        "name": "websanya Open Source",
        "short_name": "websanya",
        "lang": "en",
        "scope": "/",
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
