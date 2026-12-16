#!/usr/bin/env python3
"""Import the eight v2 page artifacts into src/*.html.

The artifacts are the source of truth for copy and section order. This script keeps both,
and drops everything internal: the notes and VERIFY flags (approval only), the self-review
page, the draft header, sub-navigation and footer, and the hash router.

Each artifact's own component CSS becomes css/parts-<group>.css (classes get an a- prefix and
are scoped under .ax), so components keep their structure; system v4 (css/x4.css) restyles them.

Usage: python3 tools/import_artifacts.py <dir with platform.html, solutions.html, ...>
"""
import json, re, sys
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
import make_parts_css as mpc  # noqa: E402

# group -> {artifact page id: site file stem}. The first entry is the group's landing page.
FILES = {
    'platform': {'workflows': 'workflows-and-agents', 'context-studio': 'context-studio', 'harness': 'harness',
                 'idp': 'idp', 'governance': 'governance', 'delivery-intelligence': 'delivery-intelligence',
                 'platform': 'platform'},
    'solutions': {'solutions': 'solutions', 'plan-and-specify': 'solutions-plan-and-specify',
                  'forward-engineering': 'solutions-forward-engineering', 'quality-engineering': 'solutions-quality-engineering',
                  'non-functional-assurance': 'solutions-non-functional-assurance',
                  'modernisation-and-migration': 'solutions-modernisation-and-migration',
                  'fleet-operations': 'solutions-fleet-operations', 'run-and-operate': 'solutions-run-and-operate',
                  'one-off-assessments': 'solutions-one-off-assessments'},
    'integrations': {'integrations': 'integrations', 'github': 'integrations-github', 'jira': 'integrations-jira',
                     'figma': 'integrations-figma', 'aws': 'integrations-aws', 'google-cloud': 'integrations-google-cloud',
                     'mcp': 'integrations-mcp'},
    'workflows': {'library': 'workflows', 'triage-and-defect-resolution': 'workflows-triage-and-defect-resolution'},
    'compare': {'compare': 'compare', 'devin': 'compare-devin', 'factory': 'compare-factory', 'ona': 'compare-ona',
                'port': 'compare-port', 'claude-code': 'compare-claude-code', 'copilot': 'compare-copilot'},
    'why-revolte': {'enterprises': 'why-revolte', 'startups': 'why-revolte-startups',
                    'developers': 'why-revolte-developers', 'security': 'why-revolte-security'},
    'roles': {'platform-engineers': 'roles-platform-engineers', 'qa': 'roles-qa', 'sre': 'roles-sre',
              'architects': 'roles-architects', 'data-engineers': 'roles-data-engineers'},
    'glossary': {'glossary': 'glossary', 'ai-sdlc': 'glossary-ai-sdlc', 'ai-software-factory': 'glossary-ai-software-factory',
                 'agentic-sdlc': 'glossary-agentic-sdlc', 'ai-engineering-workflows': 'glossary-ai-engineering-workflows',
                 'context-engineering': 'glossary-context-engineering', 'long-running-agents': 'glossary-long-running-agents',
                 'agent-governance': 'glossary-agent-governance'},
}
# The platform overview is built by hand (src/platform.html) from the same copy.
SKIP = {('platform', 'platform')}
# Every artifact page id, site-wide, so cross-links between artifacts land on real pages.
LINK = {pid: stem for g in FILES.values() for pid, stem in g.items()}
LINK.update({'workflows-and-agents': 'workflows-and-agents', 'library': 'workflows', 'review': None})

# The most relevant photograph for each page (assets/img/<name>.jpg).
PHOTO = {
    'workflows-and-agents': 'workflows-and-agents', 'context-studio': 'context-studio', 'harness': 'harness',
    'idp': 'idp', 'governance': 'governance', 'delivery-intelligence': 'delivery-intelligence',
    'solutions': 'solutions', 'solutions-plan-and-specify': 'platform', 'solutions-forward-engineering': 'workflows-and-agents',
    'solutions-quality-engineering': 'workflows', 'solutions-non-functional-assurance': 'governance',
    'solutions-modernisation-and-migration': 'context-studio', 'solutions-fleet-operations': 'idp',
    'solutions-run-and-operate': 'harness', 'solutions-one-off-assessments': 'compare',
    'integrations': 'integrations', 'integrations-github': 'integrations', 'integrations-jira': 'idp',
    'integrations-figma': 'why-revolte', 'integrations-aws': 'solutions', 'integrations-google-cloud': 'delivery-intelligence',
    'integrations-mcp': 'integrations',
    'workflows': 'workflows', 'workflows-triage-and-defect-resolution': 'harness',
    'compare': 'compare', 'compare-devin': 'compare', 'compare-factory': 'workflows-and-agents', 'compare-ona': 'harness',
    'compare-port': 'idp', 'compare-claude-code': 'integrations', 'compare-copilot': 'context-studio',
    'why-revolte': 'why-revolte', 'why-revolte-startups': 'platform', 'why-revolte-developers': 'workflows-and-agents',
    'why-revolte-security': 'governance',
    'roles-platform-engineers': 'idp', 'roles-qa': 'workflows', 'roles-sre': 'harness', 'roles-architects': 'context-studio',
    'roles-data-engineers': 'delivery-intelligence',
    'glossary': 'context-studio', 'glossary-ai-sdlc': 'platform', 'glossary-ai-software-factory': 'workflows-and-agents',
    'glossary-agentic-sdlc': 'solutions', 'glossary-ai-engineering-workflows': 'workflows',
    'glossary-context-engineering': 'context-studio', 'glossary-long-running-agents': 'harness',
    'glossary-agent-governance': 'governance',
}

KEEP = {'wrap', 'mono', 'btn', 'dark', 'rv'}
DROP_CSS = {'header', 'nav', 'logo', 'btn', 'tg', 'note', 'flag', 'page', 'body', 'html', 'footer', 'rv',
            'subnav', 'hero', 'eb', 'lede', 'wrap', 'mono', 'pf', 'band', 'closebar', 'qa', 'crumb', 'dh1', 'defq'}


def prefix_classes(root):
    for t in [root] + root.find_all(True):
        if t.get('class'):
            t['class'] = [c if (c in KEEP or c.startswith(('pg-', 'btn-', 'x-'))) else 'a-' + c for c in t['class']]


def links(node, page_ids):
    for a in node.find_all('a'):
        href = a.get('href', '')
        txt = a.get_text(' ', strip=True)
        if txt.startswith(('Start free', 'Book a demo', 'Talk to', 'Book a ')):
            a['href'] = '#'
        elif href.startswith('#'):
            k = href[1:]
            if k in page_ids:          # an anchor on this page
                continue
            stem = LINK.get(k)
            a['href'] = f'{stem}.html' if stem else '#'


def buttons(node, light_primary=False):
    for a in node.select('a.btn'):
        c = a.get('class', [])
        prim = 'pri' in c
        a['class'] = ['btn', ('btn-white' if light_primary else 'btn-ink') if prim else 'btn-ghost']
        t = a.get_text().replace('→', '').strip()
        a.clear()
        a.append(t + ' ')
        if prim:
            a.append(BeautifulSoup('{{AR}}', 'html.parser'))


def plain(el):
    """Drop the artifact's one-italic-word accent: v8 headings are sans only."""
    for em in el.find_all('em'):
        em.unwrap()


def full_stop(html):
    return re.sub(r'\.(\s*)(</(?:p|h1|h2)>)$', r'<span class="fs">.</span>\1\2', html.strip())


def eyebrows(node):
    for e in node.select('div.eb, span.eb'):
        e.name = 'span'
        e['class'] = ['mono', 'pg-eb']


def hero(sec, page_ids):
    links(sec, page_ids); buttons(sec); eyebrows(sec)
    w = sec.select_one('.wrap')
    split = w.select_one(':scope > .split')
    if split is not None:
        cols = split.find_all('div', recursive=False)
        text_src, vis_src = cols[0], (cols[1] if len(cols) > 1 else None)
        after = [k for k in w.find_all(recursive=False) if k is not split]
        before = []
    else:
        kids = w.find_all(recursive=False)
        cut = next((i for i, k in enumerate(kids) if 'ctas' in (k.get('class') or [])), None)
        if cut is None:
            cut = next((i for i, k in enumerate(kids) if k.name in ('h1', 'p') and 'lede' in (k.get('class') or [])), 0)
        text_src = BeautifulSoup('<div></div>', 'html.parser').div
        for k in kids[:cut + 1]:
            text_src.append(k.extract())
        vis_src, after, before = None, w.find_all(recursive=False), []
    parts = []
    for k in list(text_src.find_all(recursive=False)):
        cls = k.get('class') or []
        if k.name == 'nav' and 'crumb' in cls:
            k['class'] = ['x-crumb']
            parts.append(str(k))
        elif k.name == 'h1' and 'eb' in cls:
            k['class'] = ['x-h1eb']
            k.attrs.pop('style', None)
            parts.append(str(k))
        elif k.name == 'h1':
            plain(k); k.attrs.pop('style', None)
            parts.append(full_stop(str(k)))
        elif 'dh1' in cls:
            plain(k); k.attrs.pop('style', None)
            k['class'] = ['x-dh1']
            parts.append(full_stop(str(k)))
        elif 'lede' in cls:
            k['class'] = ['pg-lede']
            parts.append(str(k))
        elif 'ctas' in cls:
            k['class'] = ['pg-ctas']
            parts.append(str(k))
        else:
            prefix_classes(k)
            parts.append(str(k))
    vis = ''
    if vis_src is not None:
        prefix_classes(vis_src)
        vis = ''.join(str(c) for c in vis_src.contents)
    out = ('<section class="pg-hero">\n  <div class="wrap">\n    <div class="pg-hero__t">' + ''.join(parts) + '</div>\n'
           + (f'    <div class="pg-hero__v">{vis}</div>\n' if vis.strip() else '') + '  </div>\n</section>')
    # what followed the hero inside it (definitions, problem pickers, logo bars) becomes its own paper band
    rest = [k for k in after if k.name]
    if rest:
        for r in rest:
            prefix_classes(r)
        out += ('\n\n<section class="pg-sec pg-paper x-after"><div class="wrap">'
                + ''.join(str(r) for r in rest) + '</div></section>')
    return out


def band(sec, cls, page_ids):
    links(sec, page_ids); buttons(sec); eyebrows(sec)
    for h in sec.find_all(['h2', 'h3']):
        plain(h)
    for p in sec.select('p.lede'):
        p['class'] = ['pg-lede']
    prefix_classes(sec)
    sec.name = 'section'
    new = ['pg-sec']
    if 'g' in cls:
        new.append('pg-paper')
    if 'dk' in cls:
        new.append('dark')
    keep_id = sec.get('id')
    sec.attrs = {'class': new}
    if keep_id:
        sec['id'] = keep_id
    return str(sec)


def faq(sec):
    title = sec.find('h2').get_text(strip=True)
    items = []
    for d in sec.select('.qa>div'):
        q = d.find('h3').get_text(strip=True)
        a = ''.join(str(x) for x in d.find('p').contents).strip()
        a = a.replace('|', '&#124;')
        items.append(f'      {{{{Q|{q}|{a}}}}}')
    return ('<section class="faq pg-faq" id="faq">\n  <div class="wrap g">\n'
            f'    <div class="l rv"><span class="mono">FAQ</span><h2>{title}</h2></div>\n'
            '    <div class="pg-qs rv">\n' + '\n'.join(items) + '\n    </div>\n  </div>\n</section>')


def closing(sec, page_ids):
    links(sec, page_ids); buttons(sec, light_primary=True)
    h2 = sec.find('h2')
    plain(h2)
    t = full_stop('<h2>' + h2.decode_contents().strip() + '</h2>')[4:-5]
    ctas = ''.join(str(a) for a in sec.select('a'))
    return ('<section class="close pg-close">\n  <div class="wrap">\n'
            f'    <h2 class="rv">{t}</h2>\n    <div class="pg-ctas pg-ctas--c rv">{ctas}</div>\n  </div>\n</section>')


def meta_from_notes(main):
    title = desc = None
    for n in main.select('.note'):
        txt = n.get_text(' ', strip=True)
        if txt.startswith('SEO'):
            m = re.search(r'Title:\s*(.+?)(?:\s*\(\d+\))?\s*·\s*Meta:\s*(.+?)(?:\s*\(\d+\))?\s*·\s*(?:Primary|Schema)', txt)
            if m:
                title, desc = m.group(1).strip(), m.group(2).strip()
    return title, desc


def convert(main):
    page_ids = {e['id'] for e in main.find_all(id=True)}
    title, desc = meta_from_notes(main)
    for t in main.select('.note, .flag'):
        t.decompose()
    ld = [s for s in main.find_all('script') if s.get('type') == 'application/ld+json']
    for s in main.find_all('script'):
        s.extract()
    out = []
    for sec in main.find_all('section', recursive=False):
        cls = sec.get('class', [])
        wrap = sec.find('div', class_='wrap')
        if 'hero' in cls:
            out.append(hero(sec, page_ids))
        elif wrap is not None and 'closebar' in (wrap.get('class') or []):
            out.append(closing(sec, page_ids))
        elif sec.select_one('.qa') is not None and len(sec.select('.qa>div')) >= 2 and sec.find('h2') and 'FAQ' in sec.get_text()[:80]:
            out.append(faq(sec))
        else:
            out.append(band(sec, cls, page_ids))
    body = '\n\n'.join(out)
    body = body.replace('background:#E8FAA3', 'background:rgba(61,214,140,.22)')
    jsonld = ''.join(f'\n<script type="application/ld+json">{s.string or ""}</script>' for s in ld)
    return title, desc, body, jsonld


def main():
    src = Path(sys.argv[1])
    for group, pages in FILES.items():
        raw = (src / f'{group}.html').read_text()
        soup = BeautifulSoup(raw, 'html.parser')
        if group != 'platform':
            css = '\n'.join(s.get_text() for s in soup.find_all('style'))
            css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
            mpc.DROP = DROP_CSS
            (ROOT / 'css' / f'parts-{group}.css').write_text(
                f'/* Components from the {group} artifact, scoped under .ax. Generated by tools/import_artifacts.py. */\n'
                + re.sub(r'\.ax #(p-[\w-]+)', r'.ax:where(#\1)', mpc.walk(css)) + '\n')
        for pid, stem in pages.items():
            if (group, pid) in SKIP:
                continue
            main_el = soup.find('main', id='p-' + pid)
            title, desc, body, jsonld = convert(main_el)
            if not title and group == 'platform':
                import import_platform as ip
                title, desc = ip.PAGES[pid][1], ip.PAGES[pid][2]
            title = title or f'{stem.replace("-", " ").title()} | Revolte'
            desc = desc or ''
            css_line = '' if group == 'platform' else f'parts: css/parts-{group}.css\n'
            out = (f'<!--\ntitle: {title}\ndescription: {desc}\n{css_line}photo: {PHOTO.get(stem, "platform")}\n'
                   f'script: js/platform.js\n-->\n<main class="pg ax" id="p-{pid}">\n\n{body}\n\n</main>{jsonld}\n')
            (ROOT / 'src' / f'{stem}.html').write_text(out)
            print('wrote', stem, len(out))


if __name__ == '__main__':
    main()
