# -*- coding: utf-8 -*-
from functools import lru_cache
from html import escape as e
import json
from pathlib import Path
from context_data import CONTEXT
from photo_notes import CAPTIONS

ROOT = Path(__file__).resolve().parents[1]
MEDIA = json.loads((ROOT/'tools/photo_meta.json').read_text(encoding='utf-8'))

@lru_cache(None)
def photo(slug):
    meta = MEDIA.get(slug)
    if not meta or slug not in CAPTIONS:
        return None
    filename = meta.get('file',slug)+'.jpg'
    path = ROOT/'assets/photos'/filename
    title, caption = CAPTIONS[slug]
    return filename, title, caption, meta['id'], meta.get('credit','Каталог NASA'), meta['width'], meta['height']

def card_image(slug, prefix):
    entry = photo(slug)
    if entry is None:
        return ''
    filename, *_ = entry
    return f'<img class="archive-thumb" src="{prefix}assets/photos/{filename}" alt="" width="360" height="210" loading="lazy" decoding="async">'

SAGAN_SOURCE = 'https://www.planetary.org/worlds/pale-blue-dot'
SAGAN_QUOTE_RU = (
    'Взгляните ещё раз на эту точку. Это здесь. Это наш дом. Это мы. На ней прожили свои жизни все, кого вы любите, все, кого знаете, все, о ком когда-либо слышали, каждый человек, когда-либо живший. Вся наша радость и всё наше страдание, тысячи религий, идеологий и экономических учений, уверенных в своей правоте, каждый охотник и собиратель, каждый герой и трус, каждый создатель и разрушитель цивилизаций, каждый король и крестьянин, каждая влюблённая пара, каждая мать и каждый отец, каждый ребёнок, полный надежд, каждый изобретатель и первооткрыватель, каждый наставник по нравственности, каждый продажный политик, каждая «суперзвезда», каждый «верховный вождь», каждый святой и грешник за всю историю нашего вида — все они жили там, на пылинке, зависшей в солнечном луче.',
    'Земля — крошечная сцена на необъятной космической арене. Подумайте о реках крови, пролитых всеми этими полководцами и императорами, чтобы в лучах славы и в миг триумфа ненадолго стать хозяевами доли этой точки. Подумайте о бесконечных жестокостях, которые жители одного уголка этого пикселя творили над почти неотличимыми от них жителями другого уголка. Как часто они не понимали друг друга, с какой готовностью убивали друг друга, как яростно ненавидели.',
    'Наше позёрство, выдуманная собственная значимость и заблуждение, будто мы занимаем привилегированное место во Вселенной, — всё это ставит под сомнение эта бледная точка света. Наша планета — одинокая пылинка в необъятной космической тьме. Здесь, в этой тьме и безбрежности, нет и намёка на то, что откуда-то придёт помощь и спасёт нас от самих себя.',
    'Земля — пока единственный известный нам мир, где есть жизнь. По крайней мере в ближайшем будущем нашему виду больше некуда переселиться. Побывать — да. Поселиться — пока нет. Нравится нам это или нет, сейчас Земля — место, где нам предстоит отстаивать своё будущее.',
    'Говорят, что астрономия учит смирению и закаляет характер. Пожалуй, ничто не показывает нелепость человеческого самомнения лучше, чем этот снимок нашего крошечного мира издалека. Для меня он подчёркивает нашу ответственность: быть добрее друг к другу, беречь и любить бледную голубую точку — единственный дом, который мы когда-либо знали.',
)

def voyager_quote():
    paragraphs = ''.join(f'<p>{e(text)}</p>' for text in SAGAN_QUOTE_RU)
    return f'''<section id="sagan-quote" class="chapter-block voyager-quote" aria-labelledby="sagan-title"><div class="wrap"><div class="voyager-quote-inner"><p class="section-index"><span>1994</span> / ИЗ КНИГИ</p><h2 id="sagan-title">Бледная голубая точка<span class="period">.</span></h2><blockquote cite="{SAGAN_SOURCE}">{paragraphs}</blockquote><p class="voyager-quote-credit">Карл Саган · <cite>«Бледная голубая точка»</cite><br>Русский перевод · <a class="text-link" href="{SAGAN_SOURCE}" hreflang="en">Английский оригинал ↗</a></p></div></div></section>'''

def photo_block(slug):
    entry = photo(slug)
    if entry is None:
        return ''
    filename,title,caption,ident,credit,w,h = entry
    url = 'https://images.nasa.gov/details/'+ident
    return f'''<section id="archive-frame" class="chapter-photo" aria-labelledby="frame-title"><div class="wrap photo-grid"><figure><a class="photo-open" href="../assets/photos/{filename}" aria-label="Открыть изображение: {e(title)}"><img src="../assets/photos/{filename}" alt="{e(title)}" width="{w}" height="{h}" loading="lazy" decoding="async"></a><figcaption>{e(credit)} · {e(ident)}</figcaption></figure><div><p class="section-index"><span>✦</span> / АРХИВНЫЙ МАТЕРИАЛ</p><h2 id="frame-title">{e(title)}<span class="period">.</span></h2><p>{e(caption)}</p><a class="text-link" href="{e(url)}" target="_blank" rel="noopener noreferrer">Открыть карточку в архиве NASA ↗</a></div></div></section>'''

def context_block(slug):
    rows = CONTEXT.get(slug, [])
    if not rows:
        return ''
    items = ''.join(f'<article class="context-card"><span>{j:02d} / КОНТЕКСТ</span><h3>{e(title)}</h3><p>{e(text)}</p></article>' for j,(title,text) in enumerate(rows,1))
    return f'<section id="context" class="chapter-block context-section"><div class="wrap"><p class="section-index">ЗА ПРЕДЕЛАМИ КРАТКОЙ СПРАВКИ</p><h2>Как это связано<span class="period">.</span></h2><div class="context-grid">{items}</div></div></section>'
