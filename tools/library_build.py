# -*- coding: utf-8 -*-
from editorial import card_image, context_block, photo_block
from math import sin, cos, pi
from library_art import illustration, SUBJECTS, OBSERVATIONS
from library_data import LIBRARY
from observatory_library import OBSERVATORY
from edition6_library import EDITION6

NEW_SLUGS = {record.split("|", 1)[0] for record in (EDITION6.strip()+"\n\n"+OBSERVATORY.strip()).split("\n\n")}

COLORS={'Миры':'#a9d9d2','Небо':'#bdb3ff','Полёты':'#ffc18f'}
def edition_art(slug, color, i, shelf):
    if shelf=='Миры':
        lines=''.join(f'<ellipse cx="{280+j*8}" cy="{94+j*12}" rx="{61-j%3*8}" ry="{5+j%4*3}" opacity=".26"/>' for j in range(10))
        art=f'<circle cx="300" cy="150" r="67" fill="url(#ink)"/><g clip-path="url(#edge)">{lines}</g><circle cx="390" cy="110" r="{5+i%9}" fill="currentColor"/>'
    elif shelf=='Небо':
        art=''.join(f'<path d="M{140+j*11} 170q{35+(i%12)*2} {-81+j*3} {102+j*5} {-35+j*4}t{50+j*3} {j*3-30}" opacity="{.22+j*.055:.2f}"/>' for j in range(10))+'<circle cx="300" cy="150" r="30" fill="url(#ink)"/>'
    else:
        art=f'<g transform="rotate({i*7%80-40} 300 150)"><path d="M263 122h74v57h-74zM309 122V78m-9 101v51M263 147h-45m119 0h45" fill="url(#ink)"/><path d="M184 132h68v30h-68zm164 0h68v30h-68zM196 132v30m13-30v30m13-30v30m140-30v30m13-30v30m13-30v30M269 79q41-55 82 0z"/><circle cx="300" cy="150" r="12"/></g>'
    marks=''.join(f'<circle cx="{300+cos(j*pi/9+i)*121:.1f}" cy="{150+sin(j*pi/9+i)*121:.1f}" r="{2 if j%4==0 else 1}" fill="currentColor"/>' for j in range(18))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300" color="{color}" fill="none" stroke="currentColor"><defs><radialGradient id="ink" cx="31%" cy="27%"><stop stop-color="{color}"/><stop offset="1" stop-color="#241922"/></radialGradient><clipPath id="edge"><circle cx="300" cy="150" r="67"/></clipPath></defs><g opacity=".27"><circle cx="300" cy="150" r="108"/><path d="M100 150h59m282 0h59M300 8v22m0 240v22"/>{marks}</g>{art}</svg>'

def build_library(layout,write):
    cards=[]
    for i,(slug,name,shelf,number,deck,intro,url,related,sections) in enumerate(LIBRARY,1):
        color=COLORS[shelf]
        if slug in SUBJECTS or slug in OBSERVATIONS:
            write(f'assets/library-{slug}.svg', illustration(slug, color, name))
        else:
            write(f'assets/library-{slug}.svg', edition_art(slug, color, i, shelf))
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
