#!/usr/bin/env python3
"""Build the inner pages from src/*.html.

Each src page is the page body plus a header comment (title, description,
script). The shared header, footer and customer logos are taken from
index.html, so every page carries the same chrome as the homepage.

Run from the repo root: python3 tools/build_pages.py
"""
import re, sys
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent

# Every page in src/ becomes <stem>.html at the root. Nav and footer labels that lead to each page:
PAGES = {f.stem: f.stem + '.html' for f in sorted((ROOT / 'src').glob('*.html'))}
NAV = {
    'workflows-and-agents': ['AI Workflows & Agents', 'Workflows, agents and templates'],
    'context-studio': ['Context Studio', 'Context Management'],
    'harness': ['Revolte Harness', 'Harness'],
    'idp': ['Revolte IDP & Platform', 'IDP and Platform'],
    'governance': ['Governance'],
    'delivery-intelligence': ['Delivery Intelligence'],
    'integrations': ['Integrations'],
    'solutions-plan-and-specify': ['Plan & specify', 'Plan and specify'],
    'solutions-forward-engineering': ['Forward engineering'],
    'solutions-quality-engineering': ['Quality engineering'],
    'solutions-non-functional-assurance': ['Security & compliance', 'Non-functional assurance'],
    'solutions-modernisation-and-migration': ['Modernisation & migration', 'Modernisation and migration'],
    'solutions-fleet-operations': ['Fleet operations'],
    'solutions-run-and-operate': ['Run & operate', 'Run and operate'],
    'solutions-one-off-assessments': ['Architecture & code reviews', 'One-off assessments'],
    'workflows': ['Workflows', 'Workflow library'],
    'why-revolte': ['Engineering leaders'],
    'enterprise': ['Enterprise'],
    'pricing': ['Pricing'],
    'guides': ['Guides'],
    'customers': ['Customers', 'Customer stories'],
    'blog': ['Blog', 'Flagship series'],
    'changelog': ['Changelog'],
    'trust-center': ['Trust Center'],
    'manifesto': ['Manifesto'],
    'about': ['About'],
    'contact': ['Contact', 'Careers'],
    'privacy': ['Privacy'],
    'terms': ['Terms'],
    'why-revolte-developers': ['Developers', 'Engineers and QE'],
    'why-revolte-security': ['Security teams', 'Security and compliance'],
    'roles-platform-engineers': ['Platform teams'],
    'glossary': ['Glossary'],
    'compare': ['Compare'],
}

AR = ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" '
      'stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14" /> <path d="m12 5 7 7-7 7" /></svg>')
PLUS = ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" '
        'stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14" /> <path d="M12 5v14" /></svg>')


def chrome():
    html = (ROOT / 'index.html').read_text()
    header = html[html.index('<header class="nav"'):html.index('</header>') + 9]
    footer = html[html.index('<footer'):html.index('</footer>') + 9]
    soup = BeautifulSoup(html, 'html.parser')
    logos = ''.join(str(c) for c in soup.select_one('main .hero .trust').find_all(recursive=False))
    return header, footer, logos


def link(fragment, label, href):
    """Point the first <a> whose text starts with label at href."""
    soup = BeautifulSoup(fragment, 'html.parser')
    for a in soup.find_all('a'):
        t = a.get_text(' ', strip=True)
        if t == label or t.startswith(label + ' '):
            a['href'] = href
            break
    return str(soup)


def wire(header, footer):
    header = header.replace('class="logo" href="#"', 'class="logo" href="index.html"', 1)
    # Enterprise used to lead to the leaders page; Manifesto used to lead to the platform overview
    for frag in ('header', 'footer'):
        pass
    header = re.sub(r'href="why-revolte\.html"(>\s*Enterprise\s*<)', r'href="enterprise.html"\1', header)
    footer = re.sub(r'href="why-revolte\.html"(>\s*Enterprise\s*<)', r'href="enterprise.html"\1', footer)
    header = re.sub(r'<a([^>]*?)href="platform\.html"([^>]*)>(\s*(?:<[^>]+>\s*)*Manifesto)', r'<a\1href="manifesto.html"\2>\3', header)
    footer = footer.replace('href="#">Overview<', f'href="{PAGES["platform"]}">Overview<', 1)
    # The Platform mega menu's feature card leads to the platform overview.
    header = header.replace('<a class="mfeat" href="#">', f'<a class="mfeat" href="{PAGES["platform"]}">', 1)
    for slug, labels in NAV.items():
        for lab in labels:
            header = link_all(header, lab, PAGES[slug])
            footer = link_all(footer, lab, PAGES[slug])
    return header, footer


def link_all(fragment, label, href):
    soup = BeautifulSoup(fragment, 'html.parser')
    for a in soup.find_all('a', href='#'):
        if 'mfeat' in (a.get('class') or []):
            continue
        b = a.find('b')
        t = (b.get_text(' ', strip=True) if b else a.get_text(' ', strip=True))
        if t == label:
            a['href'] = href
    return str(soup)


def faq_item(q, a):
    return (f'<div class="q"><button type="button" aria-expanded="false">{q}{PLUS}</button>'
            f'<div class="a" role="region"><p>{a}</p></div></div>')


def section_heads(body):
    """Group a section's eyebrow, heading and lede into one head block."""
    soup = BeautifulSoup(body, 'html.parser')
    for w in soup.select('section.pg-sec > .wrap'):
        kids = [k for k in w.children if getattr(k, 'name', None)]
        if len(kids) < 2 or kids[0].name != 'span' or 'pg-eb' not in (kids[0].get('class') or []) or kids[1].name != 'h2':
            continue
        take = kids[:2]
        if len(kids) > 2 and kids[2].name == 'p' and 'pg-lede' in (kids[2].get('class') or []):
            take.append(kids[2])
        head = soup.new_tag('div', attrs={'class': 'pg-h2' + (' has-lede' if len(take) == 3 else '')})
        take[0].insert_before(head)
        left = soup.new_tag('div')
        head.append(left)
        for t in take[:2]:
            left.append(t.extract())
        if len(take) == 3:
            head.append(take[2].extract())
    return str(soup)


# Photographs, one per page (assets/img/<slug>.jpg). Plates and chapters on a page cycle through
# its own photograph first, then the others, so every page has its own colour.
IMGS = ['platform', 'workflows-and-agents', 'context-studio', 'harness', 'idp', 'governance',
        'delivery-intelligence', 'solutions', 'integrations', 'workflows', 'compare', 'why-revolte']


def img_for(name):
    return name if name in IMGS else 'platform'


def pool(name):
    own = img_for(name)
    rest = [i for i in IMGS if i != own]
    k = IMGS.index(own)
    return [own] + rest[k:] + rest[:k]


def ph(slug):
    return f'<div class="x-ph" style="background-image:url(assets/img/tx-{slug}.jpg)" aria-hidden="true"></div>'


RV_NAV = [('plusc', 'New workflow'), ('box', 'Create application'), ('tpl', 'Workflow templates'), ('folder', 'Projects'),
          ('doc', 'Context'), ('plug', 'Integrations'), ('cpu', 'Models'), ('bot', 'Agents'), ('server', 'Environments')]


def rv_side(arg):
    """Revolte app sidebar (Figma SB/R screens). arg: 'Active nav|chat-or-workflows|active project row'."""
    active, mode, proj = (arg.split('|') + ['', '', ''])[:3]
    nav = ''.join(f'<div class="rv-nav{" on" if l == active else ""}"><svg class="i"><use href="#i-{i}"/></svg>{l}'
                  + ('<span class="new">New</span>' if l == 'Context' else '') + '</div>' for i, l in RV_NAV)
    rows = ['RW-001 · Add account lockout', 'RW-002 · Review every PR'] if mode != 'chat' else ['Webhook delivery dashboard', 'Upgrade to Next.js 15']
    pr = ''.join(f'<div class="rv-proj{" on" if r.startswith(proj) and proj else ""}">{r}</div>' for r in rows)
    seg = ('<i class="on">Chat</i><i>Workflows</i>' if mode == 'chat' else '<i>Chat</i><i class="on">Workflows</i>')
    return (f'<aside class="rv-side"><div class="rv-logo"><b><svg><use href="#i-mark"/></svg>Revolte</b>'
            f'<span><svg class="i"><use href="#i-inbox"/></svg><svg class="i"><use href="#i-panel"/></svg><svg class="i"><use href="#i-search"/></svg></span></div>'
            f'<div class="rv-seg">{seg}</div>{nav}<div class="rv-cap">Projects</div>'
            f'<div class="rv-nav"><svg class="i"><use href="#i-folder"/></svg>PAMS</div>{pr}'
            f'<div class="rv-user"><span class="rv-av">JH</span>James Hall <em>Team plan</em></div></aside>')


UI = ROOT / 'ui'


def ui_overrides(body, name):
    """ui/<name>.html holds hand-built product screens: a data-slot="hero" block replaces the
    hero visual, and <section data-sec="N"> replaces the Nth top-level section of main."""
    f = UI / f'{name}.html'
    if not f.exists():
        return body
    ui = BeautifulSoup(re.sub(r'\{\{SIDE:([^}]*)\}\}', lambda m: rv_side(m.group(1)), f.read_text()), 'html.parser')
    soup = BeautifulSoup(body, 'html.parser')
    main = soup.find('main')
    secs = main.find_all('section', recursive=False)
    for rep in ui.select('section[data-sec]'):
        i = int(rep['data-sec'])
        del rep['data-sec']
        secs[i].replace_with(BeautifulSoup(str(rep), 'html.parser'))
    hero = ui.select_one('[data-slot=hero]')
    if hero is not None:
        v = soup.select_one('section.pg-hero .pg-hero__v')
        if v is None and soup.select_one('section.pg-hero') is not None:
            v = soup.new_tag('div', attrs={'class': 'pg-hero__v'})
            soup.select_one('section.pg-hero').append(v)
        if v is not None:
            v.clear()
            v.append(BeautifulSoup('<div class="x-app">' + hero.decode_contents() + '</div>', 'html.parser'))
    sp = UI / '_sprite.html'
    if sp.exists():
        main.insert(0, BeautifulSoup(sp.read_text(), 'html.parser'))
    return str(soup)


def v4(body, name, photo=None):
    """Lay a page out in system v4: photo hero, product views on photo plates, photo chapters."""
    soup = BeautifulSoup(body, 'html.parser')
    imgs = pool(photo or name)
    nxt = iter(imgs[1:] * 4)
    hero = soup.select_one('section.pg-hero')
    if hero:
        t = hero.select_one('.pg-hero__t')
        v = hero.select_one('.pg-hero__v')
        text = ''.join(str(c) for c in t.contents) if t else ''
        vis = ''.join(str(c) for c in v.contents) if v else ''
        app = 'x-app' in vis
        new = (f'<section class="pg-hero{" x-hero-app" if app else ""}">{ph(imgs[0])}<div class="x-wash" aria-hidden="true"></div>'
               f'<div class="wrap"><div class="pg-hero__t">{text}</div></div></section>')
        if vis.strip():
            if app:
                new += f'<div class="x-stage x-dk"><div class="wrap"><div class="x-shot x-rise">{vis}</div></div></div>'
            else:
                new += (f'<div class="x-stage"><div class="wrap"><div class="x-plate x-rise">{ph(imgs[0])}'
                        f'<div>{vis}</div></div></div></div>')
        hero.replace_with(BeautifulSoup(new, 'html.parser'))
    for sec in soup.select('section.pg-sec.dark'):
        sec.insert(0, BeautifulSoup(ph(next(nxt)) + '<div class="x-wash" aria-hidden="true"></div>', 'html.parser'))
    for sf in soup.select('section.pg-sec:not(.dark) .a-sf'):
        if sf.find_parent(class_='x-plate') or sf.find_parent(class_='a-sf'):
            continue
        sibs = [c for c in sf.parent.find_all(recursive=False) if 'a-sf' in (c.get('class') or [])]
        if len(sibs) > 1:
            continue
        wrap = soup.new_tag('div', attrs={'class': 'x-plate x-rise'})
        sf.insert_before(wrap)
        wrap.append(BeautifulSoup(ph(next(nxt)), 'html.parser'))
        inner = soup.new_tag('div')
        wrap.append(inner)
        inner.append(sf.extract())
        nx = wrap.find_next_sibling()
        if nx is not None and 'a-illu' in (nx.get('class') or []):
            inner.append(nx.extract())
    # every explaining window card gets a title bar (for the macOS window controls)
    for sf in soup.select('main .a-sf'):
        first = next((c for c in sf.children if getattr(c, 'name', None)), None)
        if first is None or 'a-sfh' not in (first.get('class') or []):
            sf.insert(0, BeautifulSoup('<div class="a-sfh x-tl-only"></div>', 'html.parser'))
    # no 'illustrative' captions anywhere on the site
    for e in soup.select('.a-illu'):
        e.decompose()
    for e in soup.find_all(['p', 'div', 'span', 'small']):
        t = e.get_text(' ', strip=True)
        if t.lower().startswith('illustrative') and len(t) < 90 and not e.find(['div', 'table', 'ul']):
            e.decompose()
    for c in soup.select('section.close'):
        c.insert(0, BeautifulSoup(ph('why-revolte') + '<div class="x-wash" aria-hidden="true"></div>', 'html.parser'))
    return str(soup)


_CH = None


def build(name):
    src = (ROOT / 'src' / f'{name}.html').read_text()
    meta = dict(re.findall(r'^(\w+):[ \t]*(.*)$', src[:src.index('-->')], re.M))
    body = src[src.index('-->') + 3:].strip()
    global _CH
    if _CH is None:
        h, f, lg = chrome()
        h, f = wire(h, f)
        _CH = (h, f, lg)
    header, footer, logos = _CH
    body = body.replace('{{AR}}', AR).replace('{{LOGOS}}', logos)
    body = re.sub(r'\{\{Q\|(.+?)\|(.+?)\}\}', lambda m: faq_item(m.group(1), m.group(2)), body)
    body = section_heads(body)
    if name.startswith('solutions'):
        body = body.replace('<main class="', '<main class="x-nn ', 1)
    body = ui_overrides(body, name)
    body = v4(body, name, meta.get('photo'))
    script = meta.get('script')
    # Pages on the v3 system name their stylesheet; older pages keep the pg-/a- sheets.
    sheets = [meta['css']] if meta.get('css') else [meta.get('parts', 'css/parts.css'), 'css/x4.css', 'css/rv.css']
    styles = '\n'.join(f'<link rel="stylesheet" href="{h}">' for h in sheets)
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="{'#0c0d0f' if meta.get('css') else '#101113'}">
<title>{meta["title"]}</title>
<meta name="description" content="{meta["description"]}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Stack+Sans+Headline:wght@300;400&family=Geist+Mono:wght@400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/home.css">
<link rel="stylesheet" href="css/mobile.css">
{styles}
</head>
<body class="inner">
<a class="skip" href="#main">Skip to content</a>
{header}
<div id="main" tabindex="-1"></div>
{body}
{footer}
<script src="js/vendor/gsap.min.js"></script>
<script src="js/vendor/ScrollTrigger.min.js"></script>
<script src="js/site.js"></script>
{f'<script src="{script}"></script>' if script else ''}
{'' if script == 'js/inner.js' or meta.get('css') else '<script src="js/inner.js"></script>'}
{'<script src="js/rv.js"></script>' if 'rv-fit' in body else ''}
<script src="js/mobile.js"></script>
</body>
</html>
'''
    (ROOT / PAGES[name]).write_text(out)
    print('built', PAGES[name], len(out))


def wire_home():
    """Give the homepage the same working nav and footer links."""
    p = ROOT / 'index.html'
    html = p.read_text()
    header, footer, _ = chrome()
    h2, f2 = wire(header, footer)
    p.write_text(html.replace(header, h2, 1).replace(footer, f2, 1))


if __name__ == '__main__':
    for n in (sys.argv[1:] or PAGES):
        build(n)
    wire_home()
