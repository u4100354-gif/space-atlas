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
