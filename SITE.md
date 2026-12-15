# websanya.github.io

Статический каталог открытых проектов. Английская страница находится в `site/index.html`, русская в `site/ru/index.html`. Страницы и поисковые файлы собирает `scripts/build-site.py`.

Карточки и видеовитрина подстраиваются под выбранную тему. Изображение NeoRetro остается общим, поскольку показывает обе темы. Без JavaScript вместо видео отображается постер системной темы.

Соответствие изображений и подписей хранится в `scripts/media.py`. Скрипт `scripts/build-reels.py` собирает ролики и постеры из файлов `site/assets/cards`; для сборки нужны Pillow, FFmpeg и Arial или DejaVu Sans. Исходная светлая схема throne-sentinel лежит в `site/assets/cards/sources`.
