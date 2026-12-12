#!/usr/bin/env python3
"""Solutions "Under the hood" as an accordion + product screen panel (Partha, Dec 12, v446; reference: Secoda platform tabs).
Post-processes the built solutions-*.html files: the .ps-rows list of platform components becomes
an accordion (name, description, Learn more) beside a product window that switches with it.
Idempotent; run after build_pages.py and build_solutions_ps5.py (both call run())."""
import re, glob, ast
from bs4 import BeautifulSoup as BS
ROOT = __file__.rsplit('/tools/', 1)[0]
ORDER = ['workflows-and-agents', 'context-studio', 'harness', 'idp', 'governance', 'delivery-intelligence']
NAMES = ['AI Workflows & Agents', 'Context Studio', 'Harness', 'IDP', 'Governance', 'Delivery Intelligence']
_g = open(ROOT + '/tools/build_glossary.py').read()
ICONS = ast.literal_eval(re.search(r'^CICONS=(\[.*\])$', _g, re.M).group(1))
UI = {
 'context-studio': ('Context graph', 'Checkout epic', [('payments-service', 'Owner · Payments team', 'Linked'), ('ADR-112 Idempotent retries', 'Decision · Architecture', 'Linked'), ('checkout-web', 'Owner · Web team', 'Linked'), ('Figma · Checkout v3', 'Design', 'Linked')]),
 'workflows-and-agents': ('Workflow', 'Epic to stories', [('Read the epic and linked designs', 'Agent', 'Done'), ('Map services the epic touches', 'Agent', 'Done'), ('Draft stories and acceptance criteria', 'Agent', 'Running'), ('Architect review', 'Human', 'Waiting')]),
 'governance': ('Approvals', 'CHK-204', [('Stories and acceptance criteria', 'Product owner', 'Approved'), ('Blueprint, option B', 'Architect', 'Pending'), ('No PII in logs', 'Policy', 'Passing'), ('Write access to main', 'Permission', 'Blocked')]),
 'harness': ('Runs', 'This week', [('Fix flaky checkout tests', 'Run 412', 'Passed'), ('Upgrade to Node 20', 'Run 411', 'Running'), ('Patch CVE in base image', 'Run 410', 'Passed'), ('Load test, payments', 'Run 409', 'Passed')]),
 'idp': ('Service catalog', 'Payments domain', [('payments-service', 'Golden path · Java', 'Healthy'), ('ledger-api', 'Golden path · Go', 'Healthy'), ('notify-worker', 'Scorecard 82%', 'Review'), ('fraud-rules', 'Owner · Risk team', 'Healthy')]),
 'delivery-intelligence': ('Delivery', 'Last 90 days', [('Lead time for changes', '32% faster', 'Improving'), ('Change failure rate', '4.1%', 'Stable'), ('Review wait, median', '6 hours', 'Improving'), ('Work in progress', '18 items', 'Stable')]),
}
TONE = {'Done': 'ok', 'Approved': 'ok', 'Passed': 'ok', 'Passing': 'ok', 'Healthy': 'ok', 'Linked': 'ok', 'Improving': 'ok',
        'Running': 'run', 'Pending': 'wait', 'Waiting': 'wait', 'Review': 'wait', 'Stable': 'mute', 'Blocked': 'bad'}
CHEV = '<svg aria-hidden="true" class="ps-uh__cv" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>'
ARR = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
JS = """<script>(function(){document.querySelectorAll('.ps-uh').forEach(function(u){var it=u.querySelectorAll('.ps-uh__i'),sc=u.querySelectorAll('.ps-uh__s');
it.forEach(function(el,k){el.querySelector('button').addEventListener('click',function(){it.forEach(function(x,j){var on=j===k;x.classList.toggle('is-on',on);x.querySelector('button').setAttribute('aria-expanded',on);sc[j].classList.toggle('is-on',on)})})})})})();</script>"""


def window(slug):
    t, sub, rows = UI[slug]
    side = ''.join(f'<li class="{"is-on" if s == slug else ""}">{ICONS[k]}<span>{NAMES[k]}</span></li>' for k, s in enumerate(ORDER))
    body = ''.join(f'<li><b>{a}</b><span>{b}</span><em class="t-{TONE[c]}">{c}</em></li>' for a, b, c in rows)
    return (f'<div class="ps-uh__win"><div class="ps-uh__bar"><i></i><i></i><i></i><span>Revolte</span></div>'
            f'<div class="ps-uh__app"><ul class="ps-uh__nav">{side}</ul><div class="ps-uh__main"><span class="ps-uh__k">{t}</span><h4>{sub}</h4><ul class="ps-uh__rows">{body}</ul></div></div></div>')


def convert(html):
    m = re.search(r'<section class="ps-under[^"]*">.*?</section>', html, re.S)
    if not m:
        return None
    d = BS(m.group(0), 'html.parser')
    sec = d.select_one('section.ps-under')
    if not sec or sec.select_one('.ps-uh'):
        return None
    rows = sec.select_one('.ps-rows')
    if not rows:
        return None
    items = [(a['href'].replace('.html', ''), a.b.decode_contents(), a.span.decode_contents()) for a in rows.find_all('a', recursive=False)]
    items = [x for x in items if x[0] in UI]
    if not items:
        return None
    acc = ''.join(f'<div class="ps-uh__i{" is-on" if k == 0 else ""}"><button type="button" aria-expanded="{"true" if k == 0 else "false"}"><b>{n}</b>{CHEV}</button>'
                  f'<div class="ps-uh__b"><div><p>{p}</p><a class="ps-btn ps-btn--w" href="{s}.html">Learn more {ARR}</a></div></div></div>' for k, (s, n, p) in enumerate(items))
    scr = ''.join(f'<div class="ps-uh__s{" is-on" if k == 0 else ""}" style="background-image:url(assets/img/{s}.jpg)">{window(s)}</div>' for k, (s, n, p) in enumerate(items))
    new = BS(f'<div class="ps-uh"><div class="ps-uh__acc">{acc}</div><div class="ps-uh__vis" aria-hidden="true">{scr}</div>{JS}</div>', 'html.parser')
    rows.replace_with(new)
    sec['class'] = sec.get('class', []) + ['ps-under--uh']
    out = html[:m.start()] + str(d) + html[m.end():]
    return out


def run():
    n = 0
    for f in sorted(glob.glob(ROOT + '/solutions-*.html')):
        o = convert(open(f).read())
        if o:
            open(f, 'w').write(o); n += 1
    return n


if __name__ == '__main__':
    print(run())
