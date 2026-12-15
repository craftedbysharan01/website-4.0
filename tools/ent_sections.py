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
    rys = [10, 76, 132, 186, 264, 352]; rox = [150, 0, 214, -64, 112, 40]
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
    pill = lambda ic, t: f'<div style="display:flex;justify-content:center;padding:8px 0 2px"><span class="rv-pill s-plain" style="gap:6px;padding:4px 10px;border:1px solid var(--rv-hl2);background:#0a0a0b"><svg class="i" style="width:12px;height:12px"><use href="#{ic}"></use></svg>{t}</span></div>'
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


STORY_BG = ['assets/ent/bg/story1.jpg', 'assets/ent/bg/story2.jpg', 'assets/ent/bg/story3.jpg']


def stories(s, txt, inner, head, use):
    cs = ''
    for i, d in enumerate(s.select('.a-story')):
        co = txt(d.select_one('.a-co'))
        base, _, rest = co.partition(' · ')
        cs += (f'<article class="en-story"><div class="en-story__v" style="background-image:url({STORY_BG[i % 3]})">{logo(base, "cust")}'
               + '</div>'  # v529 (Partha): no "IT Glue" sub-label next to the logo
               f'<div class="en-story__b"><span class="ps-mono">{txt(d.select_one(".a-ind"))}</span><h3>{inner(d.h3)}</h3><p>{txt(d.p)}</p>'
               f'<footer>{use("i-split")}<span>{txt(d.select_one(".a-wf .a-mut"))}</span></footer></div></article>')
    return f'<section class="ps-cx au-sec en-stories-s"><div class="ps-w">{head(s)}<div class="en-stories">{cs}</div></div></section>'


def governance(s, txt, inner, head, w1, w2, mx_note, ARROW):
    groups = {}
    for d in s.select('.a-secgrid > div'):
        groups.setdefault(txt(d.select_one('.a-cat')), []).append(d)
    claude = logo('Claude')
    vis = {
        'Governance': f'<div class="en-gv">{w1}</div>',
        'Data protection': '<div class="au-uic en-gvf"><div aria-hidden="true" class="x-ph" style="background-image:url(assets/ent/bg/gv1.jpg)"></div><div class="en-gvf__in"><div class="en-gv en-flow" aria-hidden="true"><div><span class="ps-mono">01</span><b>Your repository</b></div><i></i>'
                           '<div class="is-rv"><span class="ps-mono">02</span><b>Run sandbox</b><em>Encrypted in transit and at rest</em></div><i></i>'
                           '<div><span class="ps-mono">03</span><b>Removed</b><em>Code not retained</em></div></div>'
                           '<ul class="en-chips"><li>Never stored</li><li>Never used to train a model</li><li>Encrypted</li></ul></div></div>',
        'Access': '<div class="au-uic en-gvf"><div aria-hidden="true" class="x-ph" style="background-image:url(assets/ent/bg/gv2.jpg)"></div><div class="en-gvf__in"><div class="en-gv en-roles" aria-hidden="true"><div class="en-idp">' + ICON('i-lock') + '<b>SAML SSO</b><span>Your identity provider</span></div><i></i>'
                  '<ul><li><b>Admin</b></li><li><b>Team lead</b></li><li><b>Member</b></li></ul><i></i>'
                  '<div class="en-agent">' + ICON('i-bot') + '<span>Agent permissions never exceed the person who started the run</span></div></div></div></div>',
        'Execution': f'<div class="en-gv">{w2}</div><div class="en-model">{claude}<span>Claude models from Anthropic · choose per step</span></div>',
        'Compliance': f'<div class="en-gv en-seals">{seal("SOC 2")}{seal("GDPR")}</div>',
    }
    nav = ''.join(f'<li><a href="#gv-{i}"><i class="ps-mono">{i + 1:02d}</i>{g}</a></li>' for i, g in enumerate(groups))
    pan = ''
    for i, (g, ds) in enumerate(groups.items()):
        if g == 'Compliance':
            # v533 (Partha): one thing only. Big badge, then title, then description. No side badges, no background.
            cm = ''.join(f'<article>{seal("SOC 2" if "SOC" in txt(d.h3) else "GDPR")}<h3>{txt(d.h3)}</h3><p>{inner(d.p)}</p></article>' for d in ds)
            pan += f'<div class="en-gp" id="gv-{i}"><span class="ps-mono">{i + 1:02d} · {g}</span><div class="en-cmp">{cm}</div></div>'
            continue
        items = ''.join(f'<li><b>{txt(d.h3)}</b><span>{inner(d.p)}</span></li>' for d in ds)
        pan += f'<div class="en-gp" id="gv-{i}"><span class="ps-mono">{i + 1:02d} · {g}</span><ul class="en-gl">{items}</ul>{vis.get(g, "")}</div>'
    lk = ''.join(f'<a href="{a["href"]}"><span>{txt(a).replace(" →", "")}</span>{ARROW}</a>' for a in s.select('.wrap > a.a-doc'))
    return (f'<section class="ps-cx au-sec ps-cx--d x-dark dark en-gov" id="ent-security"><div class="ps-w">{head(s)}'
            f'<div class="en-gx"><nav aria-label="Governance and security"><ol>{nav}</ol></nav><div class="en-gps">{pan}</div></div>'
            f'<div class="ps-rows ae-links">{lk}</div></div></section>')


def deployment(s, txt, inner, head, use):
    """v530 (Partha: full freedom, reimagine). Four large cards in a 2x2 bento. Each card shows the real surface where that
    model runs, on the site's gradient photos: the Revolte web console, your cloud account with sandboxes inside your VPC,
    a terminal on an engineer's machine, and a rack in your data centre. Same governance bar underneath."""
    I = ICON
    dot = lambda c: f'<i class="en-k__d is-{c}"></i>'
    bar = lambda t: (f'<span class="en-k__bar"><span class="en-k__tl"><i></i><i></i><i></i></span><span class="en-k__t">{t}</span></span>')
    rows = (('Vulnerability remediation', 'payments-service', 'Running', 'a'),
            ('Framework upgrades', 'checkout-web', 'Waiting for approval', 'w'),
            ('Flaky test triage', 'orders-api', 'Done', 'g'))
    v1 = (f'<span class="en-k en-k--app">{bar("app.revolte.ai/runs")}<span class="en-k__body">'
          f'<span class="en-k__h"><b>Runs</b><span class="en-k__seg"><i class="on">Active</i><i>Done</i></span></span>'
          + ''.join(f'<span class="en-k__r">{dot(c)}<b>{n}</b><small>{r}</small><em class="is-{c}">{st}</em></span>' for n, r, st, c in rows)
          + '</span></span>')
    v2 = (f'<span class="en-k en-k--cloud"><span class="en-k__ch"><span class="en-k__prov"><i class="on">{logo("AWS")}</i><i>{logo("Google Cloud")}</i></span>'
          f'<span class="en-k__chip">Your account</span><span class="en-k__chip">eu-west-1</span></span>'
          f'<span class="en-k__vpc"><span class="en-k__vl">{I("i-lock")}Your VPC</span>'
          + ''.join(f'<span class="en-k__sb">{I("i-box")}<b>Agent sandbox</b><small>run {n}</small>{dot("g")}</span>' for n in ('2841', '2842', '2843'))
          + f'</span><span class="en-k__cp"><span>{I("i-mark")}<b>Revolte control plane</b></span><small>Approvals, policy, audit trail</small></span></span>')
    v3 = (f'<span class="en-k en-k--term">{bar("~/checkout-service")}<span class="en-k__code">'
          '<span><u>$</u> revolte run flaky-test-triage --local</span>'
          '<span class="g">✓ Sandbox ready on this machine</span>'
          '<span class="g">✓ Context loaded · checkout-service</span>'
          '<span class="a">● Running · step 3 of 7</span>'
          '<span class="m">→ Approval requested in Revolte</span>'
          '<span><u>$</u> <i class="en-k__cur"></i></span></span></span>')
    v4 = (f'<span class="en-k en-k--rack"><span class="en-k__ch"><span class="en-k__vl">{I("i-server")}Your data centre</span><span class="en-k__chip is-soon">Coming soon</span></span>'
          + ''.join(f'<span class="en-k__u">{I(ic)}<b>{n}</b><span class="en-k__led"><i></i><i></i><i></i></span></span>' for ic, n in (
              ('i-shield', 'Control plane'), ('i-box', 'Agent sandboxes'), ('i-gh', 'Your code')))
          + f'<span class="en-k__foot">{I("i-lock")}Nothing leaves your network</span></span>')
    vis = [v1, v2, v3, v4]
    BG = ['assets/ent/bg/cloud.jpg', 'assets/ent/bg/dep2.jpg', 'assets/ent/bg/dep3.jpg', 'assets/ent/bg/dep4.jpg']
    cards = ''
    for i, d in enumerate(s.select('.a-dpgrid > div')):
        cards += (f'<article class="en-dk"><div class="en-dk__v" style="background-image:url({BG[i]})" aria-hidden="true">{vis[i]}</div>'
                  f'<div class="en-dk__b"><span class="ps-mono">{txt(d.select_one(".a-lab"))}</span><h3>{inner(d.h3)}</h3><p>{txt(d.p)}</p></div></article>')
    sm = s.select_one('.a-same')
    return (f'<section class="ps-cx au-sec en-dep" id="deploy"><div class="ps-w">{head(s)}'
            f'<div class="en-dks">{cards}</div>'
            f'<div class="en-gbar en-gbar--b"><span>{ICON("i-shield")}<b>{txt(sm.b)}</b></span><em>{txt(sm.span)}</em></div>'
            f'</div></section>')
