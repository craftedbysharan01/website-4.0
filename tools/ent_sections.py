import re
"""Enterprise page v2 sections (Dec 12, Partha: the enterprise page is its own homepage).

Built from the same source copy as tools/build_enterprise.py; only the design changes.
References studied: composio.dev/enterprise (architecture hero, trust layout), airweave.ai
(cinematic dark hero, glow panels), dataleap.ai/security (sticky index with a UI per claim),
Harness (scale stats, certification tiles), Factory/Devin/Cursor/Claude (big numbers, logo walls).
Styles: css/ent.css (scope .aent, prefix en-). Behaviour: js/ent.js.
"""
from brands import logo, seal, tie, ph as phlogo

ICON = lambda n: f'<svg aria-hidden="true" class="i"><use href="#{n}"></use></svg>'


def hero(h, txt, inner, ARROW, PH):
    ct = h.select('.pg-ctas a')
    eb = txt(h.select_one('.pg-eb')).split(' · ')
    sf = h.select_one('.a-sf')
    hd = sf.select('.a-sfh span')
    kv = ''.join(f'<div><dt>{txt(dt)}</dt><dd>{inner(dd)}</dd></div>' for dt, dd in zip(sf.select('dt'), sf.select('dd')))
    acts = ''.join(f'<span class="{"is-p" if i == 0 else ""}">{txt(a)}</span>' for i, a in enumerate(sf.select('.a-acts span')))
    # v476 (Partha: simpler, premium): one card, no boxes inside it
    dts = [txt(x) for x in sf.select('dt')]; dds = [inner(x) for x in sf.select('dd')]
    rows = ''.join(f'<div><dt>{t}</dt><dd>{v}</dd></div>' for t, v in list(zip(dts, dds))[:3])
    seg = ''.join(f'<i class="{"is-d" if i < 2 else ("is-a" if i == 2 else "")}"></i>' for i in range(4))
    run = (f'<div class="en-run"><p class="en-run__k ps-mono">{txt(hd[0])}</p><h3>{inner(sf.h3)}</h3>'
           f'<div class="en-ph"><span class="en-ph__b">{seg}</span><span class="ps-mono">{txt(hd[1])}</span></div>'
           f'<dl class="en-kv">{rows}</dl>'
           f'<footer><span class="en-wait"><i></i>{txt(sf.select_one(".a-st"))}</span><span class="en-ok" aria-hidden="true">{txt(sf.select(".a-acts span")[0])}</span></footer></div>')
    # the five promises in the lede become the layers of the Revolte core
    layers = [('i-repeat', 'Your standards', 'as workflows'), ('i-usercheck', 'Approvals', 'you define'),
              ('i-box', 'Sandboxed', 'execution'), ('i-list', 'Complete', 'audit trail'), ('i-server', 'Run in', 'your own cloud')]
    lay = ''.join(f'<li style="--d:{i}">{ICON(ic)}<span>{a} {b}</span></li>' for i, (ic, a, b) in enumerate(layers))
    SV = lambda d: f'<svg aria-hidden="true" class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
    teams = [('Payments', SV('<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M2.5 10h19M6.5 15h4"/>')),
             ('Platform', ICON('i-layers')),
             ('Mobile', SV('<rect x="6.5" y="2.5" width="11" height="19" rx="2.2"/><path d="M11 18.5h2"/>')),
             ('Data', ICON('i-db')), ('Security', ICON('i-shield'))]
    tl = ''.join(f'<li data-w="l{i}">{ic}{t}</li>' for i, (t, ic) in enumerate(teams))
    sysn = ['GitHub', 'Jira', 'AWS', 'Google Cloud', 'MCP', 'Claude']
    sl = ''.join(f'<li data-w="r{i}">{logo(n)}<span>{n}</span></li>' for i, n in enumerate(sysn))
    tr = ''.join(f'<li>{seal(txt(b)) if txt(b) in ("SOC 2 Type 2", "GDPR") else CK}<span>{txt(b)}</span></li>' for b in h.select('.a-badge'))
    # v494 (Partha): compact diagram. Revolte mark is the centrepiece; teams (left) and tools (right) are the same small pills,
    # aligned on one edge, tight spacing, no side captions, so the logo marquee fits in the first screen.
    from bs4 import BeautifulSoup as _BS
    _nav = _BS(open('../index.html').read(), 'html.parser').select_one('#nav .logo svg path')
    MARKF = f'<svg aria-hidden="true" viewBox="1.4 2 27.4 17" fill="none">{_nav}</svg>'
    # v496 (Partha): pills sit out at the left and right edges, staggered (not on matching rows)
    W, H, CY, CS, PW = 1200, 372, 186, 160, 150
    CX = W // 2
    BL, BR = 440, 760
    tys = [18, 98, 186, 262, 354]; tox = [0, 150, -64, 214, 58]   # v509 (Partha): deliberately uneven, may leave the page gutter
    lbx = [BL] * 5; rbx = [BR] * 6   # v511: every line meets one point, then separates; only the pills are uneven
    rys = [12, 80, 162, 216, 302, 360]; rox = [124, 36, 196, 18, -40, 150]
    def route(y, ex, left, bx):
        sx = CX - CS // 2 if left else CX + CS // 2
        s = -1 if left else 1
        if abs(y - CY) < 8: return f'M{sx} {CY}C{bx} {CY} {bx} {y} {ex} {y}'
        r = min(48, abs(y - CY) / 2)
        dy = r if y > CY else -r
        return f'M{sx} {CY}H{bx + (r if left else -r)}Q{bx} {CY} {bx} {CY + dy}V{y - dy}Q{bx} {y} {bx + s * r} {y}H{ex}'
    lend = [o + PW for o in tox]; rend = [W - o - PW for o in rox]
    paths = [route(y, e, True, b) for y, e, b in zip(tys, lend, lbx)] + [route(y, e, False, b) for y, e, b in zip(rys, rend, rbx)]
    tr_ = ''.join(f'<path d="{d}"/>' for d in paths)
    slow = ''.join(f'<path d="{d}" pathLength="100" style="--pd:{(i * 1.37) % 9:.2f}s"/>' for i, d in enumerate(paths))
    pts = ''.join(f'<circle cx="{e + 4}" cy="{y}" r="3"/>' for y, e in zip(tys, lend)) + ''.join(f'<circle cx="{e - 4}" cy="{y}" r="3"/>' for y, e in zip(rys, rend))
    labs = ''.join(f'<span class="ig-lab en-pl en-pl--l" style="left:{o / W * 100:.2f}%;top:{y / H * 100:.2f}%">{ic}<b>{n}</b></span>' for (n, ic), y, o in zip(teams, tys, tox))
    tools_ = ''.join(f'<span class="ig-lab en-pl en-pl--r" style="left:{e / W * 100:.2f}%;top:{y / H * 100:.2f}%">{logo(n)}<b>{n}</b></span>' for n, y, e in zip(sysn, rys, rend))
    cd = (f'<div class="ig-cd en-cd" role="img" aria-label="Every team\'s work runs through Revolte, connected to GitHub, Jira, AWS, Google Cloud, MCP and Claude.">'
          f'<svg viewBox="0 0 {W} {H}" aria-hidden="true"><g class="ig-tr">{tr_}</g><g class="ig-slow">{slow}</g>'
          f'<g class="ig-orb"><rect height="{CS}" pathLength="100" rx="48" width="{CS}" x="{CX - CS // 2}" y="{CY - CS // 2}"/><rect class="g" height="{CS}" pathLength="100" rx="48" width="{CS}" x="{CX - CS // 2}" y="{CY - CS // 2}"/></g>'
          f'<g class="ig-pt">{pts}</g></svg>'
          f'{labs}<span class="ig-chip ig-chip--core" style="left:50%;top:50%;--s:17.6cqw">{MARKF}</span>{tools_}</div>')
    return f'''<section class="en-hero x-dark dark" id="top">
<div aria-hidden="true" class="en-hero__bg" style="{PH}"></div>
<div class="ps-w en-hero__c">
<h1 class="en-h1">{inner(h.h1).replace("across ", "across<br/>", 1).replace("engineering. ", "engineering.<br/>", 1)}</h1>
<p class="en-lede">Revolte turns your delivery standards into AI workflows every team runs the same way, with approvals you define, sandboxed runs and a full audit trail.</p>
<div class="ps-ctas en-ctas"><a class="ps-btn ps-btn--w" href="#">{txt(ct[0])} {ARROW}</a><a class="ps-btn ps-btn--d" href="#ent-security">{txt(ct[1])}</a></div>
</div>
<div class="ps-w">{cd}</div>
</section>'''


CK = '<svg aria-hidden="true" class="au-ck" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'


def proof(s, txt, inner):
    st = s.select('.a-stats > div')
    vis = [
        # 8x faster releases: one release before, eight with Revolte
        '<div class="en-viz en-viz--det en-viz--rel2" aria-hidden="true"><i class="en-line"></i>'
        + ''.join(f'<b class="en-flag is-early en-dot" style="--x:{3 + k * 11.5}%;--d:{k}"></b>' for k in range(8)) +
        '<b class="en-flag is-late" style="--x:100%"></b>'
        '<span class="en-stage" style="--x:0%">With Revolte</span><span class="en-stage en-stage--m" style="--x:50%">8 releases</span><span class="en-stage" style="--x:100%">Before · 1</span></div>',
        # 70% less repetitive effort: ten units of repetitive work, seven handed to Revolte (same dot language as 8x)
        '<div class="en-viz en-viz--det en-viz--rel2 en-viz--seven" aria-hidden="true"><i class="en-line"></i>'
        + ''.join(f'<b class="en-flag {"is-early" if k < 7 else "is-late"} en-dot" style="--x:{k * 100 / 9:.2f}%;--d:{k}"></b>' for k in range(10)) +
        '<span class="en-stage en-stage--m" style="--x:0%">Handed to Revolte · 7 of 10</span><span class="en-stage" style="--x:100%">Your team · 3</span></div>',
        # 3x earlier detection: where the issue is caught along the delivery line
        '<div class="en-viz en-viz--det" aria-hidden="true"><i class="en-line"></i><span class="en-stage" style="--x:0%">Code</span><span class="en-stage" style="--x:50%">Review</span><span class="en-stage" style="--x:100%">Release</span>'
        '<b class="en-flag is-late" style="--x:90%"></b><b class="en-flag is-early" style="--x:30%"></b></div>',
    ]
    nums = ''
    for i, d in enumerate(st):
        k = txt(d.select_one('.a-k'))
        a, b = k.rsplit(' ', 1)
        m = re.match(r'([0-9.,]+)(.*)', b)
        bb = f'{m.group(1)}<span class="en-sfx">{m.group(2)}</span>' if m and m.group(2) else b
        nums += f'<div class="en-num"><span class="ps-mono">{a}</span><b>{bb}</b><p>{inner(d.p)}</p></div>'
    rb = {'TiE50': tie(), '#4': phlogo()}
    pat = '<svg class="bl-pat" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>'
    tiles = ''.join(f'<li>{rb.get(txt(x.b), pat)}<b>{txt(x.b)}</b><span>{txt(x).replace(txt(x.b), "", 1).strip()}</span></li>' for x in s.select('.a-recog span'))
    tiles += f'<li>{seal("SOC 2")}<b>SOC 2 Type 2</b><span>Independently audited</span></li><li>{seal("GDPR")}<b>GDPR</b><span>DPA in every Enterprise agreement</span></li>'
    return (f'<section class="en-proof x-dark dark"><div class="ps-w"><div class="en-nums">{nums}</div>'
            f'<ul class="en-tiles">{tiles}</ul></div></section>')


def logos(s, txt):
    lb = s.select_one('.a-logobar')
    names = [txt(x) for x in lb.find_all('span')[1:]]
    row = ''.join(f'<li>{logo(n, "cust")}</li>' for n in names)
    return (f'<section class="en-logos x-dark dark"><div class="ps-w"><span class="ps-mono">{txt(lb.select_one(".a-lab"))}</span></div>'
            f'<div class="en-mq"><ul>{row}</ul><ul aria-hidden="true">{row}</ul></div></section>')


def challenge(s, txt, inner, head):
    # v490 (Partha): same component and quality as "How a workflow is built" on Workflows & Agents (.rvx cards, rv-* product UI)
    lis = s.select('.a-plist li')
    I = lambda n: f'<svg class="i"><use href="#{n}"></use></svg>'
    # v498 (Partha): problem cards, no positive cues; one plain status dot instead of icons in rings
    ok = '<span class="en-dt is-n"></span>'
    wt = '<span class="en-dt is-w"></span>'
    no = '<span class="en-dt is-x"></span>'
    st = lambda d, b, em, sm, c='': f'<div class="rv-st"><span class="dd">{d}</span><b>{b}</b><em{c}>{em}</em><small>{sm}</small></div>'.replace('<span class="dd">', '').replace('</span><b>', '<b>', 1) if False else f'<div class="rv-st">{d}<b>{b}</b><em{c}>{em}</em><small>{sm}</small></div>'
    amber = ' style="color:var(--rv-am)"'
    red = ' style="color:var(--rv-rd)"'
    pill = lambda ic, t: f'<div style="display:flex;justify-content:center;padding:8px 0 2px"><span class="rv-pill s-plain" style="gap:6px;padding:4px 10px;border:1px solid var(--rv-hl2);background:#0f0f10"><svg class="i" style="width:12px;height:12px"><use href="#{ic}"></use></svg>{t}</span></div>'
    v = [
        '<div class="rv-card" style="padding:8px">'
        + st(ok, 'Code written with AI', '12 min', 'Editor assistant', ' style="color:var(--rv-mu)"')
        + st(wt, 'Tests', 'Waiting 2 days', 'Same people as before', amber)
        + st(wt, 'Review', 'Waiting 3 days', 'Same people as before', amber)
        + '</div>',
        '<div class="rv-card" style="padding:14px">'
        '<div class="rv-h" style="font-size:14px">Same task, four prompts <span class="rv-pill s-wait">No standard</span></div>'
        '<div class="rv-stats" style="grid-template-columns:1fr 1fr;margin-top:12px">'
        + ''.join(f'<div class="rv-stat"><span>{tm}</span><b style="font-size:14px">{r}</b></div>' for tm, r in (('Payments', 'Tests added'), ('Mobile', 'No tests'), ('Platform', 'Partial fix'), ('Data', 'Rewrote module')))
        + '</div></div>',
        '<div class="rv-card" style="padding:8px">'
        + st(no, 'Agent changed 14 files', 'No approver', 'payments-service', red)
        + st(no, 'Edited payments config', 'Not reviewed', 'config/prod.yaml', red)
        + st(no, 'Pull request merged', 'No record', 'Who approved it?', red)
        + pill('i-shield', 'Security can’t sign off')
        + '</div>',
    ]
    cards = ''.join(f'<article class="rvx-c"><div class="rvx-v"><div class="rvc">{v[i]}</div></div><div class="rvx-t"><h3>{inner(li.b)}</h3><p>{inner(li.span)}</p></div></article>' for i, li in enumerate(lis))
    return (f'<section class="ps-cx au-sec ps-cx--d x-dark dark en-chal"><div class="ps-w">{head(s)}<div class="rvx-grid c3 en-rvx">{cards}</div></div></section>')


STORY_BG = ['assets/platform/landscape.jpg', 'assets/img/tx-delivery-intelligence.jpg', 'assets/img/tx-governance.jpg']


def stories(s, txt, inner, head, use):
    cs = ''
    for i, d in enumerate(s.select('.a-story')):
        co = txt(d.select_one('.a-co'))
        base, _, rest = co.partition(' · ')
        cs += (f'<article class="en-story"><div class="en-story__v" style="background-image:url({STORY_BG[i % 3]})">{logo(base, "cust")}'
               + (f'<span class="ps-mono">{rest}</span>' if rest else '') + '</div>'
               f'<div class="en-story__b"><span class="ps-mono">{txt(d.select_one(".a-ind"))}</span><h3>{inner(d.h3)}</h3><p>{txt(d.p)}</p>'
               f'<footer>{use("i-split")}<span>{txt(d.select_one(".a-wf .a-mut"))}</span></footer></div></article>')
    return f'<section class="ps-cx au-sec en-stories-s"><div class="ps-w">{head(s)}<div class="en-stories">{cs}</div></div></section>'


def governance(s, txt, inner, head, w1, w2, mx_note, ARROW):
    groups = {}
    for d in s.select('.a-secgrid > div'):
        groups.setdefault(txt(d.select_one('.a-cat')), []).append(d)
    claude = logo('Claude')
    vis = {
        'Governance': f'<div class="en-gv">{w1}</div><p class="au-note">{mx_note}</p>',
        'Data protection': '<div class="en-gv en-flow" aria-hidden="true"><div><span class="ps-mono">01</span><b>Your repository</b></div><i></i>'
                           '<div class="is-rv"><span class="ps-mono">02</span><b>Run sandbox</b><em>Encrypted in transit and at rest</em></div><i></i>'
                           '<div><span class="ps-mono">03</span><b>Removed</b><em>Code not retained</em></div></div>'
                           '<ul class="en-chips"><li>Never stored</li><li>Never used to train a model</li><li>Encrypted</li></ul>',
        'Access': '<div class="en-gv en-roles" aria-hidden="true"><div class="en-idp">' + ICON('i-lock') + '<b>SAML SSO</b><span>Your identity provider</span></div><i></i>'
                  '<ul><li><b>Admin</b></li><li><b>Team lead</b></li><li><b>Member</b></li></ul><i></i>'
                  '<div class="en-agent">' + ICON('i-bot') + '<span>Agent permissions never exceed the person who started the run</span></div></div>',
        'Execution': f'<div class="en-gv">{w2}</div><div class="en-model">{claude}<span>Claude models from Anthropic · choose per step</span></div>',
        'Compliance': f'<div class="en-gv en-seals">{seal("SOC 2")}{seal("GDPR")}</div>',
    }
    nav = ''.join(f'<li><a href="#gv-{i}"><i class="ps-mono">{i + 1:02d}</i>{g}</a></li>' for i, g in enumerate(groups))
    pan = ''
    for i, (g, ds) in enumerate(groups.items()):
        items = ''.join(f'<li><b>{txt(d.h3)}</b><span>{inner(d.p)}</span></li>' for d in ds)
        pan += f'<div class="en-gp" id="gv-{i}"><span class="ps-mono">{i + 1:02d} · {g}</span><ul class="en-gl">{items}</ul>{vis.get(g, "")}</div>'
    lk = ''.join(f'<a href="{a["href"]}"><span>{txt(a).replace(" →", "")}</span>{ARROW}</a>' for a in s.select('.wrap > a.a-doc'))
    return (f'<section class="ps-cx au-sec ps-cx--d x-dark dark en-gov" id="ent-security"><div class="ps-w">{head(s)}'
            f'<div class="en-gx"><nav aria-label="Governance and security"><ol>{nav}</ol></nav><div class="en-gps">{pan}</div></div>'
            f'<div class="ps-rows ae-links">{lk}</div></div></section>')


def deployment(s, txt, inner, head, use):
    """v487 (Partha: reimagine): site tabs, one per model; each shows where the parts of Revolte run."""
    CP = ('i-shield', 'Control plane', 'Approvals, policy, audit trail')
    SB = ('i-box', 'Agent sandboxes', 'Where runs execute')
    CODE = ('i-gh', 'Your code', 'Repositories and tickets')
    # (left zone items, right zone items, right zone name, right zone extra)
    place = [
        ([CP, SB], [CODE], 'Your organisation', ''),
        ([CP], [SB, CODE], 'Your AWS or Google Cloud account', logo('AWS') + logo('Google Cloud')),
        ([CP], [SB, CODE], "Your engineers' machines", '<span class="en-tz__t">$ revolte run</span>'),
        ([], [CP, SB, CODE], 'Your data centre', ''),
    ]
    def pill(it):
        return f'<li>{ICON(it[0])}<span><b>{it[1]}</b>{it[2]}</span></li>'
    def zone(name, items, extra, rv):
        body = ''.join(pill(x) for x in items) if items else '<li class="is-none"><span>Nothing runs here</span></li>'
        hd = (f'{ICON("i-mark")}<b>Revolte</b>' if rv else f'<b>{name}</b>') + (f'<em>{extra}</em>' if extra else '')
        return f'<div class="en-tz{" is-rv" if rv else ""}"><header>{hd}</header><ul>{body}</ul></div>'
    btn, pan = '', ''
    for i, d in enumerate(s.select('.a-dpgrid > div')):
        l = txt(d.select_one('.a-lab'))
        L, R, rn, ex = place[i]
        diag = (f'<div class="en-topo" aria-hidden="true">{zone("", L, "", True)}<i class="en-topo__w"></i>{zone(rn, R, ex, False)}</div>')
        btn += f'<button aria-selected="{"true" if i == 0 else "false"}" role="tab">{inner(d.h3)}{"<em class=en-soon>Soon</em>" if l == "Coming soon" else ""}</button>'
        pan += (f'<div class="a-tp{" a-on" if i == 0 else ""}" role="tabpanel"{"" if i == 0 else " hidden"}><div class="en-dpx">'
                f'<div class="en-dpx__l"><span class="ps-mono">{l}</span><h3>{inner(d.h3)}</h3><p>{txt(d.p)}</p></div>'
                f'<div class="en-dpx__r"><div class="au-uic"><div aria-hidden="true" class="x-ph" style="background-image:url(assets/img/tx-why-revolte.jpg)"></div>{diag}</div></div>'
                f'</div></div>')
    sm = s.select_one('.a-same')
    return (f'<section class="ps-cx au-sec en-dep" id="deploy"><div class="ps-w">{head(s)}'
            f'<div class="a-tabset lv-set en-dtabs"><div aria-label="Deployment models" class="a-tabs" role="tablist">{btn}</div>{pan}</div>'
            f'<div class="en-gbar en-gbar--b"><span>{ICON("i-shield")}<b>{txt(sm.b)}</b></span><em>{txt(sm.span)}</em></div>'
            f'</div></section>')
