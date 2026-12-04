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

# Pages that exist so far. Nav and footer links point at these; the rest stay "#".
PAGES = {
    'platform': 'platform.html',
    'workflows-and-agents': 'workflows-and-agents.html',
    'context-studio': 'context-studio.html',
    'harness': 'harness.html',
    'idp': 'idp.html',
    'governance': 'governance.html',
    'delivery-intelligence': 'delivery-intelligence.html',
}
# Nav and footer labels that lead to each page.
NAV = {
    'workflows-and-agents': ['AI Workflows & Agents', 'Workflows, agents and templates'],
    'context-studio': ['Context Studio', 'Context Management'],
    'harness': ['Revolte Harness', 'Harness'],
    'idp': ['Revolte IDP & Platform', 'IDP and Platform'],
    'governance': ['Governance'],
    'delivery-intelligence': ['Delivery Intelligence'],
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


def build(name):
    src = (ROOT / 'src' / f'{name}.html').read_text()
    meta = dict(re.findall(r'^(\w+):\s*(.+)$', src[:src.index('-->')], re.M))
    body = src[src.index('-->') + 3:].strip()
    header, footer, logos = chrome()
    header, footer = wire(header, footer)
    body = body.replace('{{AR}}', AR).replace('{{LOGOS}}', logos)
    body = re.sub(r'\{\{Q\|(.+?)\|(.+?)\}\}', lambda m: faq_item(m.group(1), m.group(2)), body)
    body = section_heads(body)
    script = meta.get('script')
    # Pages on the v3 system name their stylesheet; older pages keep the pg-/a- sheets.
    sheets = [meta['css']] if meta.get('css') else ['css/page.css', 'css/parts.css', 'css/look.css']
    styles = '\n'.join(f'<link rel="stylesheet" href="{h}">' for h in sheets)
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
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
<script src="js/menu.js"></script>
{f'<script src="{script}"></script>' if script else ''}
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
