from html import escape
from editorial import photo

# Stable route and stop IDs are used by deep links and local progress.
ROUTES = (
    ('solar', 'От Земли к ледяным мирам', 'Солнечная система', 'jupiter',
     'Пройдите путь от привычного земного года до льдов Европы. Сравните движение планет, рассмотрите атмосферу Юпитера и разберитесь, как ищут воду там, где её не видно.', (
         ('years', 'Два разных года', 'Земля и Марс — соседи, но на один оборот Марс тратит почти вдвое больше времени. На карте орбит запустите движение и сравните, какую часть пути проходит каждая планета за одинаковое время.', 'orbits/index.html', 'Открыть карту орбит'),
         ('storm', 'Шторм больше Земли', 'На снимке «Юноны» найдите Красное Пятно. Проследите взглядом, как облачные полосы огибают вихрь. Цвет обработан: по нему одному нельзя узнать скорость ветра.', 'gallery/index.html#frame-jupiter.jpg', 'Рассмотреть снимок Юпитера'),
         ('ice', 'Океан, которого не видно', 'На поверхности Европы видны трещины, а самого океана на снимках нет. Найдите в главе, какие измерения указывают на электропроводный слой подо льдом.', 'deep/europa-moon.html', 'Прочитать о Европе'),
     ), 'Что можно увидеть на снимке, а что приходится выводить из других измерений?', 'На снимке видны трещины и детали поверхности. Признаки солёного океана подо льдом дают измерения магнитного поля.'),
    ('voyager', 'Путь «Вояджера»', 'История полёта', 'voyager-1',
     'Проследите, как зонд ушёл от планет, обернулся к Земле и продолжил полёт. Главная мера расстояния здесь — время, которое идёт сигнал.', (
         ('turn', 'Поворот у Сатурна', '«Вояджер-1» сблизился с Титаном, а затем ушёл из плоскости орбит планет. Найдите в главе, почему после этого пролёта маршрут уже не мог повторить путь «Вояджера-2».', 'events/voyager-1.html', 'Открыть историю полёта'),
         ('point', 'Найти Землю', 'Откройте «Бледную голубую точку». Ищите крошечную светлую точку внутри яркой полосы чуть правее центра. Сама полоса — рассеянный солнечный свет в оптике.', 'gallery/index.html#frame-voyager-1.jpg', 'Рассмотреть снимок Земли'),
         ('signal', 'Дождаться ответа', 'Введите в лаборатории 6 000 000 000 км — примерно столько отделяло зонд от Земли во время снимка. Сравните время пути сигнала в одну сторону с временем ожидания ответа.', 'lab/index.html#signal', 'Рассчитать задержку'),
     ), 'Сколько ждать ответа с расстояния 6 млрд км, если зонд отвечает сразу?', 'Около 11 часов 7 минут: свету нужно примерно 5 часов 34 минуты в одну сторону. Время обработки команды здесь не учитывается.'),
    ('light', 'Свет у края тьмы', 'Наблюдения', 'm87',
     'Один объект выглядит по-разному в разных диапазонах. Начните с туманности, сравните два масштаба галактики M87 и разберитесь, что именно видит телескоп.', (
         ('dust', 'Заглянуть за пыль', 'На составном снимке туманности Ориона объединены наблюдения «Хаббла» и «Спитцера». Прочитайте подпись и выясните, почему инфракрасные наблюдения помогают обнаружить звёзды, скрытые пылью.', 'gallery/index.html#frame-orion.jpg', 'Открыть снимок Ориона'),
         ('jet', 'Увидеть галактику целиком', 'На инфракрасном кадре M87 ищите струю, связанную с активным центром галактики. Этот снимок показывает галактику в крупном масштабе, а не тень чёрной дыры.', 'gallery/index.html#frame-m87.jpg', 'Открыть инфракрасный кадр'),
         ('shadow', 'Что лежит внутри кольца?', 'Сравните архивный кадр со снимком Event Horizon Telescope, описанным в главе. Найдите, почему яркое кольцо — не поверхность чёрной дыры, а излучение вещества вокруг неё.', 'deep/m87.html', 'Прочитать о снимке M87*'),
     ), 'Чем отличаются инфракрасный кадр M87 и изображение EHT?', 'Инфракрасный кадр показывает галактику и её струю. Радионаблюдения EHT различают яркое кольцо и тёмную область в непосредственной окрестности чёрной дыры.'),
)


def link(path, label):
    return f'<a href="{escape(path)}">{escape(label)}</a>'


def plate(slug):
    filename, title, _, ident, credit, width, height = photo(slug)
    return (f'<figure class="exp-plate"><img src="../assets/photos/{escape(filename)}" '
            f'alt="{escape(title)}" width="{width}" height="{height}">'
            f'<figcaption>{escape(credit)} / {escape(ident)}</figcaption></figure>')


def build_expeditions(layout, write):
    tiles = []
    for slug, title, label, image, intro, stops, question, answer in ROUTES:
        stop_ids = ' '.join(stop[0] for stop in stops)
        tiles.append(f'''<li class="exp-index-entry" data-exp-summary="{slug}" data-exp-stops="{stop_ids}">
{plate(image)}<div><p class="exp-label">{escape(label)}</p><h2>{link(f'{slug}.html',title)}</h2><p>{escape(intro)}</p><p class="exp-count" data-exp-count>{len(stops)} остановки</p></div></li>''')
        markers = ''.join(f'<li>{link(f"#{sid}", heading)}</li>' for sid, heading, *_ in stops)
        itinerary = []
        for step, (sid, heading, task, path, action) in enumerate(stops, 1):
            itinerary.append(f'''<li class="exp-stop" id="{sid}" data-exp-stop="{sid}">
<div><p class="exp-label">Остановка {step} из {len(stops)}</p><h2>{escape(heading)}</h2><p>{escape(task)}</p><p class="exp-actions">{link('../'+path,action)}</p>
<label data-exp-control hidden><input type="checkbox" data-exp-check> Остановка пройдена: {escape(heading)}</label></div></li>''')
        rest = ''.join(f'<li>{link(f"{other}.html",name)}</li>' for other,name,*_ in ROUTES if other != slug)
        body = f'''<div class="expedition" data-exp-route="{slug}"><section class="exp-masthead"><div class="wrap exp-lead"><div>
<p class="exp-back">{link('index.html','Все экспедиции')}</p><p class="exp-label">{escape(label)}</p><h1>{escape(title)}</h1><p class="exp-intro">{escape(intro)}</p></div>{plate(image)}</div></section>
<div class="wrap exp-sheet"><nav class="exp-map" aria-label="Карта остановок"><h2>Карта остановок</h2><ol>{markers}</ol><div data-exp-control hidden><label>Прогресс <progress data-exp-progress max="{len(stops)}" value="0"></progress></label><p data-exp-count role="status"></p><a data-exp-resume href="#{stops[0][0]}">К первой остановке</a></div></nav>
<div><ol class="exp-itinerary">{''.join(itinerary)}</ol><aside class="exp-reflection" id="reflection"><h2>Вопрос после маршрута</h2><p>{escape(question)}</p><details><summary>Сверить ответ</summary><p>{escape(answer)}</p></details></aside><nav class="exp-actions" aria-label="Другие экспедиции"><ul>{rest}</ul></nav></div></div></div>'''
        write(f'expeditions/{slug}.html', layout(title, intro, body, '../', '#c6e7e2', current='expeditions'))
    body = f'''<div class="expedition"><section class="exp-masthead"><div class="wrap exp-index-lead"><p class="exp-label">Полевой журнал атласа</p><h1>Экспедиции</h1><p class="exp-intro">Три маршрута с наблюдениями, снимками и заданиями. Отмечайте пройденные остановки: этот браузер запомнит, где вы остановились.</p></div></section>
<div class="wrap exp-index"><ul>{''.join(tiles)}</ul></div></div>'''
    write('expeditions/index.html', layout('Экспедиции', 'Три интерактивных маршрута по Атласу космоса.', body, '../', '#c6e7e2', current='expeditions'))
