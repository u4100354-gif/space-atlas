# -*- coding: utf-8 -*-
from pathlib import Path
from html import escape as e
from math import sin,cos,pi
from random import Random
import json, sqlite3
from chapters import PLANETS, EVENTS
from deep_data import DEEP
from library_data import LIBRARY
from fieldnotes import notes
from editorial import CONTEXT, card_image, context_block, photo_block

SHAPES = {
'moon':'<circle cx="300" cy="162" r="98" fill="url(#disc)"/><g fill="#362d39" opacity=".46"><circle cx="274" cy="112" r="26"/><circle cx="319" cy="137" r="22"/><circle cx="345" cy="171" r="18"/><circle cx="271" cy="192" r="30"/><circle cx="311" cy="215" r="14"/></g>',
'pluto':'<circle cx="300" cy="162" r="98" fill="url(#disc)"/><path d="M303 209c-16-19-53-33-63-59-6-20 25-36 48-20 9 7 13 16 14 17 5-14 18-25 35-25 22 0 29 20 19 40-12 23-43 30-53 47Z" fill="#ffe0be" opacity=".65"/><circle cx="432" cy="117" r="26" fill="url(#disc)" opacity=".64"/>',
'orion':'<path d="M118 204c53-137 182-159 269-116 53 27 84 95 97 123-67-60-114-34-164-38-51-4-80-39-135 54Z" fill="url(#cloud)"/><path d="M158 192c41-39 85-41 126-18 37 21 108 28 162-43M205 226c31-21 64-19 101-5 34 13 71 10 113-8" fill="none" stroke="currentColor" opacity=".45"/>',
'andromeda':'<g transform="rotate(-24 300 162)"><ellipse cx="300" cy="162" rx="191" ry="69" fill="url(#cloud)"/><ellipse cx="300" cy="162" rx="110" ry="31" fill="url(#cloud)"/><path d="M145 183c65-67 251-79 299-23s-107 79-218 49-43-67 59-61c74 4 81 23 42 30m-182 12c-34-19-24-57 72-75 128-24 274 13 265 58" fill="none" stroke="currentColor" opacity=".65"/></g>',
'm87':'<ellipse cx="300" cy="162" rx="169" ry="90" fill="url(#cloud)"/><circle cx="300" cy="162" r="64" fill="#100e0f" stroke="currentColor" stroke-width="4"/><path d="M242 185a62 62 0 0 0 117 0m-131 19a83 83 0 0 0 144-4m-148 16a93 93 0 0 0 153-8" fill="none" stroke="currentColor" opacity=".65" stroke-width="3"/><path d="M350 121L474 53m-111 81 90-39" stroke="currentColor" opacity=".42"/>'}
PERIODS=[87.969,224.701,365.256,686.98,4332.59,10759.22,30688.5,60182]
DIST=[.387,.723,1,1.524,5.203,9.537,19.19,30.07]

def build_extra(root, layout, write):
    deep_cards=[]
    for i,(slug,name,kind,distance,color,deck,intro,facts,source,related,related_name) in enumerate(DEEP,1):
        rng=Random(i*723)
        stars=''.join(f'<circle cx="{rng.randrange(70,530)}" cy="{rng.randrange(22,295)}" r="{rng.choice([.7,1,1.6,2.3])}" opacity="{rng.uniform(.25,.85):.2f}"/>' for _ in range(42))
        svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" color="{color}"><defs><radialGradient id="disc" cx="33%" cy="24%"><stop stop-color="{color}"/><stop offset="1" stop-color="#524050"/></radialGradient><radialGradient id="cloud"><stop stop-color="#ffe6cd" stop-opacity=".95"/><stop offset=".35" stop-color="{color}" stop-opacity=".65"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs><g fill="currentColor">{stars}</g><g fill="none" stroke="currentColor" opacity=".22"><circle cx="300" cy="162" r="127" stroke-dasharray="2 6"/><path d="M130 162h30m280 0h30M300 16v20m0 252v18"/></g>{SHAPES[slug]}</svg>'''
        write(f'assets/{slug}.svg',svg)
        deep_cards.append(f'<a class="event-card object-card" style="--chapter:{color}" href="{slug}.html"><span class="card-code">{i:02d} / {kind}</span><img src="../assets/{slug}.svg" alt=""><span class="event-title">{name}<span aria-hidden="true">↗</span></span><span class="event-caption">{distance}</span></a>')
        articles=''.join(f'<article class="feature"><span>{j:02d}</span><div><h3>{title}</h3><p>{text}</p></div></article>' for j,(title,text) in enumerate(facts,1))
        body=f'''<section class="chapter-hero"><div class="wrap"><nav class="crumb" aria-label="Хлебные крошки"><a href="../index.html">Атлас</a><span>/</span><a href="index.html">Горизонты</a><span>/</span><span aria-current="page">{name}</span></nav><div class="chapter-lead"><div><p class="section-index"><span>{i:02d}</span> / {kind}</p><h1>{name}<span class="period">.</span></h1><p class="chapter-deck">{deck}</p><p class="chapter-intro">{intro}</p><p class="object-distance">{distance}</p></div><figure class="chapter-image"><img src="../assets/{slug}.svg" alt=""><figcaption>ВЕКТОРНАЯ ИЛЛЮСТРАЦИЯ / НЕ В МАСШТАБЕ</figcaption></figure></div></div></section><section class="chapter-block"><div class="wrap chapter-columns"><div><p class="section-index"><span>01</span> / ПОРТРЕТ</p><h2>Что мы знаем<span class="period">.</span></h2></div><div>{articles}<p class="chapter-source"><a href="{source}" target="_blank" rel="noopener noreferrer">Научный источник ↗</a></p></div></div></section><nav class="wrap onward" aria-label="Другие главы"><a href="index.html"><small>← КАТАЛОГ</small>Все объекты</a><a href="{related}"><small>ЧИТАТЬ ДАЛЬШЕ →</small>{related_name}</a></nav>'''
        write(f'deep/{slug}.html',layout(name,intro,body.replace('</section>','</section>'+photo_block(slug),1).replace('<nav class="wrap onward"',notes(slug)+context_block(slug)+'<nav class="wrap onward"'),'../',color,current='deep'))
    deep_intro='''<section class="chapter-hero archive-hero"><div class="wrap"><nav class="crumb" aria-label="Хлебные крошки"><a href="../index.html">Атлас</a><span>/</span><span aria-current="page">Горизонты</span></nav><div class="chapter-lead"><div><p class="section-index"><span>03</span> / ГОРИЗОНТЫ</p><h1>Дальше<br>планет<span class="period">.</span></h1><p class="chapter-intro">От Луны до окрестностей чёрной дыры: пять глав о том, что привлекает взгляд за пределами каталога планет.</p></div><figure class="chapter-image"><img src="../assets/andromeda.svg" alt=""><figcaption>АНДРОМЕДА / M31</figcaption></figure></div></div></section>'''
    write('deep/index.html',layout('Горизонты','Луна, Плутон, туманность Ориона, Андромеда и чёрная дыра M87*.',deep_intro+'<section class="section"><div class="wrap"><h2>Пять новых глав<span class="period">.</span></h2><div class="event-grid archive-grid">'+''.join(deep_cards)+'</div></div></section>','../','#b7b9fd',current='deep'))
    choices=''.join(f'<button type="button" data-world="{i}" aria-pressed="{str(i==2).lower()}">{p[1]}</button>' for i,p in enumerate(PLANETS))
    circles=''.join(f'<circle cx="320" cy="270" r="{r}" class="track" data-track="{i}"/>' for i,r in enumerate((33,55,78,105,137,171,208,241)))
    orbit=f'''<section class="chapter-hero orbit-hero"><div class="wrap"><nav class="crumb" aria-label="Хлебные крошки"><a href="../index.html">Атлас</a><span>/</span><span aria-current="page">Орбиты</span></nav><p class="section-index"><span>04</span> / ЛАБОРАТОРИЯ</p><h1>Механика неба<span class="period">.</span></h1><p class="chapter-intro">Один год — восемь разных орбитальных ритмов. Запустите часы модели, чтобы увидеть, кто успеет обойти Солнце, пока Земля сделает один круг.</p><div class="orbital-layout" data-orbits><figure class="orbital-map"><svg viewBox="0 0 640 540" role="img" aria-label="Схема восьми планет вокруг Солнца"><defs><radialGradient id="solar-glow"><stop stop-color="#fff0b7" stop-opacity=".65"/><stop offset="1" stop-color="#ff9b41" stop-opacity="0"/></radialGradient></defs><path class="orbit-axis" d="M55 270h530M320 12v516"/>{circles}<circle cx="320" cy="270" r="32" fill="url(#solar-glow)"/><circle cx="320" cy="270" r="9" fill="#ffd59a"/><g id="worlds"></g></svg><figcaption>КРУГОВАЯ МОДЕЛЬ / РАССТОЯНИЯ И РАЗМЕРЫ НЕ В МАСШТАБЕ</figcaption></figure><div class="orbit-controls"><p class="section-index"><span>01</span> / УПРАВЛЕНИЕ</p><div class="orbit-buttons"><button type="button" id="orbit-play" aria-pressed="false">▶ Запустить</button><button type="button" id="orbit-reset">Сбросить</button></div><label for="orbit-speed">Скорость симуляции</label><select id="orbit-speed"><option value="12">12 суток / секунду</option><option value="60" selected>60 суток / секунду</option><option value="365">365 суток / секунду</option></select><label for="orbit-time">Время после старта</label><input id="orbit-time" type="range" min="0" max="73050" value="0" step="1"><output id="orbit-days" for="orbit-time" aria-live="off">0 суток</output><p class="section-index orbit-choose"><span>02</span> / ВЫБЕРИТЕ ПЛАНЕТУ</p><div class="world-choices" role="group" aria-label="Планета">{choices}</div><div id="world-readout" class="world-readout"><h2>Земля</h2><p>Среднее расстояние: 1 а. е. · Год: 365,26 суток</p><a class="text-link" href="../planets/earth.html">Открыть главу ↗</a></div><noscript><p>Для движения планет и управления временем нужен JavaScript.</p></noscript></div></div><p class="orbit-note">Стартовые углы выбраны для наглядности: карта показывает относительные периоды обращения, а не положение планет на конкретную дату. Шкала охватывает 200 земных лет.</p></div></section>'''
    write('orbits/index.html',layout('Механика неба','Интерактивная модель орбит восьми планет.',orbit+'<nav class="wrap onward" aria-label="Дальше"><a href="../lab/index.html"><small>ЕЩЁ ДВА ИНСТРУМЕНТА →</small>Космическая лаборатория</a></nav>','../','#a9d9d2',current='orbits'))
    from guide_build import GUIDE
    entries=[(f"guide/index.html#{slug}","Словарь",name,topic,text) for slug,name,topic,text,link in GUIDE]
    entries.append(("quiz/index.html","Интерактив","Космический экзамен","Викторина из десяти вопросов","тест знания астрономия"))
    for i,(slug,name,eng,color,deck,intro,stats,facts,mission,report,question,answer) in enumerate(PLANETS):
        tags=' '.join(a for a,b in facts)+' '+mission+' '+eng
        entries.append((f'planets/{slug}.html','Планета',name,deck,tags))
    for slug,name,date,year,color,deck,intro,stats,steps,legacy,source in EVENTS:
        entries.append((f'events/{slug}.html','Событие',name,deck,f'{date} '+ ' '.join(a for _,a,b in steps)))
    for slug,name,kind,distance,color,deck,intro,facts,*_ in DEEP:
        entries.append((f'deep/{slug}.html','Горизонты',name,deck,kind+' '+' '.join(a for a,b in facts)))
    entries.append(('orbits/index.html','Интерактив','Механика неба','Модель орбит Солнечной системы','симуляция карта орбиты движение'))
    entries.append(('lab/index.html','Интерактив','Космическая лаборатория','Сравнение диаметров и задержка сигнала','размеры масштаб калькулятор свет время ответ радиосвязь'))
    entries.append(('gallery/index.html','Фототека','Фототека','Снимки планет, аппаратов и далёкого космоса','NASA JPL архив фото мозаики кадры галерея'))
    for slug,name,shelf,number,deck,intro,source,related,sections in LIBRARY:
        entries.append((f'library/{slug}.html',shelf,name,deck,' '.join([number,intro]+[f'{title} {text}' for title,text in sections])))
    entries=[(*row[:4], row[4]+' '+' '.join(title for title,_ in CONTEXT.get(Path(row[0]).stem,[]))) for row in entries]
    with sqlite3.connect(root/'data/atlas.sqlite3') as db:
        db.execute('CREATE TABLE IF NOT EXISTS entries (url TEXT PRIMARY KEY, category TEXT NOT NULL, title TEXT NOT NULL, deck TEXT NOT NULL, keywords TEXT NOT NULL)')
        db.execute('DELETE FROM entries')
        db.executemany('INSERT INTO entries VALUES (?,?,?,?,?)',entries)
        index=db.execute('SELECT * FROM entries ORDER BY rowid').fetchall()
    model=[[p[0],p[1],p[3],PERIODS[i],DIST[i]] for i,p in enumerate(PLANETS)]
    write('catalog.js','/* Generated from the atlas SQLite catalog. */\nwindow.ATLAS_INDEX = '+json.dumps(index,ensure_ascii=False)+';\nwindow.ATLAS_ORBITS = '+json.dumps(model,ensure_ascii=False)+';\n')
