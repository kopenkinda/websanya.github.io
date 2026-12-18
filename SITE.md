# websanya.github.io

Статический каталог открытых проектов. Английская страница находится в `site/index.html`, русская в `site/ru/index.html`. Страницы и поисковые файлы собирает `scripts/build-site.py`.

Каждый проект показан цветной плашкой с иконкой и скриншотом. Скриншоты подстраиваются под выбранную тему; изображение NeoRetro остается общим, поскольку показывает обе темы. Без JavaScript страница открывается в темной теме.

Иконки лежат в `scripts/icons`: Phosphor в начертании bold, знаки GitHub и Telegram из Simple Icons. Цвет плашки задается классом `.slab-<slug>` в `site/styles.css`.

Соответствие изображений и подписей хранится в `scripts/media.py`. Скрипт `scripts/build-reels.py` собирает ролики и постеры (сейчас ролик на странице не показывается) из файлов `site/assets/cards`; для сборки нужны Pillow, FFmpeg и Arial или DejaVu Sans. Исходная светлая схема throne-sentinel лежит в `site/assets/cards/sources`.
