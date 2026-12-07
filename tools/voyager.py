# -*- coding: utf-8 -*-
from html import escape as e

FRAMES = (
    ('saturn', 'voyager-saturn.jpg', 1280, 1097, 'PIA01482', '«Вояджер‑1» · ноябрь 1980', 'Монтаж: Сатурн, кольца и спутники', 'NASA собрала этот портрет из отдельных кадров. Взаимное расположение объектов на монтаже не стоит принимать за карту системы.'),
    ('uranus', 'uranus.jpg', 1280, 1280, 'PIA18182', '«Вояджер‑2» · январь 1986', 'Бледный диск Урана на тёмном фоне', 'Почти ровный цвет диска скрывает детали атмосферы. Другие наблюдения во время пролёта позволили изучить кольца и спутники Урана.'),
    ('neptune', 'neptune.jpg', 1280, 1278, 'PIA01492', '«Вояджер‑2» · август 1989', 'Нептун с Большим Тёмным Пятном и светлыми облаками', 'На кадре перед сближением заметен большой тёмный вихрь. Позднее «Хаббл» обнаруживал другие вихри: это меняющиеся структуры атмосферы, а не отметины на поверхности.'),
)
PLANETS = {'saturn': 'Сатурн', 'uranus': 'Уран', 'neptune': 'Нептун'}

def voyager_gallery():
    cards = []
    for slug, filename, w, h, ident, mission, alt, caption in FRAMES:
        path = f'../assets/photos/{filename}'
        name = PLANETS[slug]
        cards.append(f'''<article class="voyager-card"><figure><a class="photo-open" href="{path}" aria-label="Открыть кадр: {e(alt)}"><img src="{path}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(alt)}"></a><figcaption>NASA / JPL · {ident}</figcaption></figure><div class="voyager-card-body"><p class="section-index">{e(mission)}</p><h3>{name}</h3><p>{e(caption)}</p><div class="voyager-links"><a class="text-link" href="../planets/{slug}.html">О планете ↗</a><a class="text-link" href="https://photojournal.jpl.nasa.gov/catalog/{ident}">Источник NASA ↗</a></div></div></article>''')
    return f'''<section id="voyager-gallery" class="chapter-block voyager-gallery" aria-labelledby="voyager-gallery-title"><div class="wrap"><p class="section-index"><span>✦</span> / ФОТОАРХИВ</p><h2 id="voyager-gallery-title">Планеты глазами «Вояджеров»<span class="period">.</span></h2><p class="chapter-intro">Оба аппарата исследовали Юпитер и Сатурн. После встречи с Сатурном и Титаном «Вояджер‑1» ушёл из плоскости планетных орбит. До Урана и Нептуна добрался только «Вояджер‑2».</p><div class="voyager-grid">{''.join(cards)}</div><p class="voyager-further"><a class="text-link" href="../library/voyager-2.html">Читать дальше: маршрут «Вояджера‑2» ↗</a></p></div></section>'''
