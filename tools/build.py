# -*- coding: utf-8 -*-
from pathlib import Path
from html import escape as e
from math import cos, sin, pi
from chapters import PLANETS, EVENTS
from expansion import build_extra
from library_build import build_library
from library_data import LIBRARY
from lab_build import build_lab
from guide_build import build_guide, GUIDE
from fieldnotes import notes
from editorial import card_image, context_block, photo_block, photo, voyager_quote
from voyager import voyager_gallery

ROOT = Path(__file__).resolve().parents[1]
for directory in ('deep','orbits','data','library','lab','guide','quiz'):
    (ROOT / directory).mkdir(exist_ok=True)
def write(path, text):
    (ROOT / path).write_text(text, encoding='utf-8')

DARKEST = ['#50423f','#6b3b30','#172e57','#582828','#674840','#6a3d30','#315a63','#1f2c68']
GRAVITY = [.38,.90,1,.38,2.53,1.07,.89,1.14]
CRAFT = {
'sputnik':'<path d="M320 115L160 55M312 131L165 90M319 137L153 174M328 145L193 215" stroke-width="2"/><circle cx="345" cy="124" r="34" fill="url(#metal)"/><ellipse cx="345" cy="124" rx="34" ry="11" transform="rotate(-29 345 124)"/><circle cx="361" cy="109" r="4"/>',
'vostok-1':'<path d="M224 193l-25-34 60-43 45 6 20 32-15 32-66 27z" fill="#21212b"/><ellipse cx="226" cy="176" rx="12" ry="39" transform="rotate(-45 226 176)"/><path d="M241 181l55-41m-44 54 58-43m-46 54 49-30" opacity=".5"/><circle cx="333" cy="119" r="49" fill="url(#metal)"/><circle cx="350" cy="104" r="21" fill="#27202a"/><circle cx="350" cy="104" r="13"/><path d="M370 144l44 21m-36-45 49 2"/>',
'apollo-11':'<path d="M135 225q165-55 330 0M160 235q140-26 280 0" opacity=".4"/><path d="M275 145l-49 67m99-67 53 67M245 160l-16 47m124-47 22 47m-162 6h30m119 0h31" stroke-width="2"/><path d="M257 135h86l10 35h-106z" fill="url(#metal)"/><path d="M269 132l4-48 30-20 32 20 4 48z" fill="#38282a"/><path d="M278 101l21-11-4 20h-17m31-20 19 10v11h-15" fill="url(#metal)"/><path d="M298 65V46m-14 0h28m35 98 33-29m-2-10 16 20"/>',
'voyager-1':'<path d="M306 139l143 55m-158-57-129 52m145-56 136-25m-153 11L203 61" stroke-width="2"/><path d="M278 115l54 10 11 26-45 17-35-22z" fill="url(#metal)"/><ellipse cx="294" cy="102" rx="59" ry="18" transform="rotate(-21 294 102)" fill="url(#metal)"/><path d="M241 127q30 19 115-45M294 102l-13-44m-7 0 15-6"/><circle cx="317" cy="144" r="10" fill="#a8753a"/><circle cx="317" cy="144" r="5"/>',
'hubble':'<g transform="rotate(-28 300 140)"><rect x="218" y="107" width="147" height="66" rx="10" fill="url(#metal)"/><ellipse cx="365" cy="140" rx="16" ry="33" fill="#222333"/><path d="M249 108v65m59-65v65m28-65v65"/><path d="M295 108V87m0 86v21"/><path d="M259 51h74v36h-74zm0 143h74v36h-74z" fill="#282c4a"/><path d="M271 51v36m12-36v36m12-36v36m12-36v36m12-36v36m-48 107v36m12-36v36m12-36v36m12-36v36m12-36v36m-60-160h74m-74 142h74" opacity=".65"/></g>',
'jwst':'<path d="M172 194l71-32 116-3 64 38-106 39z" fill="#302a42"/><path d="M177 201l140 42 101-38m-231 6 130 39 89-34m-208 5 119 36 73-28" opacity=".65"/><path d="M300 153v54m62-125 46-17m-23 3 11 20"/>'}

for row in EVENTS:
    slug,_,_,_,color,*_ = row
    craft = CRAFT[slug]
    if slug == 'jwst':
        for q in range(-2,3):
            for r in range(-2,3):
                if max(abs(q),abs(r),abs(q+r)) <= 2 and (q or r):
                    x,y=300+q*25.5,111+(r+q/2)*29.45
                    pts=' '.join(f'{x+16.2*cos(t*pi/3):.1f},{y+16.2*sin(t*pi/3):.1f}' for t in range(6))
                    craft+=f'<polygon points="{pts}" fill="url(#metal)"/>'
    write(f'assets/{slug}.svg',f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 280" fill="none"><defs><linearGradient id="metal" x2=".72" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="{color}"/><stop offset="1" stop-color="#4e3741"/></linearGradient></defs><g stroke="{color}"><g opacity=".25"><circle cx="300" cy="140" r="112" stroke-dasharray="2 6"/><circle cx="300" cy="140" r="128"/><path d="M166 140h-40m308 0h40M300 4v13m0 247v13m-99-224h-45l-18-18h-36m273 185h45l18 19h42"/></g><g stroke-linecap="round" stroke-linejoin="round">{craft}</g></g></svg>''')

for i,(slug,_,_,color,*rest) in enumerate(PLANETS):
    if slug == 'saturn': continue
    dark=DARKEST[i]
    bands=''.join(f'<path d="M195 {y}q102 50 210 0" stroke="{color if j%2 else dark}" stroke-width="{[2,6,3,9][j%4]}" opacity=".38"/>' for j,y in enumerate(range(64,236,12)))
    if slug in ('mercury','mars'):
        bands=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{color}" fill="{dark}" opacity=".35"/>' for x,y,r in [(247,101,15),(271,151,22),(327,99,12),(349,176,28),(287,204,12),(310,155,6),(238,176,8),(299,81,6)])
    if slug == 'earth':
        bands='<path d="M217 105l30-25 23-7 24 15-12 22-22 9-8 24 11 13 24 4 19 22-15 27-9 26-18-22-1-27-22-20-25-32zm110-24 39 12 24 28-13 20-23-6-22 12-16-8 12-25-12-13z" fill="#a5bf8c" opacity=".86"/>'+bands
    if slug == 'jupiter': bands+=f'<ellipse cx="331" cy="177" rx="23" ry="8" fill="#b76953" stroke="{color}" opacity=".85"/>'
    write(f'assets/{slug}.svg',f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300" fill="none"><defs><radialGradient id="disc" cx="30%" cy="26%" r="76%"><stop stop-color="{color}"/><stop offset="1" stop-color="{dark}"/></radialGradient><clipPath id="edge"><circle cx="300" cy="150" r="89"/></clipPath></defs><g stroke="{color}" opacity=".24"><circle cx="300" cy="150" r="114" stroke-dasharray="1 5"/><circle cx="300" cy="150" r="128" stroke-dasharray="18 5 3 12"/><path d="M300 15v24m0 222v24M165 150h22m226 0h22m-217-80h-50l-22-22h-33m259 161h45l18 20h50"/></g><circle cx="300" cy="150" r="89" fill="url(#disc)"/><g clip-path="url(#edge)"><g transform="rotate({-17 if slug!='uranus' else 73} 300 150)">{bands}</g></g><circle cx="300" cy="150" r="88.5" stroke="{color}" opacity=".42"/></svg>''')

def brand(prefix):
    return f'<a class="brand" href="{prefix}index.html" aria-label="Атлас космоса — на главную"><img src="{prefix}assets/mark.svg" alt="" width="36" height="36"><span>АТЛАС<span class="brand-sub">КОСМОСА</span></span></a>'

def layout(title, description, content, prefix, color, script=False):
    return f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#100e0f"><meta name="description" content="{e(description)}"><title>{e(title)} — Атлас космоса</title><link rel="icon" href="{prefix}assets/mark.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}site.css"><link rel="stylesheet" href="{prefix}chapters.css"><link rel="stylesheet" href="{prefix}experience.css"><link rel="stylesheet" href="{prefix}edition.css">{'<script defer src="../lab.js"></script>' if 'data-scale-lab' in content else ''}<script defer src="{prefix}catalog.js"></script><script defer src="{prefix}experience.js" data-root="{prefix}"></script>{f'<script defer src="{prefix}chapter.js"></script>' if script else ''}</head>
<body class="archive-page" style="--chapter:{color}"><a class="skip" href="#main">К содержанию</a>
<header class="header" id="top"><div class="wrap bar">{brand(prefix)}<nav aria-label="Разделы"><a href="{prefix}index.html#planets">Планеты</a><a href="{prefix}events/index.html">События</a><a href="{prefix}deep/index.html">Горизонты</a><a href="{prefix}orbits/index.html">Орбиты</a><a href="{prefix}library/index.html">Библиотека</a></nav><button type="button" class="header-cta search-trigger" data-search>⌕ <span>Поиск</span></button></div></header>
<main id="main">{content}</main>
<footer><div class="wrap footer-inner">{brand(prefix)}<a href="{prefix}lab/index.html">Лаборатория ↗</a><a href="{prefix}guide/index.html">Словарь ↗</a><a href="{prefix}quiz/index.html">Викторина ↗</a><a href="#top">К началу ↑</a></div></footer></body></html>'''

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
    write(f'planets/{slug}.html',layout(name,desc,intro+nav+photo_block(slug)+a+b+c+notes(slug)+context_block(slug)+onward(PLANETS,i,'../index.html#planets','Все планеты'),'../',color,True))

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
    write(f'events/{slug}.html',layout(name,desc,intro+nav+photo_block(slug)+feature+a+b+notes(slug)+context_block(slug)+onward(EVENTS,i,'index.html','Все события'),'../',color))

archive='''<section class="chapter-hero archive-hero"><div class="wrap"><nav class="crumb" aria-label="Хлебные крошки"><a href="../index.html">Атлас</a><span>/</span><span aria-current="page">События</span></nav><div class="chapter-lead"><div><p class="section-index"><span>02</span> / АРХИВ СОБЫТИЙ</p><h1>Следы<br>человечества<span class="period">.</span></h1><p class="chapter-intro">От первого радиосигнала с орбиты до зеркала, которое ловит древний свет галактик. Шесть глав о том, как мы учились работать за пределами Земли.</p></div><figure class="chapter-image"><img src="../assets/jwst.svg" alt=""><figcaption>2021 / ИНФРАКРАСНАЯ ОБСЕРВАТОРИЯ</figcaption></figure></div></div></section>'''
archive+='<section class="section" aria-labelledby="archive-title"><div class="wrap"><p class="section-index"><span>06</span> / ГЛАВ В ХРОНИКЕ</p><h2 id="archive-title">События по годам<span class="period">.</span></h2><div class="event-grid archive-grid">'+''.join(event_card(row,'') for row in EVENTS)+'</div></div></section>'
write('events/index.html', layout('События','Шесть глав из истории освоения космоса.',archive,'../','#e3bc70'))

home=(ROOT/'index.html').read_text(encoding='utf-8')
import re
planet_cards=''.join(f'<a class="planet-card" data-group="{"rock" if i<4 else "giant"}" href="planets/{slug}.html"><span class="card-code">{i+1:02d} / {eng}</span><span class="planet-art" style="--glow:{color}18"><img src="assets/{slug}.svg" alt=""></span><span class="card-bottom"><strong>{name}</strong><span aria-hidden="true">↗</span></span><span class="card-type">{"Каменистая планета" if i<4 else "Газовый гигант" if i<6 else "Ледяной гигант"}</span></a>' for i,(slug,name,eng,color,*_) in enumerate(PLANETS))
home=re.sub(r'(<div class="planet-grid" id="planet-grid">).*?(</div>)',lambda m:m[1]+planet_cards+m[2],home,flags=re.S)
events='''<section class="section missions" id="missions" aria-labelledby="mission-title"><div class="wrap"><p class="section-index"><span>02</span> / АРХИВ СОБЫТИЙ</p><div class="section-head"><div><h2 id="mission-title">Следы человечества<span class="period">.</span></h2><p>Моменты, когда человечество впервые сделало то, что казалось невозможным.</p></div><a class="header-cta" href="events/index.html">Все 6 событий <span aria-hidden="true">↗</span></a></div><div class="event-grid">'''+''.join(event_card(EVENTS[i],'events/') for i in (2,3,5))+'</div></div></section>'
home=re.sub(r'<section class="section missions".*?</section>',lambda _:events,home,flags=re.S)
home=home.replace('<a href="#missions">Миссии</a>','<a href="events/index.html">События</a>').replace('<dialog id="planet-dialog" aria-labelledby="dialog-title"><button class="close" type="button" aria-label="Закрыть карточку">×</button><div id="dialog-body"></div></dialog>\n','')
if 'href="chapters.css"' not in home: home=home.replace('<script defer src="atlas.js">','<link rel="stylesheet" href="chapters.css"><script defer src="atlas.js">')
if 'experience.css' not in home:
    home=home.replace('</head>','<link rel="stylesheet" href="experience.css"><script defer src="catalog.js"></script><script defer src="experience.js" data-root="./"></script></head>')
home=home.replace('<a href="#about">Об атласе</a>', '<a href="deep/index.html">Горизонты</a><a href="orbits/index.html">Орбиты</a>')
home=home.replace('<a class="header-cta" href="#planets">Открыть атлас <span aria-hidden="true">↗</span></a>', '<button type="button" class="header-cta search-trigger" data-search>⌕ <span>Поиск</span></button>')
home=home.replace('ВЫПУСК 01', 'ВЫПУСК 02').replace('01 <i></i> 03','01 <i></i> 04')
showcase = '''<section class="section showcase" id="explore" aria-labelledby="explore-title"><div class="wrap"><p class="section-index"><span>03</span> / НОВЫЕ МАРШРУТЫ</p><div class="section-head"><div><h2 id="explore-title">Куда дальше<span class="period">.</span></h2><p>Останьтесь у Солнца, чтобы изучить орбиты, или отправьтесь гораздо дальше.</p></div></div><div class="showcase-grid"><a class="showcase-tile" href="orbits/index.html" style="--chapter:#a9d9d2"><div class="showcase-art" aria-hidden="true"><svg viewBox="0 0 500 240"><g fill="none" stroke="currentColor"><ellipse cx="250" cy="120" rx="200" ry="76"/><ellipse cx="250" cy="120" rx="158" ry="61"/><ellipse cx="250" cy="120" rx="115" ry="44"/><ellipse cx="250" cy="120" rx="70" ry="26"/></g><g fill="currentColor"><circle cx="250" cy="120" r="9"/><circle cx="181" cy="121" r="5"/><circle cx="342" cy="145" r="6"/><circle cx="390" cy="90" r="4"/><circle cx="300" cy="194" r="7"/></g></svg></div><span class="card-code">ЛАБОРАТОРИЯ / ИНТЕРАКТИВ</span><strong>Механика неба <span aria-hidden="true">↗</span></strong><span>Запустите часы и посмотрите, как движутся восемь планет.</span></a><a class="showcase-tile" href="deep/index.html" style="--chapter:#b7b9fd"><img class="showcase-art" src="assets/andromeda.svg" alt=""><span class="card-code">ГОРИЗОНТЫ / 05 ГЛАВ</span><strong>Дальше планет <span aria-hidden="true">↗</span></strong><span>От кратеров Луны до кольца вокруг чёрной дыры M87*.</span></a></div></div></section>'''
if 'id="explore"' not in home: home=home.replace('<section class="section about"',showcase+'\n<section class="section about"')
home=home.replace('03</span> / ОБ АТЛАСЕ','04</span> / ОБ АТЛАСЕ')
if 'edition.css' not in home:
    home=home.replace('</head>','<link rel="stylesheet" href="edition.css"></head>')
    home=home.replace('>Орбиты</a></nav>','>Орбиты</a><a href="library/index.html">Библиотека</a></nav>')
    home=home.replace('ВЫПУСК 02','ВЫПУСК 03').replace('01 <i></i> 04','01 <i></i> 05').replace('04</span> / ОБ АТЛАСЕ','05</span> / ОБ АТЛАСЕ')
    home=home.replace('<section class="section about"','''<section class="section edition" id="library-preview"><div class="wrap edition-panel"><div><p class="section-index"><span>04</span> / НОВЫЙ ТОМ</p><h2>У космоса есть история<span class="period">.</span></h2><p>Двадцать самостоятельных статей о мирах, полётах и ночном небе. Узнайте, как нашли океан подо льдом и как измерили дрожь пространства.</p><a class="button" href="library/index.html">Открыть библиотеку ↗</a></div><img src="assets/library-europa.svg" alt="" loading="lazy" decoding="async"></div></section><section class="section about"''')
home=re.sub(r'Двадцать самостоятельных статей о мирах, полётах и ночном небе\.|\d+ самостоятельных статей о мирах, полётах и ночном небе\.',f'{len(LIBRARY)} самостоятельных статей о мирах, полётах и ночном небе.',home)
if 'id="lab-preview"' not in home:
    teaser = '<section class="section" id="lab-preview"><div class="wrap edition-panel"><div><p class="section-index"><span>05</span> / ПРАКТИКУМ</p><h2>Космос в цифрах<span class="period">.</span></h2><p class="chapter-intro">Сравните размеры Земли и Луны, а затем узнайте, сколько пришлось бы ждать ответа с Марса. Оба инструмента работают без регистрации.</p><a class="button" href="lab/index.html">Открыть лабораторию ↗</a></div><img src="assets/library-ganymede.svg" alt="" loading="lazy" decoding="async"></div></section>'
    home=home.replace('<section class="section about"',teaser+'<section class="section about"').replace('05</span> / ОБ АТЛАСЕ','06</span> / ОБ АТЛАСЕ').replace('01 <i></i> 05','01 <i></i> 06').replace('ВЫПУСК 03','ВЫПУСК 04')
if 'id="guide-preview"' not in home:
    home=home.replace('<section class="section about"',f'<section class="section" id="guide-preview"><div class="wrap edition-panel"><div><p class="section-index"><span>06</span> / СПРАВОЧНИК</p><h2>Говорите на языке космоса<span class="period">.</span></h2><p>{len(GUIDE)} терминов с объяснениями и викторина для самопроверки.</p><div class="lab-nav"><a class="button" href="guide/index.html">Словарь ↗</a><a class="button" href="quiz/index.html">Викторина ↗</a></div></div><img src="assets/library-lensing.svg" alt="" loading="lazy"></div></section><section class="section about"').replace('06</span> / ОБ АТЛАСЕ','07</span> / ОБ АТЛАСЕ')
home=re.sub(r'\d+ терминов с объяснениями и викторина',f'{len(GUIDE)} терминов с объяснениями и викторина',home)
home=home.replace('ВЫПУСК 04','ВЫПУСК 05').replace('01 <i></i> 06','01 <i></i> 07')
write('index.html',home)
build_extra(ROOT, layout, write)
build_library(layout, write)
build_lab(layout, write)

build_guide(layout,write)
