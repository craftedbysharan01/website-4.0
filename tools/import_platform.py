#!/usr/bin/env python3
"""One-time import of the six Platform sub-pages from the Platform artifact.

Reads the artifact's saved HTML, drops everything internal (notes, VERIFY flags,
the self-review page), maps its sections onto the site's page framework and
writes src/<slug>.html. Its product-surface components keep their structure
under an `a-` class prefix, and css/parts.css re-skins them in the site's
type, colour and radius.

After this import, src/*.html is the source of truth; edit those, not this.
Usage: python3 tools/import_platform.py <artifact.html>
"""
import re, sys
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString

ROOT = Path(__file__).resolve().parent.parent

PAGES = {  # artifact page id -> (slug, title, description)
    'workflows': ('workflows-and-agents', 'AI Workflows and Agents: Workflow Studio and saved agents | Revolte',
                  'Turn engineering work into governed AI workflows. Start from a template, shape it in Workflow Studio and save it as an agent your whole team can run.'),
    'context-studio': ('context-studio', 'Context Studio: codebase context for AI agents | Revolte',
                       'Manage what your agents know at four levels, from organisation-wide rules to a single workflow, so every run is grounded in your codebase.'),
    'harness': ('harness', 'Revolte Harness: the runtime for long-running agents | Revolte',
                'A scoped sandbox for every run, in Revolte Cloud, your cloud or locally, removed when the run ends.'),
    'idp': ('idp', 'IDP and Platform: golden paths for AI workflows | Revolte',
            'Publish workflows as golden paths, control who runs what, and keep one record of every run.'),
    'governance': ('governance', 'Governance: approvals, audit and evidence for AI engineering | Revolte',
                   'Named approvals, scoped permissions, a full audit trail, and work that closes only on evidence.'),
    'delivery-intelligence': ('delivery-intelligence', 'Delivery Intelligence: measure what AI engineering returns | Revolte',
                              'Outcome, quality, time and cost per workflow and team, so you know what AI returns.'),
}
FILE = {k: v[0] + '.html' for k, v in PAGES.items()}
FILE['platform'] = 'platform.html'

KEEP = {'wrap', 'mono', 'btn', 'dark', 'rv'}


def prefix_classes(root):
    for t in [root] + root.find_all(True):
        if t.get('class'):
            t['class'] = [c if (c in KEEP or c.startswith(('pg-', 'btn-'))) else 'a-' + c for c in t['class']]


def frag(soup, html):
    return BeautifulSoup(html, 'html.parser')


def convert(page_id, src):
    soup = BeautifulSoup(src, 'html.parser')
    main = soup.find(id='p-' + page_id)
    for t in main.select('.note,.flag'):
        t.decompose()

    out = []
    for sec in main.find_all('section', recursive=False):
        cls = sec.get('class', [])
        wrap = sec.find('div', class_='wrap')
        if 'hero' in cls:
            out.append(hero(sec))
        elif wrap and 'closebar' in wrap.get('class', []):
            out.append(closing(sec))
        elif sec.find('div', class_='qa'):
            out.append(faq(sec))
        else:
            out.append(band(sec, cls))
    return '\n\n'.join(out)


def links(node):
    for a in node.find_all('a'):
        txt = a.get_text(' ', strip=True)
        href = a.get('href', '')
        if txt.startswith(('Start free', 'Book a demo', 'Talk to')):
            a['href'] = '#'
        elif href.startswith('#') and href[1:] in FILE:
            a['href'] = FILE[href[1:]]


def buttons(node, light_primary=False):
    for a in node.select('a.btn'):
        c = a['class']
        prim = 'pri' in c
        a['class'] = ['btn', ('btn-white' if light_primary else 'btn-ink') if prim else 'btn-ghost']
        t = a.get_text().replace('→', '').strip()
        a.clear()
        a.append(t + ' ')
        if prim or t.startswith('Next'):
            a.append(BeautifulSoup('{{AR}}', 'html.parser'))


def eyebrows(node):
    for e in node.select('div.eb'):
        e.name = 'span'
        e['class'] = ['mono', 'pg-eb']


def h1fix(h1):
    for em in h1.find_all('em'):
        em.unwrap()
    s = str(h1)
    s = re.sub(r'\.\s*</h1>$', '<span class="fs">.</span></h1>', s)
    return s


def hero(sec):
    links(sec); buttons(sec); eyebrows(sec)
    split = sec.select_one('.split')
    if split is None:  # text first, then a full-width surface below
        w = sec.select_one('.wrap')
        kids = w.find_all(recursive=False)
        cut = next(i for i, k in enumerate(kids) if 'ctas' in (k.get('class') or [])) + 1
        left = BeautifulSoup('<div></div>', 'html.parser').div
        for k in kids[:cut]:
            left.append(k.extract())
        h1 = left.find('h1'); h1.attrs.pop('style', None)
        h1.replace_with(BeautifulSoup(h1fix(h1), 'html.parser'))
        for p in left.select('p.lede'):
            p['class'] = ['pg-lede']
        for c in left.select('div.ctas'):
            c['class'] = ['pg-ctas']
        rest = w.find_all(recursive=False)
        for r in rest:
            prefix_classes(r)
        return ('<section class="pg-hero pg-hero--sub pg-hero--wide">\n  <div class="bg plate p-sand" aria-hidden="true"></div>\n  <div class="wrap">\n'
                f'    <div class="pg-hero__t">{"".join(str(x) for x in left.contents)}</div>\n'
                f'    <div class="pg-hero__v">{"".join(str(r) for r in rest)}</div>\n  </div>\n</section>')
    cols = split.find_all('div', recursive=False)
    left, right = cols[0], cols[1]
    h1 = left.find('h1')
    h1.replace_with(BeautifulSoup(h1fix(h1), 'html.parser'))
    for p in left.select('p.lede'):
        p['class'] = ['pg-lede']
    for c in left.select('div.ctas'):
        c['class'] = ['pg-ctas']
    rest = [x for x in sec.select_one('.wrap').find_all(recursive=False) if x is not split]
    prefix_classes(right)
    for r in rest:
        prefix_classes(r)
    lhtml = ''.join(str(x) for x in left.contents)
    return ('<section class="pg-hero pg-hero--sub">\n  <div class="bg plate p-sand" aria-hidden="true"></div>\n  <div class="wrap">\n'
            f'    <div class="pg-hero__g">\n      <div class="pg-hero__t">{lhtml}</div>\n'
            f'      <div class="pg-hero__v">{"".join(str(x) for x in right.contents)}</div>\n    </div>\n'
            + ''.join(str(r) for r in rest) + '\n  </div>\n</section>')


def band(sec, cls):
    links(sec); buttons(sec); eyebrows(sec)
    for p in sec.select('p.lede'):
        p['class'] = ['pg-lede']
    prefix_classes(sec)
    sec.name = 'section'
    new = ['pg-sec']
    if 'g' in cls:
        new.append('pg-paper')
    if 'dk' in cls:
        new.append('dark')
    sec['class'] = new
    return str(sec)


def faq(sec):
    title = sec.find('h2').get_text(strip=True)
    items = []
    for d in sec.select('.qa>div'):
        q = d.find('h3').get_text(strip=True)
        a = ''.join(str(x) for x in d.find('p').contents)
        items.append(f'      {{{{Q|{q}|{a}}}}}')
    return ('<section class="faq pg-faq" id="faq">\n  <div class="wrap g">\n'
            f'    <div class="l rv"><span class="mono">FAQ</span><h2>{title}</h2></div>\n'
            '    <div class="pg-qs rv">\n' + '\n'.join(items) + '\n    </div>\n  </div>\n</section>')


def closing(sec):
    links(sec); buttons(sec, light_primary=True)
    h2 = sec.find('h2')
    t = h2.decode_contents().strip()
    t = re.sub(r'\.$', '<span class="fs">.</span>', t)
    ctas = ''.join(str(a) for a in sec.select('a'))
    return ('<section class="close plate p-field pg-close">\n  <div class="wrap">\n'
            f'    <h2 class="rv">{t}</h2>\n    <div class="pg-ctas pg-ctas--c rv">{ctas}</div>\n  </div>\n</section>')


def main():
    src = Path(sys.argv[1]).read_text()
    for pid, (slug, title, desc) in PAGES.items():
        body = convert(pid, src)
        body = body.replace('background:#E8FAA3', 'background:var(--mint)')
        out = (f'<!--\ntitle: {title}\ndescription: {desc}\nscript: js/platform.js\n-->\n'
               f'<main class="pg ax">\n\n{body}\n\n</main>\n')
        (ROOT / 'src' / f'{slug}.html').write_text(out)
        print('wrote', slug, len(out))


if __name__ == '__main__':
    main()
