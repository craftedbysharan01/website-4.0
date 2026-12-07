#!/usr/bin/env python3
"""Import the remaining sitemap pages from the sitemap mock into src/*.html.

The mock (one folder per URL, each with index.html) is the content source for every page
that the eight approved page artifacts do not cover. This script:
  * skips pages the site already has (EXIST), the mock's own review pages (r-*), and blog posts
    (briefs only; the blog index and category pages list them as cards without links);
  * drops anything that reads as a placeholder, mock note or editorial brief;
  * maps every mock URL to the site's flat file names;
  * rewrites the hero into the site's photo hero and every section into pg-sec sections whose
    components are styled by css/mock.css.

Run from the repo root: python3 tools/import_mock.py /path/to/sitemap-mock
"""
import re, sys, html as H
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Comment

ROOT = Path(__file__).resolve().parent.parent
MOCK = Path(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/src/sitemap')

EXIST = {
    '/': 'index', '/platform': 'platform', '/platform/workflows-and-agents': 'workflows-and-agents',
    '/platform/context-management': 'context-studio', '/platform/harness': 'harness',
    '/platform/idp-platform': 'idp', '/platform/governance': 'governance',
    '/platform/delivery-intelligence': 'delivery-intelligence', '/platform/integrations': 'integrations',
    '/use-cases': 'solutions', '/workflows': 'workflows', '/glossary': 'glossary', '/compare': 'compare',
    '/for/engineering-leaders': 'why-revolte', '/for/developers': 'why-revolte-developers',
    '/for/security-compliance': 'why-revolte-security', '/for/platform-teams': 'roles-platform-engineers',
    '/workflows/triage-and-defect-resolution': 'workflows-triage-and-defect-resolution',
    '/glossary/agentic-sdlc': 'glossary-agentic-sdlc', '/glossary/ai-sdlc-platform': 'glossary-ai-sdlc',
}
for s in ['aws', 'figma', 'github', 'google-cloud', 'jira']:
    EXIST[f'/platform/integrations/{s}'] = f'integrations-{s}'
for s in ['plan-and-specify', 'forward-engineering', 'quality-engineering', 'non-functional-assurance',
          'modernisation-and-migration', 'fleet-operations', 'run-and-operate', 'one-off-assessments']:
    EXIST[f'/use-cases/{s}'] = f'solutions-{s}'

# customer stories are placeholders only: not built, and links to them go to the customers page
SKIP = {'/customers/enterprise-it', '/customers/financial-services', '/customers/software-company'}


def name_for(u):
    u = '/' + u.strip('/')
    if u in EXIST:
        return EXIST[u]
    if u in SKIP:
        return 'customers'
    p = u.strip('/').split('/')
    if p[0] == 'platform' and len(p) > 1 and p[1] == 'integrations':
        return '-'.join(['integrations'] + p[2:])
    if p[0] == 'use-cases':
        return 'solutions-' + '-'.join(p[1:]) if len(p) > 1 else 'solutions'
    if p[0] == '404':
        return '404'
    return '-'.join(p)


def href_for(u):
    if not u:
        return '#'
    if u.startswith('/r-out/') or u.startswith('/_out/'):
        return '#'
    if u == '/start':
        return 'start.html'
    p = u.strip('/').split('/')
    if p[0] == 'blog' and len(p) == 2 and p[1] != 'index':
        return None  # an unwritten post
    return name_for(u) + '.html'


PH = re.compile(r'placeholder|\bmocks?\b|to be assigned|pending (review|confirmation)|not written|'
                r'no (release|quote|benchmark|certification|customer)s? (is|are|figures are) (implied|claimed)|'
                r'is claimed|are claimed|layout review|editorial brief|for review\b|redirect|\bUTM\b|console signup', re.I)
SENT = re.compile(r'(?<=[.!?])\s+(?=[A-Z])')


def clean_text(t):
    t = re.sub(r'\s*\((mock|illustrative|placeholder)\)|\s*\(as shown in [^)]*\)', '', t, flags=re.I)
    if not PH.search(t):
        return t
    parts = [s for s in SENT.split(t) if not PH.search(s)]
    return ' '.join(parts).strip() if parts else ''


def pricing_fix(soup):
    for card in soup.select('.cardx'):
        h = card.find('h3')
        for v in card.select('.v'):
            if 'placeholder' in v.get_text().lower():
                name = h.get_text(strip=True) if h else ''
                v.string = {'Free': 'Free', 'Enterprise': 'Custom'}.get(name, 'Talk to sales')


def scrub(soup):
    for c in soup.find_all(string=lambda s: isinstance(s, Comment)):
        c.extract()
    for sel in ['.sq', '.dotsl', '.dots', '.ph-note', '.lgph', '.stub-box', '.chipx', '.calph', '.hp', '.pill']:
        for e in soup.select(sel):
            e.decompose()
    for t in list(soup.find_all(string=True)):
        if t.parent and t.parent.name in ('script', 'style'):
            continue
        new = clean_text(str(t))
        if new != str(t):
            t.replace_with(new)
    # remove leaves left empty, bottom-up, a few passes
    for _ in range(6):
        for e in soup.find_all(['p', 'li', 'dd', 'h3', 'h2', 'span', 'b', 'div', 'td', 'blockquote', 'dt', 'summary', 'a']):
            if e.name == 'a' and e.find('h3') is None and e.get_text(strip=True):
                continue
            if not e.get_text(strip=True) and not e.find(['img', 'svg', 'input', 'select', 'textarea', 'iframe', 'i', 'br']):
                e.decompose()
        # a definition whose term lost its description, a question without an answer
        for tm in soup.select('.tm, .gt'):
            if not tm.find('dd'):
                tm.decompose()
        for q in soup.select('details.q'):
            if not q.find('p'):
                q.decompose()
        for c in soup.select('.cardx, .oc, .rc, .tile, .ucd, .pc, .ig, .tm, .pq, .pnum'):
            if not c.find(['h3', 'dt', 'p', 'blockquote', 'li']) or not c.get_text(strip=True):
                c.decompose()
        for row in soup.select('table tr'):
            cells = row.find_all(['td', 'th'])
            if cells and all(not x.get_text(strip=True) for x in cells[1:]):
                row.decompose()


def section_has_body(sec):
    w = sec.select_one('.wrap') or sec
    for k in w.find_all(recursive=False):
        cls = k.get('class') or []
        if k.name in ('h2', 'span') or 'eyebrow' in cls or 'lede' in cls:
            continue
        if k.get_text(strip=True) or k.find(['img', 'svg', 'form', 'table']):
            return True
    return False


def relink(soup):
    for a in soup.find_all('a'):
        u = a.get('data-u')
        if u is None:
            hr = a.get('href', '')
            if hr.startswith('http') or hr.startswith('#') or hr.startswith('mailto'):
                continue
            a['href'] = '#'
            continue
        h = href_for(u)
        for k in ('data-u', 'data-ph', 'data-st'):
            del a[k]
        if h is None:
            a.name = 'div'
            del a['href']
            a['class'] = (a.get('class') or []) + ['mk-post']
        else:
            a['href'] = h
        if a.get('style', '').strip() == 'color:var(--red)':
            del a['style']


def btns(fragment_soup, dark=False):
    for b in fragment_soup.select('.btn'):
        cls = b.get('class', [])
        pri = 'pri' in cls
        b['class'] = ['btn', ('btn-white' if dark else 'btn-ink') if pri else ('btn-ghost')]
        txt = b.get_text(' ', strip=True).replace('→', '').strip()
        b.clear()
        b.append(BeautifulSoup(txt + (' {{AR}}' if pri else ''), 'html.parser'))


def hero(sec):
    crumbs = []
    for el in sec.select('nav.crumb > *'):
        if 'sep' in (el.get('class') or []):
            continue
        t = el.get_text(' ', strip=True)
        if el.name == 'a':
            hr = el.get('href') or '#'
            crumbs.append(f'<a href="{"index.html" if t == "Revolte" else hr}">{"Home" if t == "Revolte" else H.escape(t)}</a>')
        else:
            crumbs.append(f'<span>{H.escape(t)}</span>')
    h1 = sec.find('h1')
    title = h1.get_text(' ', strip=True) if h1 else ''
    sub = sec.select_one('p.sub')
    cta = sec.select_one('.cta')
    out = '<nav aria-label="Breadcrumb" class="x-crumb">' + '<span>›</span>'.join(crumbs) + '</nav>'
    out += f'<h1 class="x-dh1 mk-h1">{H.escape(title)}<span class="fs">.</span></h1>'.replace('.<span class="fs">.</span>', '<span class="fs">.</span>')
    if sub and sub.get_text(strip=True):
        out += f'<p class="pg-lede">{sub.decode_contents()}</p>'
    if cta and cta.find('a'):
        c = BeautifulSoup(str(cta), 'html.parser')
        btns(c)
        out += '<div class="pg-ctas">' + ''.join(str(a) for a in c.find_all('a')) + '</div>'
    return f'<section class="pg-hero"><div class="wrap"><div class="pg-hero__t">{out}</div></div></section>', title


def faq(sec):
    items = []
    for q in sec.select('details.q'):
        s = q.find('summary')
        p = q.find('p')
        if s and p:
            items.append('{{Q|' + s.get_text(' ', strip=True).replace('|', '/') + '|' + p.decode_contents().replace('|', '/') + '}}')
    if not items:
        return ''
    h2 = sec.find('h2')
    head = h2.get_text(' ', strip=True) if h2 else 'Frequently asked questions'
    return (f'<section class="pg-sec pg-paper mk mk-faq"><div class="wrap"><span class="pg-eb">FAQ</span><h2>{H.escape(head)}</h2>'
            f'<div class="pg-qs rv">{"".join(items)}</div></div></section>')


def close(sec):
    h2 = sec.find('h2')
    t = h2.decode_contents() if h2 else 'Bring AI execution to your engineering team'
    t = re.sub(r'<br\s*/?>', ' ', t).strip()
    return ('<section class="close pg-close"><div class="wrap">'
            f'<h2 class="rv">{t}<span class="fs">.</span></h2>'
            '<div class="pg-ctas pg-ctas--c rv"><a class="btn btn-white" href="start.html">Start free {{AR}}</a>'
            '<a class="btn btn-ghost" href="demo.html">Book a demo </a></div></div></section>')


DARK = {'dark', 'band', 'sol'}


def convert(path, u):
    raw = path.read_text()
    soup = BeautifulSoup(raw, 'html.parser')
    title = (soup.title.get_text() if soup.title else '').strip()
    md = soup.find('meta', attrs={'name': 'description'})
    desc = clean_text(md['content']) if md else ''
    main = soup.find('main')
    relink(main)
    if u.startswith('/pricing'):
        pricing_fix(main)
    scrub(main)
    for q in main.select('details.q'):
        q['class'] = ['mkq']
    for e in main.select('.qs.acc'):
        e['class'] = ['mkqs']
    for e in main.select('.filters'):
        e.decompose()
    for post in main.select('.mk-post'):
        if not u.startswith('/blog'):
            post.decompose()
            continue
        for mt in post.select('.mt'):
            mt.decompose()
    for b in main.select('.mt b'):
        if b.get_text(strip=True).rstrip('›→ ').strip() in ('Brief', 'Open', 'Read'):
            b.decompose()
    for sec in main.select('section.ns'):
        for pp in sec.select('a.nsb p'):
            pp.decompose()
    for h in main.find_all('h2'):
        if h.get_text(strip=True) == 'Filter the plan':
            h.string = 'All articles'
    out = []
    h1t = ''
    for sec in main.find_all('section', recursive=False):
        cls = sec.get('class') or []
        if 'hero' in cls:
            s, h1t = hero(sec)
            out.append(s)
            continue
        if 'faq' in cls:
            out.append(faq(sec))
            continue
        if 'close' in cls:
            out.append(close(sec))
            continue
        if not section_has_body(sec):
            continue
        if u == '/changelog' and 'ns' not in cls:
            continue  # entries in the mock are not real releases
        dark = bool(DARK & set(cls))
        base = ['pg-sec'] + (['dark'] if dark else (['pg-paper'] if 'alt' in cls else [])) + ['mk'] + ['mk-' + c for c in cls if c not in ('alt',)]
        btns(sec, dark)
        for e in sec.select('.eyebrow'):
            e['class'] = ['pg-eb']
        for e in sec.select('p.lede'):
            e['class'] = ['pg-lede']
        for e in sec.find_all(style=True):
            st = e['style']
            if 'margin-top:14px' in st and e.name == 'h2':
                del e['style']
        sec['class'] = base
        if sec.get('style'):
            del sec['style']
        out.append(str(sec))
    body = '\n\n'.join(o for o in out if o)
    if 'class="close' not in body:
        body += '\n\n' + close(BeautifulSoup('<section></section>', 'html.parser'))
    name = name_for(u)
    title = re.sub(r'\s*\|\s*Revolte$', '', title).strip() or h1t
    meta = (f'<!--\ntitle: {title} | Revolte\ndescription: {H.escape(desc, quote=True)}\n'
            f'parts: css/mock.css\nphoto: {photo_for(u)}\n-->\n')
    return name, meta + f'<main class="pg ax mkp" id="p-{name}">\n\n' + body + '\n\n</main>\n'


def photo_for(u):
    p = u.strip('/').split('/')[0]
    return {'pricing': 'delivery-intelligence', 'enterprise': 'governance', 'trust-center': 'governance',
            'workflows': 'workflows', 'blog': 'context-studio', 'guides': 'context-studio',
            'glossary': 'solutions', 'platform': 'integrations', 'customers': 'why-revolte',
            'about': 'why-revolte', 'manifesto': 'why-revolte', 'compare': 'compare',
            'industries': 'idp', 'changelog': 'harness', 'contact': 'platform', 'demo': 'platform',
            'start': 'platform'}.get(p, 'platform')


def pages():
    for f in sorted(MOCK.rglob('index.html')):
        rel = f.parent.relative_to(MOCK).as_posix()
        u = '/' if rel == '.' else '/' + rel
        top = u.strip('/').split('/')[0]
        if u == '/' or top.startswith('r-') or u in SKIP:
            continue
        if top == 'blog' and len(u.strip('/').split('/')) == 2:
            continue
        if '/' + u.strip('/') in EXIST:
            continue
        yield f, u


if __name__ == '__main__':
    n = 0
    built = []
    for f, u in pages():
        name, src = convert(f, u)
        (ROOT / 'src' / f'{name}.html').write_text(src)
        built.append(name)
        n += 1
    (ROOT / 'tools' / 'mock_pages.txt').write_text('\n'.join(built) + '\n')
    print('imported', n)
