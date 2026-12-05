from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree
import json, sqlite3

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

root = Path(__file__).resolve().parents[1]
paths = [root/'index.html']+[p for folder in ('deep','events','orbits','planets','library') for p in (root/folder).glob('*.html')]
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
for p in (root/'assets').glob('*.svg'):
    ElementTree.parse(p)
code = (root/'catalog.js').read_text(encoding='utf-8')
index = json.loads(code.split('window.ATLAS_INDEX = ')[1].split(';\n')[0])
with sqlite3.connect(root/'data/atlas.sqlite3') as db:
    assert [list(row) for row in db.execute('SELECT * FROM entries ORDER BY rowid')] == index
assert len(index) == 40
assert sum(row[0].startswith('library/') for row in index) == 20
assert sum('field-notes' in page.ids for page in pages.values()) == 19
assert all(root/row[0] in pages for row in index)
print(f'OK: {len(pages)} pages, {len(index)} search entries, 19 expanded articles, valid local links and SVG.')
