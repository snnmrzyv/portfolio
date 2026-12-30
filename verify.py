"""Check the generated site for broken paths and differences between translations."""
from pathlib import Path
from html.parser import HTMLParser
from xml.etree import ElementTree
import json
from urllib.parse import urlsplit
import re
from content import content, github, linkedin
from additions import EMAIL, PHONE, REPOS, LOGOS, documents

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.targets = []
        self.files = []
        self.tags = []
        self.links = []
        self.cases = []
        self.docs = []
        self.feed(path.read_text(encoding='utf-8'))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append(tag)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, attrs['id']
            self.ids.add(attrs['id'])
        if 'data-case' in attrs:
            self.cases.append(attrs['data-case'])
        if 'data-number' in attrs:
            self.docs.append(int(attrs['data-number']))
        for key in ('href', 'src', 'aria-controls', 'aria-labelledby'):
            if key not in attrs:
                continue
            if key.startswith('aria-'):
                self.targets.extend(attrs[key].split())
                continue
            url = urlsplit(attrs[key])
            if url.scheme:
                assert url.scheme in ('https', 'tel', 'mailto')
                self.links.append(attrs[key])
                continue
            if url.fragment:
                self.targets.append(url.fragment)
            if url.path:
                self.files.append(url.path)

base = Path('dist').resolve()
pages = []
for en in (False, True):
    source = base / ('en/index.html' if en else 'index.html')
    html = source.read_text(encoding='utf-8')
    page = Page(source)
    pages.append(page)
    data = content(en)
    assert not ((set(page.targets) | set(page.cases)) - page.ids)
    assert page.tags.count('h1') == 1
    assert page.tags.count('dialog') == page.tags.count('article') + 1
    assert page.cases == [p['id'] for p in data['projects']]
    assert page.docs == [d.no for d in documents(lambda az, en: az)]
    assert 'Sinan' not in html and 'Süni İntellekt və İnnovasiya Cəmiyyəti' not in html
    assert 'AI and Innovation Society' not in html
    assert html.count('FlowBakh') == 1 and 'flowbakh' not in page.cases
    for required in [linkedin, github, 'mailto:'+EMAIL, 'tel:'+PHONE]:
        assert required in page.links, required
    for repo, demo in REPOS.values():
        assert github+'/'+repo in page.links and 'https://'+demo+'.vercel.app/' in page.links
    for image in LOGOS.values():
        assert any(name.endswith('/logos/'+image) for name in page.files)
    person = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html)[1])
    assert (person['name'], person['email'], person['telephone']) == (data['name'], EMAIL, PHONE)
    for file in page.files:
        path = (source.parent / file).resolve()
        assert path.is_file() and base in path.parents, path
        if path.suffix == '.svg':
            ElementTree.parse(path)
        if path.suffix == '.pdf':
            assert path.read_bytes().startswith(b'%PDF')
            assert ('EN' if en else 'AZ') in file
for url in re.findall(r'url\(([^)]+)\)', (base/'fonts.css').read_text(encoding='utf-8')):
    assert (base/url).is_file()
assert pages[0].ids == pages[1].ids
print(f'OK | AZ + EN | {len(page.cases)} projects | {len(REPOS)} GitHub links | '
      f'{len(page.docs)} documents | navigation, metadata, contacts, assets and CV files')
