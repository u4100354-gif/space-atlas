# Атлас космоса

Откройте `index.html` в Safari. Для просмотра не нужны сервер, учётная запись или сторонние библиотеки.

## Пересборка

```sh
python3 -B tools/build.py
python3 -B tools/check.py
```

Главная, общая навигация и фототека собираются из `tools/observatory.py`. Фототека использует уже сохранённые архивные кадры: подписи и источники берутся из тех же данных, что и в статьях. Стили выпуска — в `observatory.css`.

Редакционные данные хранятся в `tools/`. При сборке обновляются страницы, векторные иллюстрации, SQLite-каталог и его клиентский экспорт `catalog.js`. На сайте поиск не требует доступа к базе или серверу.

## Обложка и иллюстрации

SVG для планет, миссий, дальних объектов и библиотеки обновляются при обычной сборке. Архивные фотографии не перегенерируются.

Обложка чёрной дыры — иллюстрация, не снимок M87*: тонкий диск вокруг невращающейся чёрной дыры, с упрощённым излучением. `tools/trace_black_hole.c` вычисляет траектории света и яркость; Blender 5.3 применяет экспозицию, тоновую кривую и оптическое свечение. В `assets/black-hole.blend` сохранён композитор с упакованным HDR-рендером. Для просмотра сайта Blender не нужен.

Чтобы пересобрать обложку из исходников (нужны компилятор C, Blender 5.3 и `cwebp`):

```sh
work=$(mktemp -d)
cc -O3 tools/trace_black_hole.c -lm -o "$work/trace"
"$work/trace" "$work/rays.rgba"
/Applications/Blender.app/Contents/MacOS/Blender -b --python-exit-code 1 -P tools/render_black_hole.py -- "$work/rays.rgba" "$work/cover.png" "$work/black-hole.blend"
cwebp -q 87 "$work/cover.png" -o assets/black-hole-cover.webp
cwebp -resize 768 0 -q 84 "$work/cover.png" -o assets/black-hole-cover-small.webp
cp "$work/black-hole.blend" assets/black-hole.blend
```

## GitHub Pages

В **Settings → Pages → Build and deployment** выберите **Deploy from a branch**, ветку `main` и папку `/ (root)`. Готовые страницы хранятся в репозитории: после редактирования материалов выполните пересборку и добавьте обновлённые файлы в коммит. GitHub Pages публикует изменения после отправки в `main`.
