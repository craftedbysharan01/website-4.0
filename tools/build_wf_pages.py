#!/usr/bin/env python3
"""Build one page per workflow template: workflows-<slug>.html.
Copy comes from src/workflows/content.json (taken verbatim from Partha's workflow content artifact
LXmbRs1mLeC87CCncCW9zj; its design, notes, SEO notes and hero visuals are NOT used).
Layout = our approved workflow template page (workflows-triage-and-defect-resolution.html, css/wf.css, js/wf.js).
Run after tools/build_workflows.py, then tools/build_seo.py."""
import re, json, os, html as H
from bs4 import BeautifulSoup as BS
ROOT = __file__.rsplit('/tools/', 1)[0]
src = open(ROOT + '/tools/build_workflows.py').read()
exec(src[:src.index("def opts(")])                      # helpers: ic, lg, card, SPRITE, ARROW, IC, W, FAQJS ...
a = src.index("IC.update({"); exec(src[a:src.index("STEPS=[", a)])
C = json.load(open(ROOT + '/src/workflows/content.json'))
# Some artifact samples in the source were computed by its page scripts (we never run them). Resolve the simple
# literal helpers; samples that still hold expressions show only their name, summary and decision.
_LIT = r"'((?:[^'\\]|\\.)*)'"
def _res(x):
    if isinstance(x, str):
        x = re.sub(r"\$\{(?:S|g|mx)\(" + _LIT + r"(?:,\s*'[a-z]*')?\)\}", lambda m: f'<span class="src">{m.group(1)}</span>', x)
        return re.sub(r"\$\{U\(" + _LIT + r",\s*'[^']*'\)\}", lambda m: m.group(1), x)
    if isinstance(x, list): return [_res(v) for v in x]
    if isinstance(x, dict): return {k: _res(v) for k, v in x.items()}
    return x
C = _res(C)
for _c in C:
    for _a in _c['arts']:
        if '${' in _a.get('h', ''): _a['h'] = ''
        if '${' in _a.get('pl', ''): _a['pl'] = ''
slug = lambda t: re.sub(r'[^a-z0-9]+', '-', t.lower().replace('optimization', 'optimisation').replace('rationalization', 'rationalisation')).strip('-')
for c in C: DETAIL[next((w['t'] for w in W if slug(w['t']) == c['slug']), c['name'])] = f"workflows-{c['slug']}.html"
SLUGS = {c['slug'] for c in C}
TYPE = {'Trigger': 'trigger', 'Agent': 'agent', 'Condition': 'cond', 'Approval': 'approval', 'Action': 'action', 'Loop': 'loop'}
TOOLS = [('Jira', 'jira'), ('GitHub', 'github'), ('Figma', 'figma'), ('AWS', 'aws'), ('Google Cloud', 'google-cloud'), ('MCP', 'mcp')]
def tune_icon(n):
    n = n.lower()
    for k, i in (('model', 'cpu'), ('people', 'person'), ('person', 'person'), ('approv', 'approval'), ('read', 'eye'), ('see', 'eye'),
                 ('artifact', 'ps'), ('produc', 'ps'), ('hard', 'loop'), ('often', 'clock'), ('when', 'clock'), ('schedule', 'clock')):
        if k in n: return i
    return 'filter'
def fs(t): return t.rstrip('.') + '<span class="fs">.</span>'
def br2(t):
    w = t.split(' ')
    if len(w) < 5: return t
    m = len(w) // 2
    return ' '.join(w[:m]) + ' <br class="wf-br"/>' + ' '.join(w[m:])

base = open(ROOT + '/src/wf-base/workflows-triage-and-defect-resolution.html').read()
def page(c):
    doc = BS(base, 'html.parser')
    main = doc.find('main'); main['id'] = 'p-workflows'; main['class'] = ['pg', 'ax', 'ps5', 'wf', 'wf-d']
    for l in doc.find_all('link', href='css/parts-workflows.css'): l.decompose()
    rv = doc.find('link', href='css/rv.css')
    if not doc.find('link', href='css/ps5.css'): rv.insert_after(doc.new_tag('link', rel='stylesheet', href='css/ps5.css'))
    if not doc.find('link', href='css/wf.css'): doc.find('link', href='css/ps5.css').insert_after(doc.new_tag('link', rel='stylesheet', href='css/wf.css'))
    doc.title.string = c['title']
    doc.find('meta', attrs={'name': 'description'})['content'] = c['meta']
    url = f"https://revolte.ai/workflows/{c['slug']}"
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', 'name': c['title'], 'url': url, 'description': c['meta'],
         'about': {'@type': 'SoftwareApplication', 'name': 'Revolte', 'applicationCategory': 'DeveloperApplication'}},
        {'@type': 'HowTo', 'name': c['howto'], 'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': s['n'], 'text': re.sub('<[^>]+>', '', s['d'])} for i, s in enumerate(c['steps'])]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in c['faq']]},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Workflows', 'item': 'https://revolte.ai/workflows'},
                                                        {'@type': 'ListItem', 'position': 2, 'name': c['name'], 'item': url}]}]}
    for sc in doc.find_all('script', type='application/ld+json'): sc.decompose()
    t = doc.new_tag('script', type='application/ld+json'); t.string = json.dumps(ld, ensure_ascii=False); doc.head.append(t)
    faqsec = BS(str(doc.select_one('main section.pg-faq')), 'html.parser')
    faqsec.select_one('.l h2').string = c['faqh']
    qs = faqsec.select_one('.pg-qs'); tmpl = qs.select_one('.q'); svg = str(tmpl.find('button').find('svg'))
    qs.clear()
    for q, a in c['faq']:
        qs.append(BS(f'<div class="q"><button aria-expanded="false" type="button">{H.escape(q, False)}{svg}</button><div class="a" role="region"><p>{a}</p></div></div>', 'html.parser'))
    MARK = '<svg aria-hidden="true" viewBox="1.4 2 27.4 17" fill="none">' + str(doc.select_one('#nav .logo svg').find('path')) + '</svg>'
    works = dict((f[0], f[1]) for f in c['facts']).get('Works with', '')
    tool = next((k for n, k in TOOLS if n in works), None)
    head_icon = lg(tool) if tool else ''
    # hero run card: the steps after the trigger, each with what it produced
    st = [s for s in c['steps'] if s['t'] != 'Trigger']
    pick = [st[round(i * (len(st) - 1) / 4)] for i in range(5)] if len(st) > 5 else st
    runrows = ''.join(f'<li style="--i:{i}"><i>{ic("ok")}</i><span><b>{s["n"]}</b><em>{re.sub("<[^>]+>", "", s["p"])}</em></span></li>' for i, s in enumerate(pick))
    def fact(f):
        v = f[1]
        if f[0] == 'Solution':
            fn = 'solutions-' + slug(v.replace('Modernization', 'Modernisation')) + '.html'
            if os.path.exists(f'{ROOT}/{fn}'): v = f'<a href="{fn}">{v}</a>'
        return f'<div><dt>{f[0]}</dt><dd>{v}</dd></div>'
    facts = ''.join(fact(f) for f in c['facts'])
    nodes = ''.join(f'<button aria-selected="{"true" if i == 0 else "false"}" class="wf-node" data-i="{i}" role="tab" type="button"><i>{ic(TYPE[s["t"]])}</i><span><em>{s["t"]}</em><b>{s["n"]}</b></span></button>' for i, s in enumerate(c['steps']))
    pans = ''
    for i, s in enumerate(c['steps']):
        exh = f'<div class="wf-pan__x">{ic("exit")}<p><b>Exit path.</b> {s["x"]}</p></div>' if s.get('x') else ''
        pans += (f'<div class="wf-pan{" on" if i == 0 else ""}" data-i="{i}" role="tabpanel"><div class="wf-pan__m"><h3>{s["n"]}</h3><p>{s["d"]}</p></div>'
                 f'<dl class="wf-pan__io"><div><dt>Reads</dt><dd>{s["r"]}</dd></div><div><dt>Produces</dt><dd>{s["p"]}</dd></div></dl>{exh}</div>')
    ends = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{d}</td></tr>' for a, b, d in c['ends'])
    # artifacts: tab list + document window (same component as Make it yours)
    atabs = ''.join(f'<button aria-selected="{"true" if i == 0 else "false"}" class="wf-tn" data-i="{i}" role="tab" type="button"><i>{ic("ps")}</i><span><b>{x["n"]}</b><em><span>{x["s"]}</span></em></span></button>' for i, x in enumerate(c['arts']))
    def kind(n):
        l = n.lower()
        for k, ws in (('Pull request', ('pull request', ' pr', 'pr ', 'diff', 'branch', 'patch', 'fix')), ('Report', ('report', 'summary', 'scorecard', 'assessment', 'review', 'analysis', 'brief')),
                      ('Task', ('ticket', 'task', 'story', 'stories', 'issue', 'backlog', 'epic')), ('Record', ('record', 'log', 'evidence', 'ledger', 'register', 'history', 'trail', 'inventory', 'sbom'))):
            if any(w in ' ' + l + ' ' for w in ws): return k
        return 'Document'
    aps = ''.join(f'<div class="wf-st__p wf-ad{" on" if i == 0 else ""}" data-i="{i}" role="tabpanel"><div class="wf-ad__k"><span class="wf-ad__t">{kind(x["n"])}</span><b class="wf-ad__n">{x["n"]}</b>{f'<span class="wf-ad__pl{chr(32)+"is-ok" if x.get("pc") == "ok" else ""}">{x["pl"]}</span>' if x["pl"] else ""}</div>{f'<div class="wf-ad__b">{x["h"]}</div>' if x["h"] else f'<p class="wf-ad__s">{x["s"]}</p>'}<p class="wf-ad__u"><b>Helps decide</b> {x["u"][:1].upper() + x["u"][1:]}</p></div>' for i, x in enumerate(c['arts']))
    arts = (f'<div class="wf-tn__l" role="tablist" aria-label="Artifacts">{atabs}</div>'
            f'<div class="wf-dk"><div class="wf-dk__b">{aps}</div></div>')
    # make it yours
    tg = lambda on=True: f'<span class="wf-tg{" on" if on else ""}"><i></i></span>'
    def row(r):
        lab, val = r[0], r[1]; fl = r[2] if len(r) > 2 else ''
        if fl == 'on': v = tg(True)
        elif fl == 'no' and val in ('Off', 'On'): v = tg(val == 'On')
        elif fl == 'no': v = f'<b class="wf-st__pl wf-st__pl--m">{val}</b>'
        else: v = f'<b class="wf-st__pl">{val}{ic("chev")}</b>'
        return f'<div class="wf-st__r"><span>{lab}</span>{v}</div>'
    ttabs = ''.join(f'<button aria-selected="{"true" if i == 0 else "false"}" class="wf-tn" data-i="{i}" role="tab" type="button"><i>{ic(tune_icon(x["n"]))}</i><span><b>{x["n"]}</b><em><span>{x["d"]}</span></em></span></button>' for i, x in enumerate(c['tune']))
    tps = ''.join(f'<div class="wf-st__p{" on" if i == 0 else ""}" data-i="{i}" role="tabpanel"><div class="wf-st__k">{ic(tune_icon(x["n"]))}{x["n"]}</div>{"".join(row(r) for r in x["r"])}</div>' for i, x in enumerate(c['tune']))
    tune = (f'<div class="wf-tn__l" role="tablist" aria-label="Settings">{ttabs}</div>'
            f'<div class="wf-st"><div class="wf-st__h"><span class="wf-dots" aria-hidden="true"><i></i><i></i><i></i></span><span>Workflow Studio</span></div><div class="wf-st__b">{tps}</div></div>')
    # scope (same three cards as the template page)
    sk = lambda w: f'<span class="wf-sv__ln" style="--w:{w}"></span>'
    chips = [k for n, k in TOOLS if n in works][:3] or ['github']
    vis = [f'<div class="wf-sv wf-sv--box"><div class="wf-sv__p"><div class="wf-sv__ph"><i>{ic("fe")}</i>{sk(46)}</div>' + ''.join(f'<div class="wf-sv__r"><b>{ic("ok")}</b>{sk(w)}</div>' for w in (78, 62, 70)) + '</div></div>',
           f'<div class="wf-sv wf-sv--hand"><span class="wf-sv__t wf-sv__t--k">{MARK}</span><span class="wf-sv__d"></span><span class="wf-sv__t">{ic("person")}<b>{ic("ok")}</b></span></div>',
           f'<div class="wf-sv wf-sv--con"><div class="wf-sv__st">' + ''.join(f'<span class="wf-sv__t">{lg(k)}</span>' for k in chips) + f'</div><span class="wf-sv__d"></span><span class="wf-sv__t wf-sv__t--k">{MARK}</span></div>']
    titles = ['Works on', 'Stays with your people', 'Ready to start when you have']; mk = ['ok', 'person', 'ok']
    scope = ''.join(f'<div class="wf-sc wf-sc--{i} wf-rv" style="--d:{i}"><div class="wf-sc__v"><i aria-hidden="true" class="wf-ph" style="background-image:url(assets/dw/wf-soft.jpg)"></i>{vis[i]}</div><div class="wf-sc__b"><h3>{titles[i]}</h3><ul>' + ''.join(f'<li><i>{ic(mk[i])}</i><span>{x}</span></li>' for x in L) + '</ul></div></div>' for i, L in enumerate(c['scope'][:3]))
    mi = ['clock', 'qe', 'loop', 'person', 'cpu', 'eye']
    meas = ''.join(f'<div class="wf-me wf-rv" style="--d:{i}"><i>{ic(mi[i % len(mi)])}</i><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(c['mes']))
    def relcard(n, d):
        w = next((w for w in W if slug(w['t']) == slug(n)), None)
        if w: w = dict(w, d=d); return card(w)
        return card({'t': n, 'd': d, 'sol': 'fe', 'solname': '', 'role': '', 'start': '', 'tools': '', 'q': n.lower(), 'chips': []})
    rel = ''.join(relcard(r[0], r[1]) for r in [r for r in c['rel'] if slug(r[0]) in SLUGS][:4])
    mt, mp, mb = c['mid']
    body = f'''{SPRITE}
<section class="wf-dh">
<i aria-hidden="true" class="wf-dh__bg" style="background-image:url(assets/dw/wf-hero.jpg)"></i>
<div class="ps-w wf-dh__g">
<div class="wf-dh__t">
<nav aria-label="Breadcrumb" class="wf-crumb"><a href="workflows.html">Workflows</a><span>/</span><span>{c['name']}</span></nav>
<h1 class="wf-h1">{fs(c['h1'])}</h1>
<p class="wf-lede">{c['lede']}</p>
<div class="wf-dh__c"><a class="wf-btn wf-btn--k" href="#">Start free {ARROW}</a><a class="wf-btn wf-btn--o" href="#run">Walk through a run</a></div>
</div>
<figure class="wf-hx"><style>{c['hero']['css']}</style>
<div class="wf-hx__d"><span class="wf-dots" aria-hidden="true"><i></i><i></i><i></i></span></div>
{c['hero']['html'].replace('<table class="','<table class="hx-t ').replace('<table>','<table class="hx-t">')}
</figure>
</div>
</section>
<section class="wf-def">
<div class="ps-w wf-def__g">
<h2 class="wf-eb">{c['defq']}</h2>
<div><p class="wf-def__p wf-rv">{c['def']}</p>
<dl class="wf-facts wf-rv">{facts}</dl></div>
</div>
</section>
<section class="wf-sec wf-run dark" id="run">
<div class="ps-w">
<div class="wf-head wf-rv"><div><span class="wf-eb">Walk through a run</span><h2 class="wf-h2">{br2(c['runh'])}</h2></div><p class="wf-hint">Click a step to see what happens inside it.</p></div>
<div class="wf-graph wf-rv">
<div aria-label="Run steps" class="wf-track" role="tablist">{nodes}</div>
<div class="wf-pans">{pans}</div>
</div>
</div>
</section>
<section class="wf-sec wf-ends">
<div class="ps-w">
<div class="wf-head wf-rv"><div><span class="wf-eb">Every way a run can end</span><h2 class="wf-h2">{br2(c['endh'])}</h2></div></div>
<div class="wf-tw wf-rv"><table><thead><tr><th>Ending</th><th>When it happens</th><th>What your team gets</th></tr></thead><tbody>{ends}</tbody></table></div>
</div>
</section>
<section class="wf-sec wf-tune wf-arts dark">
<div class="ps-w">
<div class="wf-tune__hd wf-rv"><div><span class="wf-eb">What lands in your tools</span><h2 class="wf-h2">{c['outh']}</h2></div><p class="wf-own__p">{c['outp']}</p></div>
<div class="wf-tune__x wf-rv" style="--d:1">{arts}</div>
</div>
</section>
<section class="wf-sec wf-mid dark">
<div class="ps-w"><div class="wf-mid__g wf-rv">
<div><h2 class="wf-h2">{mt}</h2><p>{mp}</p></div>
<a class="wf-btn wf-btn--w" href="#">{mb} {ARROW}</a>
</div></div>
</section>
<section class="wf-sec wf-tune dark">
<div class="ps-w">
<div class="wf-tune__hd wf-rv"><div><span class="wf-eb">Make it yours</span><h2 class="wf-h2">Tune it in Workflow Studio.</h2></div><p class="wf-own__p">{c['tunep']}</p></div>
<div class="wf-tune__x wf-rv" style="--d:1">{tune}</div>
</div>
</section>
<section class="wf-sec wf-scope">
<div class="ps-w">
<div class="wf-head wf-rv"><div><span class="wf-eb">Scope</span><h2 class="wf-h2">Where it works, <br class="wf-br"/>and where it hands over.</h2></div></div>
<div class="wf-scg">{scope}</div>
</div>
</section>
<section class="wf-sec wf-meas">
<div class="ps-w">
<div class="wf-head wf-rv"><div><span class="wf-eb">Measure it</span><h2 class="wf-h2">{br2(c['mesh'])}</h2></div></div>
<div class="wf-meg">{meas}</div>
</div>
</section>
<section class="wf-sec wf-rel dark">
<div class="ps-w">
<div class="wf-head wf-rv"><div><span class="wf-eb">Related workflows</span><h2 class="wf-h2">{c['relh']}</h2></div></div>
<div class="wf-grid wf-grid--4 wf-rv">{rel}</div>
</div>
</section>
{faqsec}
<section class="wf-close">
<i aria-hidden="true" class="wf-ph" style="background-image:url(assets/dw/wf-hero.jpg)"></i>
<div class="ps-w">
<h2 class="wf-rv">{fs(c['close'])}</h2>
<div class="wf-close__c wf-rv" style="--d:1"><a class="wf-btn wf-btn--k" href="#">Start free {ARROW}</a><a class="wf-btn wf-btn--o" href="workflows.html">Back to the library</a></div>
</div>
</section>
'''
    main.clear(); main.append(BS(body, 'html.parser'))
    out = str(doc)
    if 'pg-faq .q button' not in out: out = out.replace('</body>', '\n'.join(FAQJS) + '\n</body>')
    if 'js/wf.js' not in out: out = out.replace('</body>', '<script src="js/wf.js"></script>\n</body>')
    open(f"{ROOT}/workflows-{c['slug']}.html", 'w').write(out)

if __name__ == '__main__':
    for c in C: page(c)
    print(len(C), 'workflow pages built')
    import subprocess
    subprocess.run(['python3', ROOT + '/tools/sync_chrome.py', 'workflows.html'] + sorted(f'workflows-{c["slug"]}.html' for c in C), cwd=ROOT, check=True)
    subprocess.run(['python3', ROOT + '/tools/build_seo.py'], cwd=ROOT, check=True)
