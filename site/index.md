# I build tools for muOS handhelds, macOS & servers, and AI agents & bots. All open source on GitHub.

> Small self-contained tools built for my own handhelds, servers, and engineering workflows. Everything below is open source on GitHub with no cloud accounts or tracking.

- [Canonical page](https://websanya.github.io/)
- [Root llms.txt](https://websanya.github.io/llms.txt)
- Author Alexander Goncharov (`websanya`), site [websanya.ru](https://websanya.ru/)

## muOS handhelds

### NeoRetro for muOS

Dark and Light theme pair for muOS (MustardOS) 2606.0 Andromeda with separate native layouts across five handheld resolutions (640x480 to 1280x720), horizontal Explore carousel, opaque in-game HUD overlays, and an optional Companion pack installed without SSH.

- [Landing & docs](https://websanya.github.io/muos-neoretro/)
- [GitHub repo](https://github.com/websanya/muos-neoretro)
- [llms.txt](https://websanya.github.io/muos-neoretro/llms.txt)

### muos-observer

Self-hosted playtime tracker for muOS Andromeda handhelds, written in Go with SQLite. Renders shareable 1080x1350 summary cards, syncs RetroAchievements, and measures overnight battery drain in sleep mode. Exports to Prometheus, Grafana, Zabbix, and Loki without microSD writes.

- [Landing & docs](https://websanya.github.io/muos-observer/)
- [GitHub repo](https://github.com/websanya/muos-observer)
- [llms.txt](https://websanya.github.io/muos-observer/llms.txt)

### muos-theme-lint

Static validator and PlutoSVG glyph compatibility linter for muOS themes. Ships as a Python CLI and a GitHub Action with no runtime dependencies.

- [GitHub repo](https://github.com/websanya/muos-theme-lint)

### muos-device-lab

Dependency-free remote E2E QA harness on Python 3.12+ for muOS handhelds over SSH. Drives input via evemu-event and captures screens via screen.sh. Verified on Anbernic RG40XX H.

- [GitHub repo](https://github.com/websanya/muos-device-lab)

## macOS and system tools

### throne-sentinel

Fail-closed PF firewall guard for macOS that blocks network traffic on failure, with a menu-bar controller, localhost Battle-Card UI, CLI, and SHA-256 verified release updater for Throne headless. Written in Rust, no Electron.

- [Landing & docs](https://websanya.github.io/throne-sentinel/)
- [GitHub repo](https://github.com/websanya/throne-sentinel)
- [llms.txt](https://websanya.github.io/throne-sentinel/llms.txt)

### homebrew-tap

Homebrew tap for my tools. For now it ships only throne-sentinel (brew install websanya/tap/throne-sentinel).

- [GitHub repo](https://github.com/websanya/homebrew-tap)

### backup-proof

Zero-dependency Python 3.12+ CLI that verifies Restic snapshot freshness, checks required files inside the latest snapshot, and flags local config drift. Outputs JSON, Prometheus textfile metrics, and no-redirect Healthchecks pings.

- [Landing & docs](https://websanya.github.io/backup-proof/)
- [GitHub repo](https://github.com/websanya/backup-proof)
- [llms.txt](https://websanya.github.io/backup-proof/llms.txt)

### fleet-vpn-telemetry

Zero-dependency Python 3.12+ collector normalizing per-client VPN telemetry across WireGuard, AmneziaWG, Xray/VLESS, and TrustTunnel with direct/relay path separation, JSON, Zabbix LLD, and Prometheus textfile outputs.

- [Landing & docs](https://websanya.github.io/fleet-vpn-telemetry/)
- [GitHub repo](https://github.com/websanya/fleet-vpn-telemetry)
- [llms.txt](https://websanya.github.io/fleet-vpn-telemetry/llms.txt)

### grafana-dashboard-linter

Zero-dependency Python 3.12+ static linter, GitHub Action, and pre-commit hook for Grafana dashboard JSON files. Catches broken /d/<uid> links, gridPos overlaps, datasource issues, Light/Dark contrast hazards, and opt-in 390px mobile rules with SARIF 2.1.0 output.

- [Landing & docs](https://websanya.github.io/grafana-dashboard-linter/)
- [GitHub repo](https://github.com/websanya/grafana-dashboard-linter)
- [llms.txt](https://websanya.github.io/grafana-dashboard-linter/llms.txt)

## AI agents and bots

### drawio-diagrams

Agent skill for editable .drawio diagrams: C4 architecture, UML sequence, ER from SQL DDL, DFD, workflows, and slides. Non-crossing orthogonal routing, WCAG 1.4.11 contrast checks, native Electron XML, --export-only edit preservation, and a macOS Launch Services crash fix. Included in Agentic Awesome Skills.

- [Landing & docs](https://websanya.github.io/drawio-diagrams/)
- [GitHub repo](https://github.com/websanya/drawio-diagrams)
- [llms.txt](https://websanya.github.io/drawio-diagrams/llms.txt)

### slovobot-pro

Telegram group bot written in Rust on PostgreSQL 19. 45 commands across seven modules covering analytics, reputation, quote stickers rendered on CPU, daily awards, challenges, and privacy controls.

- [Landing & docs](https://websanya.github.io/slovobot-pro/)
- [GitHub repo](https://github.com/websanya/slovobot-pro)
- [llms.txt](https://websanya.github.io/slovobot-pro/llms.txt)

### Ironscribe

Self-hosted AI Dungeon Master bot in Rust for async D&D 5e games in Telegram chats. Deterministic CSPRNG dice, clear turn windows with /pause and /resume, SQLite or PostgreSQL 19 storage, Foundry and D&D Beyond JSON import, and 2D PNG battlemaps.

- [Landing & docs](https://websanya.github.io/ironscribe/)
- [GitHub repo](https://github.com/websanya/ironscribe)
- [llms.txt](https://websanya.github.io/ironscribe/llms.txt)

### station-suite

Rust workspace for custom smart speakers: a hardware LED and telemetry daemon for Yandex Station Midi and Lite 2 with ambient weather and European AQI cycling, plus a 10-tool companion MCP server with RSS digests, Open-Meteo forecasts, and an optional two-way Telegram pager.

- [Landing & docs](https://websanya.github.io/station-suite/)
- [GitHub repo](https://github.com/websanya/station-suite)
- [llms.txt](https://websanya.github.io/station-suite/llms.txt)

### tg-mtproto-rss

Read-only Telegram MTProto-to-RSS 2.0 bridge written in Rust on grammers. Serves public and private channels over loopback HTTP with an encrypted session file, per-channel TTL cache, and Prometheus metrics.

- [Landing & docs](https://websanya.github.io/tg-mtproto-rss/)
- [GitHub repo](https://github.com/websanya/tg-mtproto-rss)
- [llms.txt](https://websanya.github.io/tg-mtproto-rss/llms.txt)

### amcast

Headless Apple Music HTTP/Icecast MP3 stream and language-agnostic REST/SSE bridge written in Rust. Drives official MusicKit JS v3 inside headless Chrome via CDP with semantic refs, fail-closed Bearer auth, and Prometheus metrics.

- [Landing & docs](https://websanya.github.io/amcast/)
- [GitHub repo](https://github.com/websanya/amcast)
- [llms.txt](https://websanya.github.io/amcast/llms.txt)
