# Делаю инструменты для консолей на muOS, macOS и серверов и ИИ-агентов и ботов. Все исходники на GitHub.

> Небольшие самодостаточные инструменты, которые я делаю для своих портативных консолей, серверов и рабочих задач. Все исходники открыты на GitHub, без облачных аккаунтов и трекеров.

- [Каноническая страница](https://websanya.github.io/ru/)
- [Корневой llms.txt](https://websanya.github.io/llms.txt)
- Автор Александр Гончаров (`websanya`), сайт [websanya.ru](https://websanya.ru/)

## Консоли на muOS

### NeoRetro для muOS

Темная и светлая темы для muOS (MustardOS) 2606.0 Andromeda с отдельной версткой под пять нативных разрешений экрана (от 640x480 до 1280x720), каруселью Explore, непрозрачными HUD-оверлеями и пакетом Companion, который ставится без SSH.

- [Сайт и описание](https://websanya.github.io/muos-neoretro/ru/)
- [Репозиторий GitHub](https://github.com/websanya/muos-neoretro)
- [llms.txt](https://websanya.github.io/muos-neoretro/llms.txt)

### muos-observer

Трекер игрового времени для своего сервера и консолей на muOS Andromeda, на Go и SQLite. Рендерит карточки 1080x1350, синхронизирует RetroAchievements, замеряет разряд батареи за ночь в режиме сна. Экспорт в Prometheus, Grafana, Zabbix и Loki без записи на microSD.

- [Сайт и описание](https://websanya.github.io/muos-observer/ru/)
- [Репозиторий GitHub](https://github.com/websanya/muos-observer)
- [llms.txt](https://websanya.github.io/muos-observer/llms.txt)

### muos-theme-lint

Статический валидатор тем muOS и линтер совместимости глифов PlutoSVG. Python CLI и GitHub Action без зависимостей в рантайме.

- [Репозиторий GitHub](https://github.com/websanya/muos-theme-lint)

### muos-device-lab

Стенд для удаленных E2E-тестов консолей на muOS по SSH, Python 3.12+, без зависимостей. Управляет вводом через evemu-event и снимает экран через screen.sh. Проверен на Anbernic RG40XX H.

- [Репозиторий GitHub](https://github.com/websanya/muos-device-lab)

## macOS и системные утилиты

### throne-sentinel

Утилита для macOS, которая блокирует сетевой трафик через PF при сбое (fail-closed). Контроллер в строке меню, интерфейс Battle-Card на localhost, CLI и апдейтер с проверкой SHA-256 для Throne headless. Написан на Rust без Electron.

- [Сайт и описание](https://websanya.github.io/throne-sentinel/ru/)
- [Репозиторий GitHub](https://github.com/websanya/throne-sentinel)
- [llms.txt](https://websanya.github.io/throne-sentinel/llms.txt)

### homebrew-tap

Homebrew-tap с моими утилитами. Пока в нем только throne-sentinel (brew install websanya/tap/throne-sentinel).

- [Репозиторий GitHub](https://github.com/websanya/homebrew-tap)

### backup-proof

Python 3.12+ CLI без сторонних зависимостей для проверки свежести снимков Restic, наличия обязательных файлов внутри снимка и дрейфа локальных конфигов. Отдает JSON, метрики Prometheus textfile и пинги Healthchecks без редиректов.

- [Сайт и описание](https://websanya.github.io/backup-proof/ru/)
- [Репозиторий GitHub](https://github.com/websanya/backup-proof)
- [llms.txt](https://websanya.github.io/backup-proof/llms.txt)

### fleet-vpn-telemetry

Python 3.12+ сборщик без сторонних зависимостей для единой поклиентской телеметрии WireGuard, AmneziaWG, Xray/VLESS и TrustTunnel с разделением direct/relay, JSON, Zabbix LLD и Prometheus textfile.

- [Сайт и описание](https://websanya.github.io/fleet-vpn-telemetry/ru/)
- [Репозиторий GitHub](https://github.com/websanya/fleet-vpn-telemetry)
- [llms.txt](https://websanya.github.io/fleet-vpn-telemetry/llms.txt)

### grafana-dashboard-linter

Статический линтер JSON-дашбордов Grafana на Python 3.12+ без зависимостей: CLI, GitHub Action и pre-commit хук. Проверяет битые ссылки /d/<uid>, перекрытия gridPos, датасорсы, контраст Light/Dark и опциональные мобильные правила 390px с выводом в SARIF 2.1.0.

- [Сайт и описание](https://websanya.github.io/grafana-dashboard-linter/ru/)
- [Репозиторий GitHub](https://github.com/websanya/grafana-dashboard-linter)
- [llms.txt](https://websanya.github.io/grafana-dashboard-linter/llms.txt)

## ИИ-агенты и боты

### drawio-diagrams

Навык для ИИ-агентов по сборке редактируемых .drawio-диаграмм: C4-архитектура, UML sequence, ER из SQL DDL, DFD, workflow и слайды. Непересекающаяся трассировка, проверка контраста WCAG 1.4.11, нативный Electron XML, --export-only и обход падения Launch Services на macOS. Включен в каталог Agentic Awesome Skills.

- [Сайт и описание](https://websanya.github.io/drawio-diagrams/ru/)
- [Репозиторий GitHub](https://github.com/websanya/drawio-diagrams)
- [llms.txt](https://websanya.github.io/drawio-diagrams/llms.txt)

### slovobot-pro

Групповой Telegram-бот на Rust и PostgreSQL 19, 45 команд в семи модулях. Аналитика, репутация, стикеры-цитаты, которые рендерятся на CPU, ежедневные награды, испытания и управление приватностью.

- [Сайт и описание](https://websanya.github.io/slovobot-pro/ru/)
- [Репозиторий GitHub](https://github.com/websanya/slovobot-pro)
- [llms.txt](https://websanya.github.io/slovobot-pro/llms.txt)

### Ironscribe

Открытый ИИ-мастер на Rust для асинхронных партий D&D 5e в группах Telegram. Честные кубы CSPRNG, окна хода с паузой и догонялкой, SQLite или PostgreSQL 19, импорт листов из Foundry и D&D Beyond и 2D-карты боя в PNG.

- [Сайт и описание](https://websanya.github.io/ironscribe/ru/)
- [Репозиторий GitHub](https://github.com/websanya/ironscribe)
- [llms.txt](https://websanya.github.io/ironscribe/llms.txt)

### station-suite

Набор Rust-сервисов для кастомных умных колонок: аппаратный демон LED-панели и телеметрии для Яндекс Станции Миди и Лайт 2 с циклом погоды и индекса AQI, плюс MCP-сервер на 10 инструментов с дайджестами RSS, прогнозом Open-Meteo и опциональным Telegram-пейджером.

- [Сайт и описание](https://websanya.github.io/station-suite/ru/)
- [Репозиторий GitHub](https://github.com/websanya/station-suite)
- [llms.txt](https://websanya.github.io/station-suite/llms.txt)

### tg-mtproto-rss

Read-only мост из Telegram MTProto в RSS 2.0 на Rust и grammers. Отдает публичные и приватные каналы по локальному HTTP с зашифрованным файлом сессии, кэшем с TTL на канал и метриками Prometheus.

- [Сайт и описание](https://websanya.github.io/tg-mtproto-rss/ru/)
- [Репозиторий GitHub](https://github.com/websanya/tg-mtproto-rss)
- [llms.txt](https://websanya.github.io/tg-mtproto-rss/llms.txt)

### amcast

Headless-мост Apple Music в HTTP/Icecast MP3-поток и REST/SSE API на Rust. Управляет официальным MusicKit JS v3 в headless Chrome через CDP, поддерживает semantic refs, fail-closed Bearer-авторизацию и метрики Prometheus.

- [Сайт и описание](https://websanya.github.io/amcast/ru/)
- [Репозиторий GitHub](https://github.com/websanya/amcast)
- [llms.txt](https://websanya.github.io/amcast/llms.txt)
