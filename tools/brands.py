#!/usr/bin/env python3
"""Real logos and badges for every company, tool and certification named on a page.

Partha's standing rule (Dec 12): wherever a customer, tool, certification or badge is
named, show its real logo or badge, never the plain name.

Sources:
- customers: inline SVGs from the homepage logo strip (index.html .ox-logo), plus white PNGs
  in assets/logos/ taken from live revolte.ai/icons/ (Indium, Hedge Legal, Carbon One,
  Swimlab, HR Opal).
- tools: src/integration-logos.json (GitHub, Jira, Figma, AWS, Google Cloud, MCP),
  src/compare-logos.json (Copilot, Devin), src/tool-logos.json (official marks from the
  @iconify-json/logos and devicon packages).
- seals: the SOC 2 and GDPR seals from the site footer.
- recognition: TiE mark (assets/logos/tie.svg, from the homepage) and the Product Hunt cat.
"""
import json, re, itertools
from pathlib import Path

R = Path(__file__).resolve().parent.parent
_n = itertools.count(1)

CUST = json.load(open(R / 'src/customer-logos.json'))
INT = json.load(open(R / 'src/integration-logos.json'))
CMP = json.load(open(R / 'src/compare-logos.json'))
TOOL = json.load(open(R / 'src/tool-logos.json'))
PNG = {'Indium': ('indium', 479, 96), 'Hedge Legal': ('hedge-legal', 235, 88), 'Carbon One': ('carbon-one', 563, 96),
       'Swimlab': ('swimlab', 327, 96), 'HR Opal': ('hr-opal', 338, 96)}
MONO = {'Cursor', 'Okta', 'Anthropic', 'GitHub', 'Devin', 'MCP'}
INTK = {'GitHub': 'github', 'Jira': 'jira', 'Figma': 'figma', 'AWS': 'aws', 'Google Cloud': 'google-cloud', 'MCP': 'mcp'}
ALIAS = {'Mohawk Xchange': 'Mohawk', 'DCB': 'DCB Bank', 'GCP': 'Google Cloud', 'GitHub Copilot': 'Copilot',
         'Claude Code': 'Claude', 'HR Opal': 'HR Opal', 'Swimlab': 'Swimlab'}


def _uniq(svg):
    """Give every id inside an svg a unique suffix so copies on one page never clash."""
    k = next(_n)
    ids = re.findall(r'\bid="([^"]+)"', svg)
    for i in ids:
        svg = re.sub(r'(["#(])' + re.escape(i) + r'(["\)])', lambda m: f'{m.group(1)}{i}-b{k}{m.group(2)}', svg)
    return svg


def _svg(svg, name, cls):
    head, rest = svg.split('>', 1)
    head = re.sub(r'\s(aria-hidden|aria-label|role|class|width|height)="[^"]*"', '', head)
    svg = head.replace('<svg', f'<svg class="{cls}" role="img" aria-label="{name}"', 1) + '>' + rest
    return _uniq(svg)


def has(name):
    name = ALIAS.get(name, name)
    return name in CUST or name in PNG or name in INTK or name in TOOL or name in ('Copilot', 'Devin')


def logo(name, kind='tool'):
    """Return the logo markup for a name. kind 'cust' = customer wordmark (white), 'tool' = icon."""
    name = ALIAS.get(name, name)
    if name in CUST:
        c = CUST[name]
        return f'<span class="bl-c {c["k"].replace("cl", "").strip()}">{_svg(c["svg"], name, "bl-svg")}</span>'
    if name in PNG:
        f, w, h = PNG[name]
        return f'<img class="bl-img bl-{f}" src="assets/logos/{f}.png" alt="{name}" width="{w}" height="{h}" loading="lazy">'
    if name in INTK:
        s = INT[INTK[name]]
    elif name == 'Copilot':
        s = CMP['GitHub Copilot']
    elif name == 'Devin':
        s = CMP['Devin']
    else:
        s = TOOL[name]
    s = re.sub(r'fill="#252F3E"', 'fill="currentColor"', s, flags=re.I)  # AWS wordmark text follows the text colour
    if name in MONO:
        s = re.sub(r'fill="(#[0-9a-fA-F]{3,6}|black|#000000)"', 'fill="currentColor"', s)
        if 'fill=' not in s.split('>', 1)[0]:
            s = s.replace('<svg', '<svg fill="currentColor"', 1)
    return _svg(s, name, f'bl-t bl-t--{re.sub("[^a-z0-9]", "", name.lower())}')


_FOOT = None


def seal(name):
    """SOC 2 Type 2 or GDPR seal, copied from the site footer."""
    global _FOOT
    if _FOOT is None:
        s = open(R / 'index.html').read()
        _FOOT = re.findall(r'<svg class="seal".*?</svg>', s, re.S)
    for sv in _FOOT:
        if ('SOC 2' in name and 'SOC 2' in sv) or ('GDPR' in name and 'GDPR' in sv):
            return _uniq(sv.replace('class="seal"', 'class="seal bl-seal"', 1))
    raise KeyError(name)


def ph():
    """Product Hunt mark (same path as the homepage award chip), in its brand orange."""
    return '<svg class="bl-ph" viewBox="0 0 24 24" role="img" aria-label="Product Hunt"><circle cx="12" cy="12" r="11" fill="#fff"/><path fill="#DA552F" d="M13.604 8.4h-3.405V12h3.405c.995 0 1.801-.806 1.801-1.801 0-.993-.805-1.799-1.801-1.799zM12 0C5.372 0 0 5.372 0 12s5.372 12 12 12 12-5.372 12-12S18.628 0 12 0zm1.604 14.4h-3.405V18H7.801V6h5.804c2.319 0 4.2 1.88 4.2 4.199 0 2.321-1.881 4.201-4.201 4.201z"/></svg>'


def tie():
    return '<img class="bl-tie" src="assets/logos/tie-mark.svg" alt="TiE" width="92" height="70" loading="lazy">'


# ---------------------------------------------------------------- page pass
CUSTOMERS = ['Mohawk Xchange', 'Carbon One', 'HR Opal', 'Swimlab', 'Fiserv', 'Kaseya', 'DCB Bank', 'Mohawk', 'Lucid', 'Indium', 'Hedge Legal']
TOOLS = ['Google Cloud', 'GitHub', 'Jira', 'Figma', 'AWS', 'MCP', 'Slack', 'PagerDuty', 'ServiceNow', 'Datadog', 'Grafana',
         'New Relic', 'Selenium', 'Playwright', 'dbt', 'Snowflake', 'Claude', 'Okta', 'Cursor', 'Copilot', 'Devin']
_RX = re.compile(r'(?<![\w-])(' + '|'.join(re.escape(x) for x in CUSTOMERS + TOOLS + ['SOC 2 Type 2', 'SOC 2', 'GDPR']) + r')(?![\w-])')


def found(text):
    out = []
    for m in _RX.finditer(text):
        if m.group(1) not in out:
            out.append(m.group(1))
    return out


def mark(n):
    if n.startswith('SOC 2') or n == 'GDPR':
        return seal(n)
    return logo(n, 'cust' if n in CUSTOMERS else 'tool')


def _inline(el, soup):
    """Put the logo in front of each named tool, and swap a customer name for its wordmark."""
    for t in list(el.find_all(string=True)):
        if t.parent.name in ('svg', 'path', 'time', 'script', 'style') or not [n for n in found(t) if not (n.startswith('SOC 2') or n == 'GDPR')]:
            continue
        parts, last, html = [], 0, ''
        for m in _RX.finditer(t):
            n = m.group(1)
            if n.startswith('SOC 2') or n == 'GDPR':
                continue  # seals sit in trust strips and certification rows, not mid-sentence
            html += _esc(t[last:m.start()])
            if n in CUSTOMERS:
                html += f'<span class="bl-in bl-in--c">{mark(n)}</span>'
            else:
                html += f'<span class="bl-in">{mark(n)}{_esc(n)}</span>'
            last = m.end()
        html += _esc(t[last:])
        from bs4 import BeautifulSoup
        t.replace_with(*list(BeautifulSoup(html, 'html.parser').contents))


def _esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


INLINE = ['.au-win__t', '.au-tl span', '.au-cells b', '.au-kv dd', 'table td:first-child', 'table td', 'main h3', '.au-node p']


def brandify(html):
    """Run over a built page: every named customer, tool or certification gets its real logo or seal."""
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html, 'html.parser')
    main = soup.find('main')
    done = set()
    # trust strip under the hero: badges and cloud logos instead of tick marks
    for li in main.select('.au-trust li'):
        ns = found(li.get_text(' '))
        if not ns:
            continue
        ck = li.find('svg')
        marks = BeautifulSoup(''.join(mark(n) for n in ns), 'html.parser')
        if ck is not None:
            ck.replace_with(marks)
        else:
            li.insert(0, marks)
        li['class'] = li.get('class', []) + ['bl-has']
        done.add(id(li))
    # icon lists: the brand logos take the place of the generic icon
    for li in main.select('.au-list li'):
        ns = [n for n in found(li.get_text(' ')) if n not in ('SOC 2', 'SOC 2 Type 2', 'GDPR')]
        ic = li.select_one('.au-ic')
        if ns and ic is not None:
            ic.clear()
            ic.append(BeautifulSoup(''.join(mark(n) for n in ns[:3]), 'html.parser'))
            ic['class'] = ic.get('class', []) + ['bl-ic'] + (['bl-ic--n%d' % min(len(ns), 3)])
            done.add(id(li))
    # certification rows (b = "SOC 2 Type 2" / "GDPR"): the seal leads the row
    for li in main.select('li'):
        b = li.find('b', recursive=False)
        if b is not None and b.get_text(strip=True) in ('SOC 2 Type 2', 'SOC 2', 'GDPR') and id(li) not in done and not li.select_one('.bl-seal'):
            li.insert(0, BeautifulSoup(seal(b.get_text(strip=True)), 'html.parser'))
            li['class'] = li.get('class', []) + ['bl-cert']
            done.add(id(li)); done.add(id(b))
    # "Also used by teams at A, B, C and more." becomes a logo row
    for li in main.select('.au-chips li'):
        t = li.get_text(' ', strip=True)
        m = re.match(r'(Also used by teams at)\s+(.*?)(\s+and more\.?)$', t)
        if not m:
            continue
        names = [x.strip() for x in m.group(2).split(',')]
        cells = ''.join(f'<span class="bl-row__l">{logo(n, "cust")}</span>' if has(n) else f'<span class="bl-row__t">{_esc(n)}</span>' for n in names)
        li.clear()
        li.append(BeautifulSoup(f'<span class="ps-mono">{m.group(1)}</span><span class="bl-row">{cells}<span class="bl-row__t">and more</span></span>', 'html.parser'))
        li['class'] = li.get('class', []) + ['bl-more']
        done.add(id(li))
    for sel in INLINE:
        for el in main.select(sel):
            if id(el) in done or el.find_parent(class_='q') or el.find(class_=re.compile('^bl-')):
                continue
            if any(id(p) in done for p in el.parents):
                continue
            _inline(el, soup)
            done.add(id(el))
    return str(soup)
