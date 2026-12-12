#!/usr/bin/env python3
"""why-revolte.html (Why Revolte for enterprises) on the Solutions (ps5) template, same family as tools/build_audience.py.
Copy comes verbatim from src/why-revolte.html; the programme tabs and FAQ text below are copied from the Why Revolte artifact's
script (they are not in the src import). Internal flags and the reserved customer-quote slot are left out.
Components: css/aud.css (au-) plus the ae- block at its end. Don't hand-edit the generated page."""
import re
from bs4 import BeautifulSoup as BS
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from brands import logo, tie, ph as phlogo, brandify
PAT='<svg class="bl-pat" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>'
def colog(n):
    base,_,rest=n.partition(' · ')
    return logo(base,'cust')+(f'<span class="ae-co__p">· {rest}</span>' if rest else '')
from build_audience import ROOT,SHELL,ARROW,PLUS,CK,use,icon,inner,txt,head,sec,plist
PH='background-image:url(assets/img/tx-why-revolte.jpg)'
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
    # 1 hero
    h=S[0];ct=h.select('.pg-ctas a');eb=txt(h.select_one('.pg-eb')).split(' · ');sf=h.select_one('.a-sf');hd=sf.select('.a-sfh span')
    kv=''.join(f'<div><dt>{txt(dt)}</dt><dd>{inner(dd)}</dd></div>' for dt,dd in zip(sf.select('dt'),sf.select('dd')))
    acts=''.join(f'<span class="{"is-p" if i==0 else ""}">{txt(a)}</span>' for i,a in enumerate(sf.select('.a-acts span')))
    w=f'<div class="au-win">{bar(txt(hd[0]),txt(hd[1]))}<div class="ae-run"><h3>{inner(sf.h3)}</h3><span class="au-win__s is-hold">{txt(sf.select_one(".a-st"))}</span></div><dl class="au-kv">{kv}</dl><div aria-hidden="true" class="ae-acts">{acts}</div></div>'
    tr=''.join(f'<li>{CK}{txt(b)}</li>' for b in h.select('.a-badge'))
    out.append(f'''<section class="ps-hero x-dark dark au-hero">
<div class="ps-w">
<div class="ps-hero__top"><nav aria-label="Breadcrumb" class="ps-crumb"><span>{eb[0]}</span><span>/</span><span>{eb[1]}</span></nav><h1 class="ps-sr">Revolte for enterprises</h1></div>
<div class="ps-hero__g">
<p class="ps-dh">{inner(h.h1)}</p>
<div class="ps-hero__r"><p class="ps-lede">{inner(h.select_one('.pg-lede'))}</p><div class="ps-ctas"><a class="ps-btn ps-btn--w" href="#">{txt(ct[0])} {ARROW}</a><a class="ps-btn ps-btn--d" href="{ct[1]['href']}">{txt(ct[1])}</a></div></div>
</div>
</div>
<div class="ps-band ps-band--ui">
<div aria-hidden="true" class="x-ph" style="{PH}"></div>
<div class="ps-band__ui">{w}<p class="au-illu">{txt(h.select_one('.a-illu'))}</p></div>
</div>
<ul class="au-trust">{tr}</ul>
</section>''')
    # 2 outcomes, customers, recognition
    s=S[1];nums=''
    for d in s.select('.a-stats > div'):
        k=txt(d.select_one('.a-k'));a,b=k.rsplit(' ',1)
        nums+=f'<div><span class="ps-mono">{a}</span><b>{b}</b><p>{inner(d.p)}</p></div>'
    lb=s.select_one('.a-logobar');names=''.join(f'<li>{logo(txt(x))}</li>' for x in lb.find_all('span')[1:])
    RB={'TiE50':tie(),'#4':phlogo()};rec=''.join(f'<li>{RB.get(txt(x.b),PAT)}<div><b>{txt(x.b)}</b><span>{txt(x).replace(txt(x.b),"",1).strip()}</span></div></li>' for x in s.select('.a-recog span'))
    out.append(sec(f'<div class="ae-nums">{nums}</div><p class="au-note">{txt(s.select_one(".a-fine"))}</p><div class="ae-logos"><span class="ps-mono">{txt(lb.select_one(".a-lab"))}</span><ul>{names}</ul></div><ul class="ae-rec">{rec}</ul>',True,'ae-out'))
    # 3 challenge
    s=S[2];rows=''.join(f'<div><i>{i+1:02d}</i><h3>{inner(li.b)}</h3><p>{inner(li.span)}</p></div>' for i,li in enumerate(s.select('.a-plist li')))
    out.append(sec(head(s)+f'<div class="au-rows">{rows}</div>',True,'au-press'))
    # 4 how it works: a two-lane handoff diagram (Your teams lane / Revolte lane) on the Workflow Studio dotted canvas
    s=S[3];ds=s.select('.a-how > div');nodes=''
    POS=[(2,1),(3,2),(4,1)]
    for i,d in enumerate(ds):
        who=txt(d.select_one('.a-who2'));rv=who=='Revolte';c,r=POS[i]
        nodes+=(f'<div class="ae-node{" is-rv" if rv else ""}" style="grid-column:{c};grid-row:{r}"><header>{use("i-bot" if rv else "i-usercheck")}<span>{who}</span>'
                +('<em class="ae-live"><i></i>Running</em>' if rv else f'<em>{i+1:02d}</em>')+f'</header><h3>{inner(d.h3)}</h3><ol>'
                +''.join(f'<li><i>{j+1:02d}</i><span>{inner(li)}</span></li>' for j,li in enumerate(d.select('li')))+'</ol></div>')
    lanes=('<span class="ae-lane" style="grid-row:1">'+use('i-usercheck')+'Your teams</span><span class="ae-lane is-rv" style="grid-row:2">'+use('i-bot')+'Revolte</span>'
           '<i aria-hidden="true" class="ae-wire ae-wire--dn" style="grid-column:3;grid-row:1"></i><i aria-hidden="true" class="ae-wire ae-wire--up" style="grid-column:4;grid-row:2"></i>')
    hd=(f'<div class="ps-cx__head ae-hsplit"><div><span class="ps-mono ps-eb">{txt(s.select_one(".pg-eb"))}</span><h2 class="ps-h2">{inner(s.h2)}</h2></div>'
        f'<p class="ps-cx__lede">{inner(s.select_one(".pg-lede"))}</p></div>')
    nc=s.select_one('.a-notcopilot')
    out.append(sec(hd+f'<div class="ae-flow"><div class="ae-lanes">{lanes}{nodes}</div></div><p class="ae-line"><b>{txt(nc.b)}</b><span>{txt(nc.span)}</span></p>',False,'ae-howsec'))
    # 5 programmes (site tabs)
    s=S[4];tabs='';pan=''
    for i,(t,scope,ph,done,sign) in enumerate(CAMPS):
        tabs+=f'<button aria-selected="{"true" if i==0 else "false"}" role="tab">{t}</button>'
        wv=''.join(f'<li class="{"is-now" if st=="In progress" else ("is-done" if st in("Done","Approved") else "")}"><span class="ps-mono">{a}</span><div><b>{b}</b><i><u style="--v:{v}"></u></i></div><em>{st}</em></li>' for a,b,v,st in ph)
        rules=''.join(f'<div><span class="ps-mono">{a}</span><p>{b}</p></div>' for a,b in (("How you know it's done",done),('Who approves',sign),('What you get',GET)))
        pan+=f'<div class="a-tp{" a-on" if i==0 else ""}" role="tabpanel"><div class="ae-camp__l"><h3>{scope}</h3><div class="ae-rules">{rules}</div></div><div class="ae-camp__r">'+uic(f'<div class="au-win">{bar("Programme · "+t,"Phased rollout")}<ol class="ae-waves">{wv}</ol></div>')+'<p class="au-note">Illustrative example.</p></div></div>'
    sm=s.select_one('.a-sm');a=sm.a;lt=txt(a).replace(' →','');a.extract()
    out.append(sec(head(s)+f'<div class="a-tabset lv-set au-sol ae-camp"><div aria-label="Programme examples" class="a-tabs" role="tablist">{tabs}</div>{pan}</div><p class="ae-line ae-line--d"><span>{txt(sm)}</span><a href="workflows.html">{lt} {ARROW}</a></p>',True,'au-solx'))
    # 6 customer stories (reserved quote slot left out)
    s=S[5];cs=''
    for d in s.select('.a-story'):
        cs+=f'<div><span class="ps-mono">{txt(d.select_one(".a-ind"))}</span><b class="ae-co">{colog(txt(d.select_one(".a-co")))}</b><h3>{inner(d.h3)}</h3><p>{txt(d.p)}</p><footer><span>{use("i-split")}{txt(d.select_one(".a-wf .a-mut"))}</span></footer></div>'
    out.append(sec(head(s)+f'<div class="ae-stories">{cs}</div>'))
    # 7 governance and security
    s=S[6];sp=s.select('.a-split > div');mx=sp[0];au=sp[1]
    ths=[txt(x) for x in mx.select('thead th')];tr=''
    for r in mx.select('tbody tr'):
        c=r.find_all('td');cells=''
        for j,x in enumerate(c[1:]):
            who=x.select_one('.a-who');mark=''
            if x.select_one('.a-dot'): mark=f'<i class="ae-dot{" is-ap" if j==1 else ""}"></i>'+(f'<span>{txt(who)}</span>' if who else '')
            elif x.select_one('.a-x'): mark='<i class="ae-no">×</i>'
            cells+=f'<td data-l="{ths[j+1]}">{mark}</td>'
        tr+=f'<tr><th scope="row">{txt(c[0])}</th>{cells}</tr>'
    mh=mx.select('.a-sfh span');ah=au.select('.a-sfh span')
    w1=f'<div class="au-win">{bar(txt(mh[0]),txt(mh[1]))}<table class="ae-mx"><thead><tr>'+''.join(f'<th>{t}</th>' for t in ths)+f'</tr></thead><tbody>{tr}</tbody></table></div>'
    log=''
    for d in au.select('.a-code > div'):
        t,rest=txt(d).split(' · ',1);fl='red' in (d.get('style') or '')
        log+=f'<li class="{"is-fl" if fl else ""}"><time>{t}</time><i></i><span>{rest}</span></li>'
    w2=f'<div class="au-win">{bar(txt(ah[0]),txt(ah[1])," is-ok")}<ol class="au-tl">{log}</ol></div>'
    groups={}
    for d in s.select('.a-secgrid > div'): groups.setdefault(txt(d.select_one('.a-cat')),[]).append(d)
    GI={'Governance':'i-usercheck','Data protection':'i-shield','Access':'i-eye','Execution':'i-box','Compliance':'i-check'}
    gr=''.join(f'<div><header>{use(GI.get(g,"i-check"))}<span>{g}</span></header><ul>'+''.join(f'<li><b>{txt(d.h3)}</b><span>{inner(d.p)}</span></li>' for d in ds)+'</ul></div>' for g,ds in groups.items())
    lk=''.join(f'<a href="{a["href"]}"><span>{txt(a).replace(" →","")}</span>{ARROW}</a>' for a in s.select('.wrap > a.a-doc'))
    out.append(f'<section class="ps-cx au-sec ps-cx--d x-dark dark ae-gov" id="ent-security"><div class="ps-w">{head(s)}<div class="ae-two"><div>{uic(w1)}<p class="au-note">{txt(mx.select_one(".a-illu"))}</p></div><div>{uic(w2)}<p class="au-note">{txt(au.select_one(".a-illu"))}</p></div></div><div class="ae-sg">{gr}</div><div class="ps-rows ae-links">{lk}</div></div></section>')
    # 8 context studio
    s=S[7];sp=s.select_one('.a-split');sf=sp.select_one('.a-sf');hd=sf.select('.a-sfh span');core=sf.select_one('.a-gcore');cl=txt(core.select_one('.a-lab'));core.select_one('.a-lab').extract()
    nodes=''
    for n in sf.select('.a-ggrid .a-node'):
        l=txt(n.select_one('.a-lab'));n.select_one('.a-lab').extract();nodes+=f'<li><span class="ps-mono">{l}</span><p>{txt(n)}</p></li>'
    w=f'<div class="au-win">{bar(txt(hd[0]),txt(hd[1]))}<div class="ae-graph"><div class="ae-core"><span class="ps-mono">{cl}</span><p>{inner(core)}</p></div><ul>{nodes}</ul><p class="ae-graph__n">{txt(sf.select_one(".a-illu"))}</p></div></div>'
    out.append(sec(f'<div class="au-split">{head(sp)}<div class="au-split__r">{uic(w)}</div></div><div class="ae-below">{plist(sp.select_one(".a-plist"),False)}</div>'))
    # 9 delivery intelligence
    s=S[8];sp=s.select_one('.a-split');sf=sp.select_one('.a-sf');hd=sf.select('.a-sfh span');t=sf.table;ths=[txt(x) for x in t.select('thead th')];rows=''
    for r in t.select('tbody tr'):
        c=[txt(x) for x in r.find_all('td')]
        rows+=f'<tr><th scope="row">{c[0]}</th><td data-l="{ths[1]}">{c[1]}</td><td data-l="{ths[2]}"><span class="ae-pct"><i><u style="--v:{c[2].rstrip("%")}"></u></i>{c[2]}</span></td><td data-l="{ths[3]}">{c[3]}</td></tr>'
    ft=sf.select('.a-sfb span')
    w=f'<div class="au-win">{bar(txt(hd[0]),txt(hd[1]))}<table class="ae-di"><thead><tr>'+''.join(f'<th>{x}</th>' for x in ths)+f'</tr></thead><tbody>{rows}</tbody></table><div class="ae-wf"><span>{txt(ft[0])}</span><span>{txt(ft[1]).replace(" →","")}</span></div></div>'
    extra=sp.select('div > p:not(.pg-lede):not(.a-illu)')
    hh=head(sp)[:-6]+(f'<p class="ps-cx__lede ae-l2">{inner(extra[0])}</p>' if extra else '')+'</div>'
    out.append(sec(f'<div class="au-split">{hh}<div class="au-split__r">{uic(w)}<p class="au-note">{txt(sp.select_one(".a-illu"))}</p></div></div>',True))
    # 10 deployment
    s=S[9];DI=['i-server','i-layers','i-term','i-box'];cs=''
    for i,d in enumerate(s.select('.a-dpgrid > div')):
        l=txt(d.select_one('.a-lab'));cs+=f'<div class="{"is-soon" if l=="Coming soon" else ""}"><header>{use(DI[i])}<span class="ps-mono">{l}</span></header><h3>{inner(d.h3)}</h3><p>{txt(d.p)}</p></div>'
    sm=s.select_one('.a-same')
    out.append(f'<section class="ps-cx au-sec ae-dep" id="deploy"><div class="ps-w">{head(s)}<div class="ae-dp">{cs}</div><p class="ae-line"><b>{txt(sm.b)}</b><span>{txt(sm.span)}</span></p></div></section>')
    # 11 working with Revolte
    s=S[10];st=''.join(f'<div><span class="ps-mono">{txt(d.select_one(".a-lab"))}</span><h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></div>' for d in s.select('.a-tl > div'))
    inc=''.join(f'<div>{CK}<h3>{txt(d.h3)}</h3><p>{inner(d.p)}</p></div>' for d in s.select('.a-inc > div'))
    pb=s.select_one('.a-pricebox');pl=''.join(f'<li>{CK}<span>{inner(li)}</span></li>' for li in pb.select('li'))
    bt=s.select_one('.a-built')
    out.append(sec(head(s)+f'<div class="au-steps" style="--c:4">{st}</div><div class="ae-wwr"><div class="ae-inc">{inc}</div><div class="ae-price"><span class="ps-mono">{txt(pb.select_one(".a-lab"))}</span><h3>{inner(pb.h3)}</h3><ul>{pl}</ul><a class="ps-btn ps-btn--w" href="#demo">{txt(pb.select_one("a.btn"))} {ARROW}</a></div></div><div class="ae-built"><b>{txt(bt.select_one(".a-k"))}</b><div><h3>{inner(bt.h3)}</h3><p>{txt(bt.p)}</p></div></div>',True,'ae-work'))
    # 12 evaluation resources + FAQ
    s=S[11];RH={'Trust Center: policies, sub-processors and the SOC 2 report':'#ent-security','How to evaluate AI SDLC platforms':'glossary-ai-sdlc.html','Governing AI agents in the software lifecycle':'glossary-agent-governance.html'}
    res=''.join(f'<a href="{RH.get(txt(a.b),a["href"])}"><span class="ps-mono">{txt(a.select_one(".a-lab"))}</span><b>{txt(a.b)}</b>{ARROW}</a>' for a in s.select('.a-res a'))
    out.append(sec(f'<div class="ps-cx__head"><span class="ps-mono ps-eb">{txt(s.select_one(".pg-eb"))}</span></div><div class="ae-res">{res}</div>',False,'ae-eval'))
    qs=''.join(f'<div class="q"><button aria-expanded="false" type="button">{q}{PLUS}</button><div class="a" role="region"><p>{a}</p></div></div>' for q,a in QS)
    out.append(f'<section class="faq pg-faq" id="faq"><div class="wrap g"><div class="l rv"><span class="mono">FAQ</span><h2>{inner(s.h2)}</h2></div><div class="pg-qs rv">{qs}</div></div></section>')
    # 13 siblings
    s=S[12];rows=''.join(f'<a href="{a["href"]}"><b>{(lambda t:t[0].upper()+t[1:])(txt(a.select_one(".a-lab")).replace("For ",""))}</b><span>{inner(a.h3)}</span>{ARROW}</a>' for a in s.select('.a-siblings a'))
    out.append(f'<section class="ps-under x-dark dark au-sib"><div class="ps-w"><span class="ps-mono ps-eb">{txt(s.select_one(".pg-eb"))}</span><h2 class="ps-h2">{inner(s.h2)}</h2><div class="ps-rows">{rows}</div></div></section>')
    # 14 demo (the form is replaced by the site-wide Book a demo popup)
    s=S[13];ag=''.join(f'<li><span class="ps-mono">{txt(li.span)}</span><p>{txt(li).replace(txt(li.span),"",1).strip()}</p></li>' for li in s.select('.a-agenda li'))
    out.append(f'''<section class="ps-close x-dark dark ae-demo" id="demo"><div aria-hidden="true" class="x-ph" style="{PH}"></div><div class="ps-w">
<span class="ps-mono">{txt(s.select_one('.pg-eb'))}</span>
<div class="ps-close__g"><h2>{inner(s.h2)}</h2><div class="ps-ctas"><a class="ps-btn ps-btn--w" href="#">Book a demo {ARROW}</a><a class="ps-btn ps-btn--d" href="#">Start free</a></div></div>
<p class="ae-demo__l">{inner(s.select_one('.pg-lede'))}</p>
<ol class="ae-agenda">{ag}</ol>
</div></section>''')
    doc=BS(SHELL,'html.parser');main=doc.find('main')
    main['id']='p-enterprises';main['class']=['x-nn','pg','ax','ps5','aud','aent']
    sprite=str(main.select_one('svg.rv-sprite') or '')
    main.clear();main.append(BS(sprite+'\n'+'\n'.join(out),'html.parser'))
    if not doc.find('link',href='css/aud.css'): doc.find('link',href='css/ps5.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/aud.css'))
    doc.title.string=meta.get('title','Revolte')
    d=doc.find('meta',attrs={'name':'description'})
    if d and meta.get('description'): d['content']=meta['description']
    for x in doc.find_all('script',type='application/ld+json'): x.decompose()
    ld=src.find('script',type='application/ld+json')
    html=str(doc).replace('</body>',(str(ld)+'\n' if ld else '')+"<script>(function(){var c=document.querySelectorAll('.au-stat,.au-steps,.au-canvas,.au-pairs,.ae-waves,.ae-di,.ae-nums,.ae-flow');if(!('IntersectionObserver'in window)){[].forEach.call(c,function(x){x.classList.add('is-in')});return}[].forEach.call(c,function(x){var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){x.classList.add('is-in');io.disconnect()}},{threshold:.25});io.observe(x)})})();</script>\n</body>")
    html=brandify(html)
    open(ROOT+'/why-revolte.html','w').write(html);print('why-revolte',len(out),'sections')
if __name__=='__main__': build()
