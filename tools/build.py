# -*- coding: utf-8 -*-
from pathlib import Path
from html import escape as e
from chapters import PLANETS, EVENTS
from expansion import build_extra
from exhibit_art import mission_svg
from library_build import build_library
from library_data import LIBRARY
from lab_build import build_lab
from guide_build import build_guide, GUIDE
from fieldnotes import notes
from editorial import card_image, context_block, photo_block, photo, voyager_quote
from voyager import voyager_gallery
from deep_data import DEEP
from observatory import header, footer, frames, home, gallery
from planet_art import portrait

ROOT = Path(__file__).resolve().parents[1]
for directory in ('deep','orbits','data','library','lab','guide','quiz','gallery'):
    (ROOT / directory).mkdir(exist_ok=True)
def write(path, text):
    (ROOT / path).write_text(text, encoding='utf-8')

GRAVITY = [.38,.90,1,.38,2.53,1.07,.89,1.14]
for slug, *_ in EVENTS:
    write(f'assets/{slug}.svg', mission_svg(slug))

for slug, *_ in PLANETS:
    write(f'assets/{slug}.svg', portrait(slug))

def brand(prefix):
    return f'<a class="brand" href="{prefix}index.html" aria-label="Атлас космоса — на главную"><img src="{prefix}assets/mark.svg" alt="" width="36" height="36"><span>АТЛАС<span class="brand-sub">КОСМОСА</span></span></a>'

def layout(title, description, content, prefix, color, script=False, current=None):
    is_home = current == "home"
    return f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#0b0d12"><meta name="description" content="{e(description)}"><title>{e(title)} — Атлас космоса</title><link rel="icon" href="{prefix}assets/mark.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}site.css"><link rel="stylesheet" href="{prefix}chapters.css"><link rel="stylesheet" href="{prefix}experience.css"><link rel="stylesheet" href="{prefix}edition.css"><link rel="stylesheet" href="{prefix}observatory.css">{'<script defer src="../lab.js"></script>' if 'data-scale-lab' in content else ''}<script defer src="{prefix}catalog.js"></script><script defer src="{prefix}experience.js" data-root="{prefix}"></script>{f'<script defer src="{prefix}chapter.js"></script>' if script else ''}{f'<script defer src="{prefix}atlas.js"></script>' if is_home else ''}</head>
<body class="{'atlas-home' if is_home else 'archive-page'}" style="--chapter:{color}"><a class="skip" href="#main">К содержанию</a>
{header(prefix, brand, current)}
<main id="main">{content}</main>
{footer(prefix, brand)}</body></html>'''

def hero(kind, code, name, title, desc, slug, stats):
    trail= '<a href="../index.html#planets">Планеты</a>' if kind=='ПЛАНЕТА' else '<a href="index.html">События</a>'
    data=''.join(f'<div><dt>{label}</dt><dd>{value}</dd></div>' for value,label in stats)
    return f'''<section class="chapter-hero"><div class="wrap"><nav class="crumb" aria-label="Хлебные крошки"><a href="../index.html">Атлас</a><span>/</span>{trail}<span>/</span><span aria-current="page">{name}</span></nav>
<div class="chapter-lead"><div><p class="section-index"><span>{code}</span> / {kind}</p><h1>{name}<span class="period">.</span></h1><p class="chapter-deck">{title}</p><p class="chapter-intro">{desc}</p></div><figure class="chapter-image"><img src="../assets/{slug}.svg" alt=""><figcaption>СХЕМА / НЕ В МАСШТАБЕ</figcaption></figure></div>
<dl class="chapter-stats">{data}</dl></div></section>'''

def jump(items):
    return '<nav class="chapter-jump wrap" aria-label="На этой странице">'+''.join(f'<a href="#{target}">{label} <span aria-hidden="true">↓</span></a>' for target,label in items)+'</nav>'

def block(anchor, index, label, title, body):
    return f'<section id="{anchor}" class="chapter-block"><div class="wrap chapter-columns"><div><p class="section-index"><span>{index}</span> / {label}</p><h2>{title}<span class="period">.</span></h2></div><div>{body}</div></div></section>'

def onward(rows, i, index_href, index_name):
    back = f'<a href="{rows[i-1][0]}.html"><small>← ПРЕДЫДУЩАЯ ГЛАВА</small>{rows[i-1][1]}</a>' if i else f'<a href="{index_href}"><small>← КАТАЛОГ</small>{index_name}</a>'
    nxt = f'<a href="{rows[i+1][0]}.html"><small>СЛЕДУЮЩАЯ ГЛАВА →</small>{rows[i+1][1]}</a>' if i+1<len(rows) else f'<a href="{index_href}"><small>КАТАЛОГ →</small>{index_name}</a>'
    return f'<nav class="wrap onward" aria-label="Соседние главы">{back}{nxt}</nav>'

def detail(title, text, label=''):
    date = f'<span class="step-date">{label}</span>' if label else ""
    return f'<details class="chapter-detail"><summary>{date}<span>{title}</span><span class="expand" aria-hidden="true"></span></summary><p>{text}</p></details>'

def source(url):
    return f'<p class="chapter-source"><a href="{url}" target="_blank" rel="noopener noreferrer">Источник: NASA <span aria-hidden="true">↗</span></a></p>'

for i,(slug,name,eng,color,title,desc,stats,features,mission,report,question,answer) in enumerate(PLANETS):
    intro=hero('ПЛАНЕТА',f'{i+1:02d} / {eng}',name,title,desc,slug,stats)
    nav=jump([('portrait','Особенности'),('expedition','Исследования'),('gravity','Сравнить вес'),('field-notes','Полевые заметки'),('context','Контекст')]+([('archive-frame','Архивный кадр')] if photo(slug) else []))
    features_html=''.join(f'<article class="feature"><span>{j:02d}</span><div><h3>{title}</h3><p>{text}</p></div></article>' for j,(title,text) in enumerate(features,1))
    a=block('portrait','01','ПОРТРЕТ','На что смотреть',features_html)
    related={'earth':('hubble','«Хаббл»'),'jupiter':('voyager-1','«Вояджер-1»'),'saturn':('voyager-1','«Вояджер-1»')}.get(slug)
    bridge = f'<p><a class="text-link" href="../events/{related[0]}.html">Из хроники: {related[1]} ↗</a></p>' if related else ''
    if slug in ('saturn','uranus','neptune'):
        bridge += '<p><a class="text-link" href="../events/voyager-1.html#voyager-gallery">Архив: снимки «Вояджеров» ↗</a></p>'
    b=block('expedition','02','НАБЛЮДЕНИЯ','Как мы узнали',f'<article class="feature standalone"><div><h3>{mission}</h3><p>{report}</p>{bridge}</div></article>'+detail(question,answer)+source(f'https://science.nasa.gov/{slug}/'))
    gravity=GRAVITY[i]
    initial=f'{70*gravity:.1f}'.replace('.',',').removesuffix(',0')
    calculator=f'''<div class="scale-panel"><label for="weight">Ваша масса: <output id="earth-mass" for="weight">70 кг</output></label><input id="weight" type="range" min="20" max="150" value="70" data-gravity="{gravity}"><p class="scale-result"><span>ПОКАЗАНИЕ ВЕСОВ</span><output id="local-weight" for="weight">{initial} кгс</output></p><p>Масса не меняется. Примерное показание весов зависит от местной силы тяжести. Для гигантов расчёт берёт условный уровень облаков: поставить там весы нельзя.</p></div>'''
    c=block('gravity','03','ЛАБОРАТОРИЯ','Вес на этом мире',calculator)
    write(f'planets/{slug}.html',layout(name,desc,intro+nav+photo_block(slug)+a+b+c+notes(slug)+context_block(slug)+onward(PLANETS,i,'../index.html#planets','Все планеты'),'../',color,True,current='index.html#planets'))

def event_card(row, prefix):
    slug,name,date,year,color,title,*_=row
    base = '' if prefix else '../'
    image = card_image(slug,base) or f'<img src="{base}assets/{slug}.svg" alt="">'
    return f'<a class="event-card" href="{prefix}{slug}.html" style="--chapter:{color}"><span class="card-code">{date} / АРХИВ</span>{image}<span class="event-title">{name}<span aria-hidden="true">↗</span></span><span class="event-caption">{title}</span></a>'

for i,(slug,name,date,year,color,title,desc,stats,steps,legacy,url) in enumerate(EVENTS):
    intro=hero('СОБЫТИЕ',date,name,title,desc,slug,stats)
    extras = [('sagan-quote','Цитата Сагана'),('voyager-gallery','Галерея')] if slug == 'voyager-1' else []
    nav=jump([('sequence','Ход события'),('legacy','Что изменилось'),('field-notes','Полевые заметки'),('context','Контекст')]+([('archive-frame','Архивный кадр')] if photo(slug) else [])+extras)
    a=block('sequence','01','ПО МИНУТАМ И ГОДАМ','Ход события','<p class="chapter-instruction">Откройте этап, чтобы прочитать, что произошло.</p>'+''.join(detail(title,text,date) for date,title,text in steps))
    bridge = f'<p><a class="text-link" href="../planets/{"saturn" if slug=="voyager-1" else "earth"}.html">Из каталога: {"Сатурн" if slug=="voyager-1" else "Земля"} ↗</a></p>' if slug in ('voyager-1','sputnik','vostok-1') else ''
    b=block('legacy','02','ПОСЛЕ МИССИИ','Что изменилось',''.join(f'<article class="feature"><span>{j:02d}</span><div><h3>{title}</h3><p>{text}</p></div></article>' for j,(title,text) in enumerate(legacy,1))+bridge+source(url))
    feature = voyager_quote()+voyager_gallery() if extras else ''
    write(f'events/{slug}.html',layout(name,desc,intro+nav+photo_block(slug)+feature+a+b+notes(slug)+context_block(slug)+onward(EVENTS,i,'index.html','Все события'),'../',color,current='events'))

archive='''<section class="chapter-hero archive-hero"><div class="wrap"><nav class="crumb" aria-label="Хлебные крошки"><a href="../index.html">Атлас</a><span>/</span><span aria-current="page">События</span></nav><div class="chapter-lead"><div><p class="section-index"><span>02</span> / АРХИВ СОБЫТИЙ</p><h1>Следы<br>человечества<span class="period">.</span></h1><p class="chapter-intro">От первого радиосигнала с орбиты до зеркала, которое ловит древний свет галактик. Шесть глав о том, как мы учились работать за пределами Земли.</p></div><figure class="chapter-image"><img src="../assets/jwst.svg" alt=""><figcaption>2021 / ИНФРАКРАСНАЯ ОБСЕРВАТОРИЯ</figcaption></figure></div></div></section>'''
archive+='<section class="section" aria-labelledby="archive-title"><div class="wrap"><p class="section-index"><span>06</span> / ГЛАВ В ХРОНИКЕ</p><h2 id="archive-title">События по годам<span class="period">.</span></h2><div class="event-grid archive-grid">'+''.join(event_card(row,'') for row in EVENTS)+'</div></div></section>'
write('events/index.html', layout('События','Шесть глав из истории освоения космоса.',archive,'../','#e3bc70',current='events'))

planet_cards=''.join(f'<a class="planet-card" data-group="{"rock" if i<4 else "giant"}" href="planets/{slug}.html"><span class="card-code">{i+1:02d} / {eng}</span><span class="planet-art" style="--glow:{color}18"><img src="assets/{slug}.svg" alt="" width="600" height="300" loading="lazy" decoding="async"></span><span class="card-bottom"><strong>{name}</strong><span aria-hidden="true">↗</span></span><span class="card-type">{"Каменистая планета" if i<4 else "Газовый гигант" if i<6 else "Ледяной гигант"}</span></a>' for i,(slug,name,eng,color,*_) in enumerate(PLANETS))
photos = frames(PLANETS, EVENTS, DEEP, LIBRARY)
home(layout,write,planet_cards,''.join(event_card(EVENTS[i],'events/') for i in (2,3,5)),LIBRARY,photos)
gallery(layout,write,photos)
build_extra(ROOT, layout, write)
build_library(layout, write)
build_lab(layout, write)
build_guide(layout,write)
