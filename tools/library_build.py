# -*- coding: utf-8 -*-
from editorial import card_image, context_block, photo_block
from library_art import illustration
from library_data import LIBRARY
from observatory_library import OBSERVATORY

NEW_SLUGS = {record.split("|", 1)[0] for record in OBSERVATORY.strip().split("\n\n")}

COLORS={'Миры':'#a9d9d2','Небо':'#bdb3ff','Полёты':'#ffc18f'}
def build_library(layout,write):
    cards=[]
    for i,(slug,name,shelf,number,deck,intro,url,related,sections) in enumerate(LIBRARY,1):
        color=COLORS[shelf]
        write(f'assets/library-{slug}.svg', illustration(slug, color, name))
        thumb=card_image(slug,'../') or f'<img src="../assets/library-{slug}.svg" alt="" loading="lazy" decoding="async">'
        cards.append(f'<a class="event-card library-card" data-shelf="{shelf}" style="--chapter:{color}" href="{slug}.html"><span class="card-code">{i:02d} / {shelf.upper()}{" · НОВОЕ" if slug in NEW_SLUGS else ""}</span>{thumb}<span class="event-title">{name}<span aria-hidden="true">↗</span></span><span class="event-caption">{deck}</span></a>')
        prose=''.join(f'<section id="section-{j}" class="reader-part"><p class="section-index"><span>{j:02d}</span> / БИБЛИОТЕКА</p><h2>{t}</h2><p>{p}</p></section>' for j,(t,p) in enumerate(sections,1))
        links=''.join(f'<a href="#section-{j}">{t}</a>' for j,(t,p) in enumerate(sections,1))
        content=f'''<section class="chapter-hero reader-hero"><div class="wrap"><nav class="crumb" aria-label="Хлебные крошки"><a href="../index.html">Атлас</a><span>/</span><a href="index.html">Библиотека</a><span>/</span><span aria-current="page">{name}</span></nav><div class="chapter-lead"><div><p class="section-index"><span>{i:02d}</span> / {shelf.upper()}</p><h1>{name}<span class="period">.</span></h1><p class="chapter-deck">{deck}</p><p class="chapter-intro">{intro}</p><p class="object-distance">{number}</p></div><figure class="chapter-image"><img src="../assets/library-{slug}.svg" alt=""><figcaption>ТЕМАТИЧЕСКАЯ ИЛЛЮСТРАЦИЯ / НЕ СХЕМА АППАРАТА</figcaption></figure></div></div></section><div class="wrap reader"><nav class="reader-toc" aria-label="Содержание"><p class="section-index">В ЭТОЙ СТАТЬЕ</p>{links}</nav><div>{prose}<p class="chapter-source"><a href="{url}" target="_blank" rel="noopener noreferrer">Научный источник ↗</a></p></div></div><nav class="wrap onward" aria-label="Читать дальше"><a href="index.html"><small>← К КАТАЛОГУ</small>Библиотека</a><a href="../{related}"><small>ПО ТЕМЕ →</small>Связанная глава</a></nav>'''
        write(f'library/{slug}.html',layout(name,intro,content.replace('</section>','</section>'+photo_block(slug),1).replace('<nav class="wrap onward"',context_block(slug)+'<nav class="wrap onward"'),'../',color,current='library'))
    cards=cards[-len(NEW_SLUGS):]+cards[:-len(NEW_SLUGS)]
    filters=''.join(f'<button type="button" data-shelf-filter="{s}" aria-pressed="{str(s=="Все").lower()}">{s}</button>' for s in ('Все',*COLORS))
    archive=f'''<section class="chapter-hero archive-hero"><div class="wrap"><nav class="crumb" aria-label="Хлебные крошки"><a href="../index.html">Атлас</a><span>/</span><span aria-current="page">Библиотека</span></nav><div class="chapter-lead"><div><p class="section-index"><span>{len(LIBRARY)}</span> / МАТЕРИАЛОВ</p><h1>Библиотека<span class="period">.</span></h1><p class="chapter-intro">Миры, ночное небо и история полётов. Здесь можно прочитать, как узнали об океане Европы, зачем «Паркеру» Венера и как услышали столкновение чёрных дыр.</p><a class="button" href="#shelves">К материалам ↘</a></div><figure class="chapter-image"><img src="../assets/library-sagittarius.svg" alt=""><figcaption>АТЛАС / ВЫПУСК 06</figcaption></figure></div></div></section><section class="section" id="shelves"><div class="wrap"><div class="section-head"><div><p class="section-index">ТРИ ТЕМЫ</p><h2>Выберите маршрут<span class="period">.</span></h2></div><div class="filters" role="group" aria-label="Тема статьи">{filters}</div></div><p id="shelf-status" role="status" class="sr-only"></p><div class="event-grid">{''.join(cards)}</div></div></section>'''
    write('library/index.html',layout('Библиотека','Статьи о мирах, полётах и ночном небе.',archive,'../','#bdb3ff',current='library'))
