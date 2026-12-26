from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree
import json, re, sqlite3
from chapters import PLANETS, EVENTS
from deep_data import DEEP
from library_data import LIBRARY
from guide_build import GUIDE

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links, self.h1 = set(), [], 0
        self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.h1 += tag == 'h1'
        if 'id' in a:
            assert a['id'] not in self.ids, a['id']
            self.ids.add(a['id'])
        self.links.extend(a[key] for key in ('href','src') if key in a)
        if 'srcset' in a:
            self.links.extend(candidate.split()[0] for candidate in a['srcset'].split(','))

root = Path(__file__).resolve().parents[1]
paths = [root/'index.html']+[p for folder in ('deep','events','orbits','planets','library','lab','guide','quiz','gallery','expeditions') for p in (root/folder).glob('*.html')]
pages = {p:Page(p) for p in paths}
for p, page in pages.items():
    assert page.h1 == 1, p
    for link in page.links:
        u = urlsplit(link)
        if u.scheme or u.netloc:
            continue
        assert not u.path.startswith('/'), (p, link, 'absolute URLs break project Pages paths')
        dest = (p.parent/unquote(u.path)).resolve() if u.path else p
        assert dest.is_file(), (p, link)
        assert not u.fragment or unquote(u.fragment) in pages[dest].ids, (p, link)
svg_paths = sorted((root/'assets').glob('*.svg'))
for p in svg_paths:
    svg = ElementTree.parse(p).getroot()
    assert svg.tag == '{http://www.w3.org/2000/svg}svg' and svg.get('viewBox'), p
    ids = [node.get('id') for node in svg.iter() if 'id' in node.attrib]
    assert len(ids) == len(set(ids)), (p, 'duplicate SVG IDs')
    for node in svg.iter():
        for attr, value in node.attrib.items():
            refs = re.findall(r'url\(#([^\s)]+)\)', value)
            if attr.rsplit('}', 1)[-1] == 'href':
                assert value.startswith('#'), (p, 'non-local SVG reference', value)
                refs.append(value[1:])
            assert all(ref in ids for ref in refs), (p, 'unresolved SVG reference', refs)
for filename, maximum in (('black-hole-cover.webp', 120_000), ('black-hole-cover-small.webp', 45_000)):
    cover = (root/'assets'/filename).read_bytes()
    assert cover[:4] == b'RIFF' and cover[8:12] == b'WEBP' and len(cover) <= maximum, filename
print(f'OK: {len(svg_paths)} standalone SVG illustrations and two responsive WebP covers.')
code = (root/'catalog.js').read_text(encoding='utf-8')
index = json.loads(code.split('window.ATLAS_INDEX = ')[1].split(';\n')[0])
with sqlite3.connect(root/'data/atlas.sqlite3') as db:
    assert [list(row) for row in db.execute('SELECT * FROM entries ORDER BY rowid')] == index
core_count = len(PLANETS) + len(EVENTS) + len(DEEP)
assert len(index) == core_count + 3 + len(LIBRARY) + len(GUIDE)
assert sum(row[0].startswith('library/') for row in index) == len(LIBRARY)
assert sum('field-notes' in page.ids for page in pages.values()) == core_count
assert all(root/urlsplit(row[0]).path in pages for row in index)
assert all(slug in pages[root/"guide/index.html"].ids for slug,*_ in GUIDE)
editorial = [p for p in pages if p.name != 'index.html' and p.parent.name != 'expeditions']
from expeditions import ROUTES
expedition_dir = root/'expeditions'
assert 'expeditions/index.html' in pages[root/'index.html'].links
expedition_index = pages[expedition_dir/'index.html']
for slug, _, _, _, _, stops, _, _ in ROUTES:
    assert f'{slug}.html' in expedition_index.links
    page = pages[expedition_dir/f'{slug}.html']
    assert {'reflection', *(sid for sid, *_ in stops)} <= page.ids
    for sid, _, _, path, _ in stops:
        assert f'#{sid}' in page.links and f'../{path}' in page.links
assert len(editorial) == core_count + len(LIBRARY)
gallery = pages[root/'gallery/index.html']
assert {'frame-viewer','frame-title','shelf-status'} <= gallery.ids
assert sum('context' in pages[p].ids for p in editorial) >= 39
assert {'compare','signal','world-a','signal-km','gravity-lab','distance-lab','sky-lab'} <= pages[root/'lab/index.html'].ids
meta = json.loads((root/'tools/photo_meta.json').read_text(encoding='utf-8'))
assert sum('archive-frame' in page.ids for page in pages.values()) >= len(meta)
for slug, record in meta.items():
    assert record['width'] > 0 and record['height'] > 0
    jpeg = root/'assets/photos'/(record.get('file', slug)+'.jpg')
    assert jpeg.read_bytes().startswith(b'\xff\xd8'), jpeg
    matching = [p for p in editorial if p.stem == slug]
    assert matching and all(f"https://images.nasa.gov/details/{record['id']}" in pages[p].links for p in matching)
from observatory import frames
from chapters import PLANETS, EVENTS
from deep_data import DEEP
photos = frames(PLANETS, EVENTS, DEEP, LIBRARY)
assert len({row[0] for row in photos}) == len(photos)
for filename, title, caption, credit, w, h, source, chapter, group in photos:
    assert f'../assets/photos/{filename}' in gallery.links
    assert f'../{chapter}' in gallery.links
    assert source in gallery.links
from voyager import FRAMES
voyager_page = pages[root/'events/voyager-1.html']
assert {'sagan-quote', 'voyager-gallery'} <= voyager_page.ids
for planet, filename, width, height, ident, *_ in FRAMES:
    assert width > 0 and height > 0
    assert (root/'assets/photos'/filename).read_bytes().startswith(b'\xff\xd8')
    assert f'../assets/photos/{filename}' in voyager_page.links
    assert f'https://photojournal.jpl.nasa.gov/catalog/{ident}' in voyager_page.links
    assert '../events/voyager-1.html#voyager-gallery' in pages[root/f'planets/{planet}.html'].links
print(f'OK: {len(editorial)} editorial articles, {len(meta)} archive features with source links.')
print(f'OK: {len(pages)} pages, {len(index)} search entries, {core_count} expanded articles, valid local links and SVG.')
