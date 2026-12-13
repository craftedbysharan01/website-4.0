import json,math
#!/usr/bin/env python3
"""why-revolte.html (Why Revolte for enterprises) on the Solutions (ps5) template, same family as tools/build_audience.py.
Copy comes verbatim from src/why-revolte.html; the programme tabs and FAQ text below are copied from the Why Revolte artifact's
script (they are not in the src import). Internal flags and the reserved customer-quote slot are left out.
Components: css/aud.css (au-) plus the ae- block at its end. Don't hand-edit the generated page."""
import re
from bs4 import BeautifulSoup as BS
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from brands import seal, logo, tie, ph as phlogo, brandify
import ent_sections as EN
PAT='<svg class="bl-pat" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>'
def colog(n):
    base,_,rest=n.partition(' · ')
    return logo(base,'cust')+(f'<span class="ae-co__p">· {rest}</span>' if rest else '')
from build_audience import ROOT,SHELL,ARROW,PLUS,CK,use,icon,inner,txt,head,sec,plist
PH='background-image:url(assets/img/tx-why-revolte.jpg)'
# v537 (Partha): the two technologies each programme is about, as coloured logos above the heading (no container)
CLG=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ent-camp-logos.json')))
CLGP=[('spring-icon','java'),('snyk','dependabot'),('jest','playwright'),('java','kotlin-icon')]
CAMPS=[
 ('Framework upgrades','Spring Boot 2.7 → 3.3 across 140 services',[('Pilot','5 low-risk services',100,'Done'),('Phase 2','6 payments services',100,'Done'),('Phase 3','42 services',38,'In progress'),('Phase 4','87 services',0,'Scheduled')],
  'Builds and test suites pass, and behaviour is unchanged. Existing tests are never edited to make an upgrade pass.','Service owners approve each change. Your Head of Platform approves each new phase.'),
 ('Vulnerability remediation','All critical and high findings across your estate',[('Phase 1','Internet-facing, critical',100,'Done'),('Phase 2','Internet-facing, high',100,'Done'),('Phase 3','Internal, critical',55,'In progress'),('Phase 4','Internal, high',0,'Scheduled')],
  'A vulnerability counts as fixed only when a fresh scan confirms it is gone.','Security approves the plan. Service owners approve each fix.'),
 ('Test coverage','Untested modules, prioritised by risk and change frequency',[('Phase 1','20 highest-risk modules',100,'Done'),('Phase 2','Next 60 modules',70,'In progress'),('Phase 3','Remaining 140',0,'Scheduled')],
  "Each new test is proven to catch the defect it targets. Tests that can't fail are discarded.",'Your QE lead approves priorities. Module owners approve each pull request.'),
 ('Legacy migration','Legacy Java services moved to your target stack',[('Blueprint','Options, cost and risk',100,'Approved'),('Batch 1','12 components',100,'Done'),('Batch 2','30 components',20,'In progress'),('Batch 3','58 components',0,'Scheduled')],
  'Old and new versions are tested side by side to prove identical behaviour. A batch that fails is rolled back in full.','An architect approves the blueprint. Owners approve each batch.')]
GET='A pull request for every service, the test results behind it, and anything that needs a human decision flagged clearly.'
QS=[
 ('How is Revolte different from GitHub Copilot, Devin or Factory?','Copilot speeds up individual developers in their editor. Devin and Factory offer autonomous agents, typically rolled out through hands-on engagements. Revolte is a governed platform your teams adopt one workflow at a time, with shared context, approvals, sandboxed execution and a full audit trail.'),
 ('Does Revolte replace engineers?','No. Revolte takes on the repetitive work around the code, such as testing, upgrades, fixes and documentation. Your engineers make the decisions and approve what ships.'),
 ('What happens when an agent gets something wrong?',"Nothing reaches your main branch without approval. If a run can't verify its result, it stops and flags the problem for a person instead of guessing, and its sandbox is removed so nothing is left behind."),
 ('What does a pilot need from our team?','A workflow owner, the people who will approve its changes, and access to the repositories involved. Most pilots start with a backlog you already track, such as vulnerabilities or an overdue upgrade.'),
 ('Does Revolte work with our existing tools?','Yes. Revolte integrates natively with GitHub, Jira and Figma, connects to other tools, including internal ones, through MCP, and works alongside the coding assistants your engineers already use.'),
 ('Can we build our own workflows?','Yes. Workflow Studio lets your engineers build workflows or adapt templates from the library, then save them as reusable agents for every team.'),
 ('What happens to our data if we leave?','You can export your records at any time, and we delete your workspace data on request.')]
DOTS='<span class="au-dots"><i></i><i></i><i></i></span>'
def bar(t,s='',k=''): return f'<div class="au-win__bar">{DOTS}<span class="au-win__t">{t}</span>'+(f'<span class="au-win__s{k}">{s}</span>' if s else '')+'</div>'
def uic(w): return f'<div class="au-uic"><div aria-hidden="true" class="x-ph" style="{PH}"></div>{w}</div>'
def build():
    raw=open(ROOT+'/src/why-revolte.html').read().replace('{{AR}}','')
    meta=dict(re.findall(r'^(title|description): (.*)$',raw,re.M))
    src=BS(raw,'html.parser');m=src.find('main');S=m.find_all('section',recursive=False);out=[]
    # 1 hero (v2: own homepage, architecture infographic) + 2 customer logos + proof
    # v491 (Partha): logo marquee lives inside the hero, at its foot
    # v497 (Partha): hero stops after the diagram; logos, metrics and badges share the next section
    out.append(EN.hero(S[0],txt,inner,ARROW,PH))
    _l=EN.logos(S[1],txt).replace('<section class="en-logos x-dark dark">','<div class="en-logos en-logos--p">').replace('</section>','</div>')
    out.append(EN.proof(S[1],txt,inner).replace('<section class="en-proof x-dark dark">','<section class="en-proof en-proof--v2 x-dark dark">'+_l,1))
    # 3 challenge: three problem cards, each with its own infographic
    out.append(EN.challenge(S[2],txt,inner,head))
    # 4 how it works: a two-lane handoff diagram (Your teams lane / Revolte lane) on the Workflow Studio dotted canvas
    s=S[3];ds=s.select('.a-how > div')
    MARKF='<svg aria-hidden="true" viewBox="1.4 2 27.4 17" fill="none">'+str(BS(open('../index.html').read(),'html.parser').select_one('#nav .logo svg path'))+'</svg>'
    # v522 (Partha: start from scratch, Platform hero background, no card layout, my call on the layout).
    # One product screen, a single Revolte run from ticket to signed-off pull request, at Workflow Studio quality.
    # The three steps are annotations around it, joined by a line to the part of the screen they describe:
    # 01 (left) points at what your team set up, 02 (right) at the agents' work, 03 (left) at the gate and results.
    def ann(i,side):
        d=ds[i]
        return (f'<div class="en-wa__a a{i+1} is-{side}"><span class="en-wa__tag"><em>{i+1:02d}</em>{txt(d.select_one(".a-who2"))}</span>'
                f'<h3>{inner(d.h3)}</h3></div>')  # v537 (Partha): the screen carries the points; no bullet pointers beside it
    def row(ic,k,t,sub,st,cls=''):
        return (f'<li class="{cls}"><span class="ic">{use(ic)}</span><span class="k">{k}</span><span class="t"><b>{t}</b><small>{sub}</small></span><span class="st">{st}</span></li>')
    ok=lambda t='Done':f'<i class="ok">{use("i-check")}{t}</i>'
    top=(f'<div class="en-wa__top"><span class="rv-back">{use("i-chev")}</span><div><b>Framework upgrade</b><small>Run 482 · payments-service</small></div>'
         f'<span class="sp"></span><span class="rv-tabs"><i class="on">Run</i><i>Logs</i></span><span class="en-wa__live"><i></i>Running</span></div>')
    b1=(f'<div class="en-wa__b b1">{top}<p class="en-wa__lab">{use("i-usercheck")}Set by your team</p><ul>'
        +row('i-tpl','Workflow','Framework upgrade','From the library',ok('Selected'))
        +row('i-usercheck','Approvals','Tech lead approves the merge','Agents stop before merge',ok('Set'))
        +row('i-jira','Trigger','Ticket PAY-1042','From the backlog',ok('Started'))+'</ul></div>')
    b2=(f'<div class="en-wa__b b2"><p class="en-wa__lab">{MARKF}Revolte agents<span class="en-wa__sb">{use("i-box")}Secure sandbox</span></p><ul>'
        +row('i-search','Plan','Map the upgrade','Grounded in your codebase',ok())
        +row('i-code','Build','Update 38 files','Your standards applied',ok())
        +row('i-term','Test','412 tests passed','Existing tests untouched',ok())
        +row('i-refresh','Fix','2 failures fixed','Re-tested',ok())+'</ul></div>')
    b3=(f'<div class="en-wa__b b3"><p class="en-wa__lab">{use("i-usercheck")}Back with your team</p>'
        f'<div class="en-wa__gate"><span class="ic">{use("i-hand")}</span><span class="t"><b>Approval gate</b><small>Waiting for Tech lead</small></span>'
        f'<span class="en-wa__btns"><span class="rv-btn">Stop</span><span class="rv-btn">Adjust</span><span class="rv-btn pri">Approve</span></span></div>'
        f'<div class="en-wa__res"><span>{use("i-pr")}Pull request<b>{use("i-check")}</b></span><span>{use("i-check")}Tests<b>{use("i-check")}</b></span><span>{use("i-doc")}Report<b>{use("i-check")}</b></span></div>'
        f'<div class="en-wa__met"><span><small>Speed</small><b>3h 12m</b></span><span><small>Quality</small><b>412 / 412</b></span><span><small>Cost</small><b>$4.18</b></span></div></div>')
    stage=(f'<div class="en-wa">{ann(0,"l")}{b1}{b2}{ann(1,"r")}{ann(2,"l")}{b3}</div>')
    hd=(f'<div class="ps-cx__head en-hx__head"><span class="ps-mono ps-eb">{txt(s.select_one(".pg-eb"))}</span><h2 class="ps-h2">{"".join(f'<span class="h{k}">{x.strip()}{"." if not x.strip().endswith(".") else ""} </span>' for k,x in enumerate(t for t in txt(s.h2).split(". ") if t.strip()))}</h2>'
        f'<p class="ps-cx__lede">{inner(s.select_one(".pg-lede"))}</p></div>')
    nc=s.select_one('.a-notcopilot')
    out.append(sec('<div aria-hidden="true" class="en-how__ph"></div>'+hd+stage+f'<p class="ae-line ae-line--d"><b>{txt(nc.b)}</b><span>{txt(nc.span)}</span></p>',True,'en-how'))
    # 5 programmes (site tabs)
    s=S[4];tabs='';pan=''
    # v523 (Partha: cluttered, UI card not a real UI, left too heavy; wants space to breathe). Left = scope + two short
    # rules. Right = one real product screen (same build as the How Revolte works screen). "What you get" is the same
    # for every programme, so it moves into the screen's footer instead of repeating on the left.
    for i,(t,scope,ph,done,sign) in enumerate(CAMPS):
        tabs+=f'<button aria-selected="{"true" if i==0 else "false"}" role="tab">{t}</button>'
        first_sched=next((k for k,x in enumerate(ph) if x[3]=='Scheduled'),None)
        rows=''
        for k,(a_,b_,v,st) in enumerate(ph):
            cls='is-now' if st=='In progress' else ('is-done' if st in('Done','Approved') else '')
            stt=f'<i class="d"></i>{st}'
            if k==first_sched: cls='is-wait';stt=f'<span class="rv-btn pri">Approve</span>'
            rows+=f'<li class="{cls}"><span class="k">{a_}</span><b>{b_}</b><span class="pg"><i style="--v:{v}%"></i></span><span class="st">{stt}</span></li>'
        scr=(f'<div class="ae-pw"><div class="en-wa__top"><span class="rv-back">{use("i-chev")}</span><div><b>{t}</b></div>'
             f'<span class="sp"></span><span class="rv-tabs"><i class="on">Phases</i><i>Pull requests</i></span></div>'
             f'<div class="ae-pw__h"><span>Phase</span><span>Scope</span><span>Progress</span><span>Status</span></div><ol>{rows}</ol>'
             f'<div class="ae-pw__f"><span class="ps-mono">What you get</span><p>{GET}</p></div></div>')
        lg=''.join(f'<span title="{n}">{CLG[n]}</span>' for n in CLGP[i])
        pan+=(f'<div class="a-tp{" a-on" if i==0 else ""}" role="tabpanel"><div class="ae-camp__l"><div class="ae-camp__lg">{lg}</div><h3>{scope}</h3>'
              f'<dl class="ae-rl"><dt class="ps-mono">How you know it\'s done</dt><dd>{done}</dd><dt class="ps-mono">Who approves</dt><dd>{sign}</dd></dl></div>'
              f'<div class="ae-camp__r">{uic(scr)}</div></div>')
    sm=s.select_one('.a-sm');a=sm.a;lt=txt(a).replace(' →','');a.extract()
    out.append(sec(head(s)+f'<div class="a-tabset lv-set au-sol ae-camp"><div aria-label="Programme examples" class="a-tabs" role="tablist">{tabs}</div>{pan}</div><p class="ae-line ae-line--d"><span>{txt(sm)}</span><a href="workflows.html">{lt} {ARROW}</a></p>',True,'au-solx'))
    # 6 customer stories (reserved quote slot left out)
    out.append(EN.stories(S[5],txt,inner,head,use))
    # 7 governance and security
    s=S[6];sp=s.select('.a-split > div');mx=sp[0];au=sp[1]
    ths=[txt(x) for x in mx.select('thead th')];tr=''
    # v533 (Partha): policy screen reworked, no "example" text. One row per action with a single rule pill.
    for r in mx.select('tbody tr'):
        c=r.find_all('td');pill=''
        for j,x in enumerate(c[1:]):
            who=x.select_one('.a-who')
            if x.select_one('.a-dot'):
                pill=(f'<span class="ae-rule is-ok"><i></i>{ths[1]}</span>' if j==0 else f'<span class="ae-rule is-ap"><i></i>{txt(who) if who else ths[2]}</span>')
            elif x.select_one('.a-x'): pill=f'<span class="ae-rule is-no"><i></i>{ths[3]}</span>'
        tr+=f'<li><span>{txt(c[0])}</span>{pill}</li>'
    mh=mx.select('.a-sfh span');ah=au.select('.a-sfh span')
    t1=txt(mh[0]).replace(' · Example','').replace(' · example','')
    lg=f'<div class="ae-pol__lg"><span class="ae-rule is-ok"><i></i>{ths[1]}</span><span class="ae-rule is-ap"><i></i>{ths[2]}</span><span class="ae-rule is-no"><i></i>{ths[3]}</span></div>'
    w1=f'<div class="au-win ae-pol">{bar(t1,txt(mh[1]))}<div class="ae-pol__h"><span>{ths[0]}</span></div><ol>{tr}</ol>{lg}</div>'
    log=''
    for d in au.select('.a-code > div'):
        t,rest=txt(d).split(' · ',1);fl='red' in (d.get('style') or '')
        log+=f'<li class="{"is-fl" if fl else ""}"><time>{t}</time><i></i><span>{rest}</span></li>'
    w2=f'<div class="au-win">{bar(txt(ah[0]),txt(ah[1])," is-ok")}<ol class="au-tl">{log}</ol></div>'
    out.append(EN.governance(s,txt,inner,head,uic(w1),uic(w2),txt(mx.select_one('.a-illu')),ARROW))
    # 8 context studio
    s=S[7];sp=s.select_one('.a-split');sf=sp.select_one('.a-sf');hd=sf.select('.a-sfh span');core=sf.select_one('.a-gcore');cl=txt(core.select_one('.a-lab'));core.select_one('.a-lab').extract()
    nodes=''
    for n in sf.select('.a-ggrid .a-node'):
        l=txt(n.select_one('.a-lab'));n.select_one('.a-lab').extract();nodes+=f'<li><span class="ps-mono">{l}</span><p>{txt(n)}</p></li>'
    w=f'<div class="au-win">{bar(txt(hd[0]),txt(hd[1]))}<div class="ae-graph"><div class="ae-core"><span class="ps-mono">{cl}</span><p>{inner(core)}</p></div><ul>{nodes}</ul><p class="ae-graph__n">{txt(sf.select_one(".a-illu"))}</p></div></div>'
    # v533 (Partha: rework the UI card): the real Context Studio app screen, cropped inside the photo frame
    ct=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','context-studio.html')).read();j0=ct.index('<div class="x-shot');j1=ct.index('<section',j0)
    cshot=ct[j0:j1].rstrip()
    while len(re.findall(r'<div\b',cshot))<cshot.count('</div>'): cshot=cshot[:cshot.rindex('</div>')].rstrip()
    w=f'<div class="au-uic en-csf"><div aria-hidden="true" class="x-ph" style="{PH}"></div><div class="en-csf__in">{cshot}</div></div>'
    # v535 (Partha): the two points move under the text on the left, as two rows; the screen on the right grows to match. One screen, no scroll.
    out.append(sec(f'<div class="au-split en-css"><div class="en-css__l">{head(sp)}<div class="ae-below">{plist(sp.select_one(".a-plist"),False)}</div></div><div class="au-split__r">{w}</div></div>',False,'en-cs'))
    # 9 delivery intelligence
    s=S[8];sp=s.select_one('.a-split');sf=sp.select_one('.a-sf');hd=sf.select('.a-sfh span');t=sf.table;ths=[txt(x) for x in t.select('thead th')];rows=''
    for r in t.select('tbody tr'):
        c=[txt(x) for x in r.find_all('td')]
        rows+=f'<tr><th scope="row">{c[0]}</th><td data-l="{ths[1]}">{c[1]}</td><td data-l="{ths[2]}"><span class="ae-pct"><i><u style="--v:{c[2].rstrip("%")}"></u></i>{c[2]}</span></td><td data-l="{ths[3]}">{c[3]}</td></tr>'
    ft=sf.select('.a-sfb span')
    w=f'<div class="au-win">{bar(txt(hd[0]),txt(hd[1]))}<table class="ae-di"><thead><tr>'+''.join(f'<th>{x}</th>' for x in ths)+f'</tr></thead><tbody>{rows}</tbody></table><div class="ae-wf"><span>{txt(ft[0])}</span><span>{txt(ft[1]).replace(" →","")}</span></div></div>'
    extra=sp.select('div > p:not(.pg-lede):not(.a-illu)')
    hh=head(sp)[:-6]+(f'<p class="ps-cx__lede ae-l2">{inner(extra[0])}</p>' if extra else '')+'</div>'
    # v525 (Partha): no right column. Title + eyebrow left, description right, then the real Delivery Intelligence app
    # screen full width (same screen as the Delivery Intelligence page hero), cropped and faded out.
    dt=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','delivery-intelligence.html')).read();i0=dt.index('<div class="x-shot');i1=dt.index('<section',i0)
    shot=dt[i0:i1];shot=shot[:shot.rindex('</div></div></div>')]  # drop the x-stage/wrap closers
    shot=shot[:shot.rindex('</div>')] if shot.count('<div')<shot.count('</div>') else shot
    ex=f'<p class="ps-cx__lede ae-l2">{inner(extra[0])}</p>' if extra else ''
    hd2=(f'<div class="ps-cx__head en-dih"><div><span class="ps-mono ps-eb">{inner(sp.select_one(".pg-eb"))}</span><h2 class="ps-h2">{inner(sp.find("h2"))}</h2></div>'
         f'<div><p class="ps-cx__lede">{inner(sp.select_one(".pg-lede"))}</p>{ex}</div></div>')
    out.append(sec(f'{hd2}<div class="en-dis"><div aria-hidden="true" class="x-ph" style="background-image:url(assets/ent/bg/di.jpg)"></div><div class="en-dis__in">{shot}</div></div>',True,'en-di'))
    # 10 deployment
    out.append(EN.deployment(S[9],txt,inner,head,use))
    # 11 working with Revolte
    s=S[10]
    # v524 (Partha): phases on the site's timeline layout (Solutions Modernisation .ps-tl: ruler, orange line, staggered rows)
    TLI=['i-play','i-chart','i-layers','i-trend'];WHO=[('i-usercheck','Your team',0),('i-chart','Delivery Intelligence',1),('i-usercheck','Every team',0),('i-usercheck','Your engineers',0)]
    ph=s.select('.a-tl > div')
    ticks=''.join('<i class="b"></i>' if k%4==0 else '<i></i>' for k in range(33))
    labs=''.join(f'<span style="left:{k*25}%">{txt(d.select_one(".a-lab"))}</span>' for k,d in enumerate(ph))
    lis=''.join(f'<li class="ps-tl__c" style="--x:{k*16}%"><span aria-hidden="true" class="ps-tl__ic"><svg class="i"><use href="#{TLI[k]}"></use></svg></span><div class="ps-tl__m"><h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></div><span class="ps-tl__who{" ps-tl__who--rv" if WHO[k][2] else ""}"><svg class="i"><use href="#{WHO[k][0]}"></use></svg>{WHO[k][1]}</span></li>' for k,d in enumerate(ph))
    st=f'<div class="ps-tl en-ptl"><div aria-hidden="true" class="ps-tl__ruler"><div class="ps-tl__ticks">{ticks}</div><div class="ps-tl__labs">{labs}</div></div><ol class="ps-tl__list">{lis}</ol></div>'
    # v531 (Partha: "what does this even mean"): give the block a plain label and an icon per item so it reads at a glance
    INI=['i-usercheck','i-rocket','i-doc','i-clock']
    inc=''.join(f'<div><span class="en-inc__i"><svg class="i"><use href="#{INI[k]}"></use></svg></span><h3>{txt(d.h3)}</h3><p>{inner(d.p)}</p></div>' for k,d in enumerate(s.select('.a-inc > div')))
    pb=s.select_one('.a-pricebox');pl=''.join(f'<li>{CK}<span>{inner(li)}</span></li>' for li in pb.select('li'))
    bt=s.select_one('.a-built')
    out.append(sec(head(s)+f'{st}<div class="ae-wwr"><div class="ae-inc">{inc}</div><div class="ae-price"><div aria-hidden="true" class="x-ph" style="background-image:url(assets/ent/bg/price.jpg)"></div><span class="ps-mono">{txt(pb.select_one(".a-lab"))}</span><h3>{inner(pb.h3)}</h3><ul>{pl}</ul><a class="ps-btn ps-btn--w" href="#demo">{txt(pb.select_one("a.btn"))} {ARROW}</a></div></div><div class="ae-built"><b>{txt(bt.select_one(".a-k"))}</b><div><h3>{inner(bt.h3)}</h3><p>{txt(bt.p)}</p></div></div>',True,'ae-work'))
    # 12 evaluation resources + FAQ
    s=S[11];RH={'Trust Center: policies, sub-processors and the SOC 2 report':'#ent-security','How to evaluate AI SDLC platforms':'glossary-ai-sdlc.html','Governing AI agents in the software lifecycle':'glossary-agent-governance.html'}
    # v488 (Partha): illustrated cards, cover image + a small illustration per resource
    CV=['assets/ent/bg/res1.jpg','assets/ent/bg/res2.jpg','assets/ent/bg/res3.jpg']  # v532: Enterprise-only backgrounds
    IL=[f'<span class="en-rc__seals">{seal("SOC 2 Type 2")}{seal("GDPR")}</span>',
        '<span class="en-rc__doc"><i class="is-h"></i>'+''.join(f'<span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg><i style="width:{w}%"></i></span>' for w in (78,62,84,56))+'</span>',
        '<span class="en-rc__flow">'+''.join(f'<span><svg class="i"><use href="#{ic}"></use></svg>{t}</span>' for ic,t in (('i-bot','Agent'),('i-usercheck','Approval'),('i-list','Audit')))+'</span>']
    res=''.join(f'<a class="en-rc" href="{RH.get(txt(a.b),a["href"])}"><span class="en-rc__v" style="background-image:url({CV[k%3]})" aria-hidden="true">{IL[k%3]}</span><span class="en-rc__b"><span class="ps-mono">{txt(a.select_one(".a-lab"))}</span><b>{txt(a.b)}</b>{ARROW}</span></a>' for k,a in enumerate(s.select('.a-res a')))
    out.append(sec(f'<div class="ps-cx__head"><span class="ps-mono ps-eb">{txt(s.select_one(".pg-eb"))}</span></div><div class="ae-res">{res}</div>',False,'ae-eval'))
    qs=''.join(f'<div class="q"><button aria-expanded="false" type="button">{q}{PLUS}</button><div class="a" role="region"><p>{a}</p></div></div>' for q,a in QS)
    out.append(f'<section class="faq pg-faq" id="faq"><div class="wrap g"><div class="l rv"><span class="mono">FAQ</span><h2>{inner(s.h2)}</h2></div><div class="pg-qs rv">{qs}</div></div></section>')
    # 13 siblings
    s=S[12];rows=''.join(f'<a href="{a["href"]}"><b>{(lambda t:t[0].upper()+t[1:])(txt(a.select_one(".a-lab")).replace("For ",""))}</b><span>{inner(a.h3)}</span>{ARROW}</a>' for a in s.select('.a-siblings a'))
    out.append(f'<section class="ps-under x-dark dark au-sib"><div class="ps-w"><span class="ps-mono ps-eb">{txt(s.select_one(".pg-eb"))}</span><h2 class="ps-h2">{inner(s.h2)}</h2><div class="ps-rows">{rows}</div></div></section>')
    # 14 demo (the form is replaced by the site-wide Book a demo popup)
    # v525 (Partha): centred title + Book a demo + Start free on the gradient photo; no eyebrow, lede or agenda
    s=S[13]
    out.append(f'<section class="ps-close x-dark dark ae-demo en-close" id="demo"><div aria-hidden="true" class="x-ph" style="background-image:url(assets/ent/bg/close.jpg)"></div><div class="ps-w"><div class="ps-close__g"><h2>{inner(s.h2)}</h2><div class="ps-ctas"><a class="ps-btn ps-btn--w" href="#">Book a demo {ARROW}</a><a class="ps-btn ps-btn--d" href="#">Start free</a></div></div></div></section>')
    doc=BS(SHELL,'html.parser');main=doc.find('main')
    main['id']='p-enterprises';main['class']=['x-nn','pg','ax','ps5','aud','aent']
    sprite=str(main.select_one('svg.rv-sprite') or '')
    main.clear();main.append(BS(sprite+'\n'+'\n'.join(out),'html.parser'))
    if not doc.find('link',href='css/aud.css'): doc.find('link',href='css/ps5.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/aud.css'))
    if not doc.find('link',href='css/ent.css'): doc.find('link',href='css/aud.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/ent.css'))
    doc.title.string=meta.get('title','Revolte')
    d=doc.find('meta',attrs={'name':'description'})
    if d and meta.get('description'): d['content']=meta['description']
    for x in doc.find_all('script',type='application/ld+json'): x.decompose()
    ld=src.find('script',type='application/ld+json')
    # v532 (Partha: never reuse the site's existing photos on Enterprise): every remaining shared photo gets its own new one
    _pool=iter(['assets/ent/bg/hero.jpg','assets/ent/bg/win0.jpg','assets/ent/bg/win1.jpg','assets/ent/bg/win2.jpg','assets/ent/bg/win3.jpg','assets/ent/bg/win4.jpg','assets/ent/bg/win5.jpg','assets/ent/bg/win6.jpg'])
    _h=str(doc);import re as _re
    _h=_re.sub(r'assets/img/tx-[a-z-]+\.jpg',lambda m:next(_pool),_h)
    doc=BS(_h,'html.parser')
    html=str(doc).replace('</body>',(str(ld)+'\n' if ld else '')+'<script src="js/rv.js" defer></script>\n<script src="js/ent.js" defer></script>\n'+"<script>(function(){var c=document.querySelectorAll('.au-stat,.au-steps,.au-canvas,.au-pairs,.ae-waves,.ae-di,.ae-nums,.ae-flow,.en-num,.en-cc,.en-gp,.ps-tl');if(!('IntersectionObserver'in window)){[].forEach.call(c,function(x){x.classList.add('is-in')});return}[].forEach.call(c,function(x){var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){x.classList.add('is-in');io.disconnect()}},{threshold:.25});io.observe(x)})})();</script>\n</body>")
    html=re.sub(r'<p class="au-note">Illustrative[^<]*</p>','',html)  # v507 (Partha): no 'Illustrative example' notes on this page
    html=brandify(html)
    open(ROOT+'/why-revolte.html','w').write(html);print('why-revolte',len(out),'sections')
if __name__=='__main__': build()
