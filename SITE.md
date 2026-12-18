# websanya.github.io

Статический каталог открытых проектов. Английская страница находится в `site/index.html`, русская в `site/ru/index.html`. Страницы и поисковые файлы собирает `scripts/build-site.py`.

Каждый проект показан цветной плашкой с иконкой и скриншотом. Скриншоты подстраиваются под выбранную тему; изображение NeoRetro остается общим, поскольку показывает обе темы. Без JavaScript страница открывается в темной теме.

Иконки лежат в `scripts/icons`: Phosphor в начертании bold, знаки GitHub и Telegram из Simple Icons. Цвет плашки задается классом `.slab-<slug>` в `site/styles.css`.

Соответствие изображений хранится в `scripts/media.py`. Исходная светлая схема throne-sentinel лежит в `site/assets/cards/sources`. Шрифты Sofia Sans и Sofia Sans Extra Condensed хостятся локально в `site/assets/fonts/` и подключаются через `site/fonts.css` (`font-display: swap` + preload).
