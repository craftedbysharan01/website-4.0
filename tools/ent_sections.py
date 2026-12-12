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
    return f'''<section class="en-hero x-dark dark" id="top">
<div aria-hidden="true" class="en-hero__bg" style="{PH}"></div>
<div class="ps-w en-hero__c">
<h1 class="en-h1">{inner(h.h1).replace("across ", "across<br/>", 1).replace("engineering. ", "engineering.<br/>", 1)}</h1>
<p class="en-lede">Revolte turns your delivery standards into AI workflows every team runs the same way, with approvals you define, sandboxed runs and a full audit trail.</p>
<div class="ps-ctas en-ctas"><a class="ps-btn ps-btn--w" href="#">{txt(ct[0])} {ARROW}</a><a class="ps-btn ps-btn--d" href="#ent-security">{txt(ct[1])}</a></div>
</div>
<div class="ps-w"><div class="en-arch" aria-label="Every team's work runs through Revolte: shared workflows, approvals, sandboxed execution and an audit trail, connected to your systems and cloud.">
<svg aria-hidden="true" class="en-wires"></svg>
<div class="en-side en-side--l"><span class="ps-mono">Every team</span><ul>{tl}</ul></div>
<div class="en-hub">
<div class="en-mk" data-w="core" aria-label="Revolte"><span class="en-mk__k">{ICON("i-mark")}</span></div>
<ul class="en-chips2">{lay}</ul>
</div>
<div class="en-side en-side--r"><span class="ps-mono">Your systems and cloud</span><ul>{sl}</ul></div>
</div>
</div>
<ul class="en-trust">{tr}</ul>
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
        nums += f'<div class="en-num"><span class="ps-mono">{a}</span><b>{bb}</b><p>{inner(d.p)}</p>{vis[i]}</div>'
    rb = {'TiE50': tie(), '#4': phlogo()}
    pat = '<svg class="bl-pat" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>'
    tiles = ''.join(f'<li>{rb.get(txt(x.b), pat)}<b>{txt(x.b)}</b><span>{txt(x).replace(txt(x.b), "", 1).strip()}</span></li>' for x in s.select('.a-recog span'))
    tiles += f'<li>{seal("SOC 2")}<b>SOC 2 Type 2</b><span>Independently audited</span></li><li>{seal("GDPR")}<b>GDPR</b><span>DPA in every Enterprise agreement</span></li>'
    return (f'<section class="en-proof x-dark dark"><div class="ps-w"><div class="en-nums">{nums}</div>'
            f'<p class="au-note">{txt(s.select_one(".a-fine"))}</p><ul class="en-tiles">{tiles}</ul></div></section>')


def logos(s, txt):
    lb = s.select_one('.a-logobar')
    names = [txt(x) for x in lb.find_all('span')[1:]]
    row = ''.join(f'<li>{logo(n, "cust")}</li>' for n in names)
    return (f'<section class="en-logos x-dark dark"><div class="ps-w"><span class="ps-mono">{txt(lb.select_one(".a-lab"))}</span></div>'
            f'<div class="en-mq"><ul>{row}</ul><ul aria-hidden="true">{row}</ul></div></section>')


def challenge(s, txt, inner, head):
    lis = s.select('.a-plist li')
    v = [
        # speed stops at the editor
        '<div class="en-cv en-cv--pipe" aria-hidden="true"><ol>'
        '<li class="is-fast"><span>Editor</span><em>AI</em></li><li><span>Testing</span><em>waits</em></li><li><span>Review</span><em>waits</em></li>'
        '<li><span>Security fixes</span><em>waits</em></li><li><span>Upgrades</span><em>waits</em></li><li><span>Release</span><em>waits</em></li></ol></div>',
        # every team uses AI differently
        '<div class="en-cv en-cv--teams" aria-hidden="true">' + ''.join(
            f'<div><span>{t}</span><i><u style="--v:{v}%"></u></i></div>' for t, v in (('Team A', 82), ('Team B', 41), ('Team C', 63), ('Team D', 28))) +
        '<p class="ps-mono">No shared standard</p></div>',
        # risk can't approve what it can't see
        '<div class="en-cv en-cv--blind" aria-hidden="true"><ul><li>Agent changed 14 files</li><li>Agent opened a pull request</li><li>Agent touched payments config</li></ul>'
        '<div class="en-cv__eye"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M3 3l18 18M10.6 5.1A9.8 9.8 0 0 1 12 5c5 0 9 4.5 10 7a13 13 0 0 1-2.7 3.9M6.1 6.2C3.9 7.7 2.5 9.8 2 12c1 2.5 5 7 10 7 1.8 0 3.4-.5 4.8-1.3"/></svg><span>No approvals · no audit trail</span></div></div>',
    ]
    cards = ''.join(f'<article class="en-cc">{v[i]}<div><i class="ps-mono">{i + 1:02d}</i><h3>{inner(li.b)}</h3><p>{inner(li.span)}</p></div></article>' for i, li in enumerate(lis))
    return (f'<section class="ps-cx au-sec ps-cx--d x-dark dark en-chal"><div class="ps-w">{head(s)}<div class="en-cards">{cards}</div></div></section>')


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
