from html import escape as e
from editorial import MEDIA, photo
from voyager import FRAMES

SECTIONS = (
    ('index.html#planets', 'Планеты'), ('events/index.html', 'События'),
    ('deep/index.html', 'Горизонты'), ('library/index.html', 'Библиотека'),
    ('gallery/index.html', 'Фототека'),
)
TOOLS = (('orbits/index.html', 'Карта орбит'), ('lab/index.html', 'Лаборатория'),
         ('guide/index.html', 'Словарь'), ('quiz/index.html', 'Викторина'))


def header(prefix, brand, current):
    def link(path, label):
        active = current == path.split('/')[0]
        aria = ' aria-current="location"' if active else ''
        return f'<a href="{prefix}{path}"{aria}>{label}</a>'
    primary = ''.join(link(*item) for item in SECTIONS)
    tools = ''.join(link(*item) for item in TOOLS)
    return f'''<header class="header atlas-header" id="top"><div class="wrap bar">{brand(prefix)}
<nav class="atlas-nav" aria-label="Разделы атласа">{primary}</nav>
<div class="atlas-actions"><details class="tool-menu"><summary>Инструменты <span aria-hidden="true">▾</span></summary><nav aria-label="Инструменты">{tools}</nav></details><button type="button" class="header-cta search-trigger" data-search><b aria-hidden="true">⌕</b><span>Поиск</span></button></div>
</div></header>'''


def footer(prefix, brand):
    return f'''<footer class="atlas-footer"><div class="wrap footer-inner">{brand(prefix)}<span class="card-code">АТЛАС / ВЫПУСК 06</span><nav aria-label="Быстрые ссылки"><a href="{prefix}gallery/index.html">Фототека</a><a href="{prefix}lab/index.html">Лаборатория</a><a href="#top">К началу ↑</a></nav></div></footer>'''


def frames(planets, events, deep, library):
    locations = {row[0]: (directory, group) for rows, directory, group in (
        (planets, 'planets', 'Миры'), (events, 'events', 'Миссии'),
        (deep[:2], 'deep', 'Миры'), (deep[2:], 'deep', 'Далёкий космос')) for row in rows}
    locations.update({row[0]: ('library', {'Миры':'Миры', 'Небо':'Далёкий космос', 'Полёты':'Миссии'}[row[2]]) for row in library})
    data = []
    seen = set()
    priority = ('jupiter','orion','apollo-11','voyager-1','enceladus','andromeda')
    for slug in (*priority, *(key for key in MEDIA if key not in priority)):
        filename, title, caption, ident, credit, w, h = photo(slug)
        if filename in seen:
            continue
        seen.add(filename)
        directory, group = locations[slug]
        data.append((filename, title, caption, credit, w, h, f'https://images.nasa.gov/details/{ident}', f'{directory}/{slug}.html#archive-frame', group))
    for slug, filename, w, h, ident, mission, title, caption in FRAMES:
        if filename in seen:
            continue
        seen.add(filename)
        data.append((filename, title, caption, f'NASA / JPL · {mission}', w, h, f'https://photojournal.jpl.nasa.gov/catalog/{ident}', 'events/voyager-1.html#voyager-gallery', 'Миры'))
    return data


def gallery(layout, write, photos):
    cards=[]
    for i,(filename,title,caption,credit,w,h,source,chapter,group) in enumerate(photos,1):
        cards.append(f'''<article class="frame-card" id="frame-{e(filename)}" data-shelf="{group}"><a class="frame-image" href="../assets/photos/{filename}" data-frame aria-label="Увеличить: {e(title)}"><img src="../assets/photos/{filename}" alt="{e(title)}" width="{w}" height="{h}" loading="lazy" decoding="async"></a><div class="frame-copy"><p class="section-index"><span>{i:02d}</span> / {group.upper()}</p><h2>{e(title)}</h2><p data-card-caption>{e(caption)}</p><p class="frame-credit" data-card-credit>{e(credit)}</p><div class="frame-links"><a href="../{chapter}" data-card-chapter>Читать главу ↗</a><a href="{e(source)}" data-card-source>Источник ↗</a></div></div></article>''')
    filters=''.join(f'<button type="button" data-shelf-filter="{group}" aria-pressed="{str(i==0).lower()}">{group}</button>' for i,group in enumerate(('Все','Миры','Миссии','Далёкий космос')))
    content=f'''<section class="chapter-hero atlas-gallery-lead"><div class="wrap"><p class="section-index"><span>{len(photos):02d}</span> / КАДРОВ И МОЗАИК</p><h1>Фототека<span class="period">.</span></h1><p class="chapter-intro">От лунной пыли под ногами Олдрина до облаков в туманности Ориона. У каждого кадра есть пояснение, связанная глава и ссылка на архив.</p></div></section>
<section class="section" aria-labelledby="frames-title"><div class="wrap"><div class="section-head"><div><p class="section-index">КОЛЛЕКЦИЯ / 01</p><h2 id="frames-title">Смотрите ближе<span class="period">.</span></h2></div><div class="filters" role="group" aria-label="Тема снимков">{filters}</div></div><p id="shelf-status" role="status">Показано: {len(photos)} из {len(photos)}</p><div class="frame-grid">{''.join(cards)}</div></div></section>
<dialog class="frame-dialog" id="frame-viewer" aria-labelledby="frame-title"><div class="frame-toolbar"><p class="section-index">ФОТОТЕКА / ПРОСМОТР</p><form method="dialog"><button type="submit" class="header-cta">Закрыть ×</button></form></div><img alt=""><div class="frame-context"><h2 id="frame-title"></h2><p data-frame-caption></p><p class="frame-credit" data-frame-credit></p><nav class="frame-context-links" aria-label="Подробнее о кадре"><a class="text-link" data-frame-chapter>Читать главу</a><a class="text-link" data-frame-source>Открыть источник</a></nav></div><div class="frame-details"><a class="text-link" data-file download>Скачать кадр</a><button type="button" data-copy-link>Скопировать ссылку</button><label data-share-fallback hidden>Ссылка на кадр <input type="url" readonly></label><p role="status" data-share-status></p></div><div class="frame-toolbar"><button type="button" data-prev>← Предыдущий</button><span data-position></span><button type="button" data-next>Следующий →</button></div></dialog><script defer src="../gallery.js"></script>'''
    write('gallery/index.html',layout('Фототека','Снимки и мозаики NASA с пояснениями и ссылками на архив.',content,'../','#a9d9ff',current='gallery'))


def route_index():
    routes = (
        ('jupiter', 'Почему годы на планетах разные?',
         'Год — это один оборот вокруг Солнца. Чем дальше планета, тем длиннее её путь и тем медленнее она движется по орбите.', (
             ('#planets', 'Познакомиться с планетами'),
             ('orbits/index.html', 'Проследить за орбитами'))),
        ('voyager-1', 'Как далеко улетел «Вояджер»?',
         'На снимке 1990 года Земля — крошечная точка в солнечном луче. «Вояджер-1» сделал этот кадр примерно с 6 млрд километров.', (
             ('events/voyager-1.html', 'Проследить путь аппарата'),
             ('lab/index.html#signal', 'Измерить задержку радиосигнала'))),
        ('orion', 'Что свет рассказывает о Вселенной?',
         'В Орионе свет выдаёт звёзды, которые скрывает пыль. У чёрной дыры M87* свет идёт не изнутри: мы видим излучение горячего вещества вокруг неё.', (
             ('deep/orion.html', 'Заглянуть в туманность Ориона'),
             ('deep/m87.html', 'Разобрать снимок M87*'))),
    )
    entries = []
    for slug, question, description, stops in routes:
        filename, _, _, ident, _, width, height = photo(slug)
        steps = ''.join(f'<li><a href="{e(url)}">{e(label)}</a></li>' for url, label in stops)
        entries.append(f'''<article class="route-entry">
<figure class="route-plate"><a href="gallery/index.html#frame-{e(filename)}" aria-label="Снимок в фототеке: {e(ident)}"><img src="assets/photos/{e(filename)}" width="{width}" height="{height}" alt="" loading="lazy" decoding="async"></a><figcaption>Архив NASA / {e(ident)}</figcaption></figure>
<div class="route-story"><h3>{e(question)}</h3><p>{e(description)}</p></div><ol class="route-stops" aria-label="Остановки маршрута">{steps}</ol>
</article>''')
    return f'''<section class="route-index" id="route-index" aria-labelledby="route-index-title"><div class="wrap">
<header class="route-heading"><h2 id="route-index-title">Три маршрута по космосу</h2><div><p>Выберите вопрос, чтобы быстро познакомиться с темой. Для более долгого путешествия есть задания и карта остановок.</p><a class="cover-link" href="expeditions/index.html">Открыть экспедиции</a></div></header>
{''.join(entries)}</div></section>'''


def home(layout, write, planet_cards, event_cards, library, photos):
    teasers = (
        ('orbits/index.html','01 / СИМУЛЯТОР','Механика неба','Прокрутите земной год и сравните ритм восьми планет.','orbits-map.svg','#a4d6e9'),
        ('deep/index.html','02 / ГОРИЗОНТЫ','За пределами планет','От обратной стороны Луны до кольца вокруг M87*.','andromeda.svg','#c0b1ff'),
        ('lab/index.html','03 / ПРАКТИКУМ','Космос в цифрах','Сравните диаметры миров и измерьте задержку радиосвязи.','library-ganymede.svg','#a9dac6'),
    )
    lab_anchor = 'id="lab-preview" '
    tiles=''.join(f'<a {lab_anchor if url.startswith("lab/") else ""}class="route-tile" href="{url}" style="--chapter:{color}"><img src="assets/{image}" alt="" loading="lazy"><span class="card-code">{code}</span><strong>{title} <span aria-hidden="true">↗</span></strong><span>{desc}</span></a>' for url,code,title,desc,image,color in teasers)
    featured=''.join(f'<a class="dispatch" href="library/{slug}.html"><span class="card-code">{shelf.upper()}</span><strong>{name} <span aria-hidden="true">↗</span></strong><span>{deck}</span></a>' for slug,name,shelf,_,deck,*_ in library[-4:])
    orion_image, orion_title, _, orion_id, orion_credit, orion_w, orion_h = photo('orion')
    body=f'''<section class="hero observatory-hero" aria-labelledby="hero-title"><div class="sky" aria-hidden="true"></div><div class="wrap observatory-grid">
<div class="hero-copy"><h1 id="hero-title">Атлас<br>космоса</h1><p class="intro">От поверхности Меркурия до горизонта чёрной дыры. Изучайте планеты, запускайте орбиты и смотрите архивные снимки.</p><div class="cover-actions"><a class="button" href="#planets">Исследовать планеты</a><a class="cover-link" href="gallery/index.html">Открыть фототеку</a></div></div>
<figure class="cover-scope"><div class="hero-art"><img src="assets/black-hole-cover.webp" srcset="assets/black-hole-cover-small.webp 768w, assets/black-hole-cover.webp 1440w" sizes="(max-width: 760px) 100vw, (max-width: 1450px) 65vw, 950px" alt="Светящийся газ образует яркую дугу над тенью чёрной дыры и более тонкую дугу под ней" width="1440" height="960" fetchpriority="high"></div><figcaption><a href="deep/m87.html">Чёрные дыры: M87*</a><span>Иллюстрация, не снимок M87*</span></figcaption></figure>
</div></section>
<section class="section catalogue" id="planets" aria-labelledby="planet-title"><div class="wrap"><p class="section-index"><span>01</span> / КАТАЛОГ</p><div class="section-head"><div><h2 id="planet-title">Солнечная система</h2><p>Восемь планет в порядке удаления от Солнца.</p></div><div class="filters" role="group" aria-label="Тип планет"><button type="button" aria-pressed="true" data-filter="all">Все</button><button type="button" aria-pressed="false" data-filter="rock">Каменистые</button><button type="button" aria-pressed="false" data-filter="giant">Гиганты</button></div></div><p id="count" class="sr-only" role="status"></p><div class="planet-grid" id="planet-grid">{planet_cards}</div></div></section>
<section class="section showcase" id="explore" aria-labelledby="explore-title"><div class="wrap"><p class="section-index"><span>02</span> / МАРШРУТЫ</p><div class="section-head"><div><h2 id="explore-title">Отсюда — дальше<span class="period">.</span></h2><p>Выберите следующую остановку.</p></div></div><div class="route-grid">{tiles}</div></div></section>
<section class="section" id="missions" aria-labelledby="mission-title"><div class="wrap"><p class="section-index"><span>03</span> / АРХИВ СОБЫТИЙ</p><div class="section-head"><div><h2 id="mission-title">Следы человечества<span class="period">.</span></h2><p>Как мы отправили аппараты к другим мирам и научились смотреть глубже во Вселенную.</p></div><a class="button" href="events/index.html">Все события ↗</a></div><div class="event-grid">{event_cards}</div></div></section>
<section class="atlas-exhibit" aria-labelledby="exhibit-title"><div class="wrap exhibit-inner"><figure><img src="assets/photos/{orion_image}" alt="{e(orion_title)}" width="{orion_w}" height="{orion_h}" loading="lazy" decoding="async"><figcaption>{e(orion_credit)} · {e(orion_id)}</figcaption></figure><div><p class="section-index"><span>✦</span> / КАДР ИЗ АРХИВА</p><h2 id="exhibit-title">Где рождаются звёзды<span class="period">.</span></h2><p>Туманность Ориона — не просто облако газа. Внутри него формируются звёзды и диски, из которых могут вырасти планеты.</p><div class="cover-actions"><a class="button" href="gallery/index.html">Смотреть фототеку ↗</a><a class="text-link" href="deep/orion.html#archive-frame">Об этом кадре ↗</a></div></div></div></section>
<section class="section atlas-dispatches" id="library-preview"><div class="wrap"><p class="section-index"><span>04</span> / НОВЫЙ ВЫПУСК</p><div class="section-head"><div><h2>Из библиотеки<span class="period">.</span></h2><p>Новые главы о планетах, телескопах и том, как получены научные данные.</p></div><a class="button" href="library/index.html">Все статьи ↗</a></div><div class="dispatch-grid">{featured}</div></div></section>
<section class="section about" id="about" aria-labelledby="about-title"><div class="wrap about-inner"><div><p class="section-index"><span>05</span> / ОБ АТЛАСЕ</p><h2 id="about-title">Повод поднять голову<span class="period">.</span></h2></div><div><p>Читайте главы в любом порядке. Если встретится непонятный термин, загляните в словарь. А когда захочется проверить себя — пройдите короткую викторину.</p><div class="cover-actions" id="guide-preview"><a class="text-link" href="guide/index.html">Словарь ↗</a><a class="text-link" href="quiz/index.html">Викторина ↗</a></div><p class="note">Иллюстрации условные, размеры и орбиты не в масштабе. Источники данных указаны в главах.</p></div></div></section>'''
    write('index.html',layout('Главная','Атлас космоса: планеты, архивные снимки, миссии и интерактивные инструменты.',body,'./','#b3c7ff',current='home'))
