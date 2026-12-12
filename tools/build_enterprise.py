import math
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
    # v520 (Partha dropped the live run; his own layout sketch, layout only): circles. Left = three circles, the things
    # YOUR TEAMS put in (step 01). Centre = one ring, Revolte doing the work (step 02), with plan/build/test/fix on its
    # lower arc. Right = three circles, what YOUR TEAMS get back and govern (step 03). Lines glow where they meet the
    # centre; every line out of Revolte passes a gate before it reaches the team. Process reads left to right.
    W,H,CX,CY,R=1200,640,600,330,170
    YS=[160,330,500];LX,RX,r=264,936,44
    def cub(p0,p1,p2,p3,t):
        u=1-t;return tuple(u*u*u*a+3*u*u*t*b_+3*u*t*t*c+t*t*t*d for a,b_,c,d in zip(p0,p1,p2,p3))
    paths,gates,lights='','',''
    for i,y in enumerate(YS):
        ang=math.radians([-30,0,30][i])
        for side in (0,1):
            sgn=-1 if side==0 else 1
            ex,ey=CX+sgn*R*math.cos(ang),CY+R*math.sin(ang)
            sx=LX+r if side==0 else RX-r
            mx=(sx+ex)/2
            P=[(sx,y),(mx,y),(mx,ey),(ex,ey)] if side==0 else [(ex,ey),(mx,ey),(mx,y),(sx,y)]
            d=f'M{P[0][0]:.1f} {P[0][1]:.1f}C{P[1][0]:.1f} {P[1][1]:.1f} {P[2][0]:.1f} {P[2][1]:.1f} {P[3][0]:.1f} {P[3][1]:.1f}'
            paths+=f'<path d="{d}"></path><path class="g{side}" d="{d}"></path>'
            kp=' keyPoints="0;.5;.5;1" keyTimes="0;.3;.6;1" calcMode="linear"' if side else ''
            lights+=f'<circle r="3.2"><animateMotion dur="{5.4 if side else 3.6}s" begin="-{i*1.3+side*1.9:.1f}s" repeatCount="indefinite" path="{d}"{kp}/></circle>'
            if side:
                gx,gy=cub(*P,.5)
                gates+=f'<span class="en-hc__g" style="--x:{gx/W*100:.2f}%;--y:{gy/H*100:.2f}%">{use("i-usercheck")}</span>'
    svg=(f'<svg class="en-hc__sv" viewBox="0 0 {W} {H}" aria-hidden="true"><defs>'
         f'<linearGradient id="enhcl" gradientUnits="userSpaceOnUse" x1="{LX}" x2="{CX-R}"><stop offset=".35" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#ffd9bf"/></linearGradient>'
         f'<linearGradient id="enhcr" gradientUnits="userSpaceOnUse" x1="{CX+R}" x2="{RX}"><stop offset="0" stop-color="#ffd9bf"/><stop offset=".65" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
         f'<g class="ln">{paths}</g><g class="lt">{lights}</g></svg>')
    IC=[['i-tpl','i-usercheck','i-inbox'],['i-pr','i-hand','i-gauge']]
    def col(i,cls,ics):
        d=ds[i]
        rows=''.join(f'<li style="--y:{YS[k]/H*100:.2f}%"><i class="en-hc__o">{use(ics[k])}</i><span>{inner(x)}</span></li>' for k,x in enumerate(d.select('li')))
        return (f'<div class="en-hc__col {cls}"><header><span class="ps-mono"><em>{i+1:02d}</em>{txt(d.select_one(".a-who2"))}</span><h3>{inner(d.h3)}</h3></header><ol>{rows}</ol></div>')
    d2=ds[1]
    ph=''.join(f'<span style="--x:{(CX+R*math.cos(math.radians(a)))/W*100:.2f}%;--y:{(CY+R*math.sin(math.radians(a)))/H*100:.2f}%"><i></i>{t}</span>' for t,a in zip(['Plan','Build','Test','Fix'],[126,102,78,54]))
    core=(f'<div class="en-hc__core"><div class="en-hc__ring"></div><div class="en-hc__in"><span class="en-hc__mk">{MARKF}</span>'
          f'<span class="ps-mono"><em>02</em>{txt(d2.select_one(".a-who2"))}<i class="ae-live"><i></i>Running</i></span><h3>{inner(d2.h3)}</h3>'
          f'<ol>{"".join(f"<li>{inner(x)}</li>" for x in d2.select("li"))}</ol></div></div><div class="en-hc__ph" aria-hidden="true">{ph}</div>')
    stage=f'<div class="en-hc">{svg}{col(0,"is-l",IC[0])}{core}{gates}{col(2,"is-r",IC[1])}</div>'
    hd=(f'<div class="ps-cx__head en-hx__head"><span class="ps-mono ps-eb">{txt(s.select_one(".pg-eb"))}</span><h2 class="ps-h2">{"".join(f'<span class="h{k}">{x.strip()}{"." if not x.strip().endswith(".") else ""} </span>' for k,x in enumerate(t for t in txt(s.h2).split(". ") if t.strip()))}</h2>'
        f'<p class="ps-cx__lede">{inner(s.select_one(".pg-lede"))}</p></div>')
    nc=s.select_one('.a-notcopilot')
    out.append(sec(hd+stage+f'<p class="ae-line ae-line--d"><b>{txt(nc.b)}</b><span>{txt(nc.span)}</span></p>',True,'en-how'))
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
    out.append(EN.stories(S[5],txt,inner,head,use))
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
    out.append(EN.governance(s,txt,inner,head,uic(w1),uic(w2),txt(mx.select_one('.a-illu')),ARROW))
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
    out.append(EN.deployment(S[9],txt,inner,head,use))
    # 11 working with Revolte
    s=S[10];st=''.join(f'<div><span class="ps-mono">{txt(d.select_one(".a-lab"))}</span><h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></div>' for d in s.select('.a-tl > div'))
    inc=''.join(f'<div>{CK}<h3>{txt(d.h3)}</h3><p>{inner(d.p)}</p></div>' for d in s.select('.a-inc > div'))
    pb=s.select_one('.a-pricebox');pl=''.join(f'<li>{CK}<span>{inner(li)}</span></li>' for li in pb.select('li'))
    bt=s.select_one('.a-built')
    out.append(sec(head(s)+f'<div class="au-steps" style="--c:4">{st}</div><div class="ae-wwr"><div class="ae-inc">{inc}</div><div class="ae-price"><span class="ps-mono">{txt(pb.select_one(".a-lab"))}</span><h3>{inner(pb.h3)}</h3><ul>{pl}</ul><a class="ps-btn ps-btn--w" href="#demo">{txt(pb.select_one("a.btn"))} {ARROW}</a></div></div><div class="ae-built"><b>{txt(bt.select_one(".a-k"))}</b><div><h3>{inner(bt.h3)}</h3><p>{txt(bt.p)}</p></div></div>',True,'ae-work'))
    # 12 evaluation resources + FAQ
    s=S[11];RH={'Trust Center: policies, sub-processors and the SOC 2 report':'#ent-security','How to evaluate AI SDLC platforms':'glossary-ai-sdlc.html','Governing AI agents in the software lifecycle':'glossary-agent-governance.html'}
    # v488 (Partha): illustrated cards, cover image + a small illustration per resource
    CV=['assets/blog/cv-governance-and-trust.jpg','assets/blog/cv-evidence-and-quality.jpg','assets/blog/cv-agentic-sdlc.jpg']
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
    s=S[13];ag=''.join(f'<li><span class="ps-mono">{txt(li.span)}</span><p>{txt(li).replace(txt(li.span),"",1).strip()}</p></li>' for li in s.select('.a-agenda li'))
    out.append(f'''<section class="ps-close x-dark dark ae-demo" id="demo"><div class="ps-w">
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
    if not doc.find('link',href='css/ent.css'): doc.find('link',href='css/aud.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/ent.css'))
    doc.title.string=meta.get('title','Revolte')
    d=doc.find('meta',attrs={'name':'description'})
    if d and meta.get('description'): d['content']=meta['description']
    for x in doc.find_all('script',type='application/ld+json'): x.decompose()
    ld=src.find('script',type='application/ld+json')
    html=str(doc).replace('</body>',(str(ld)+'\n' if ld else '')+'<script src="js/ent.js" defer></script>\n'+"<script>(function(){var c=document.querySelectorAll('.au-stat,.au-steps,.au-canvas,.au-pairs,.ae-waves,.ae-di,.ae-nums,.ae-flow,.en-num,.en-cc,.en-gp');if(!('IntersectionObserver'in window)){[].forEach.call(c,function(x){x.classList.add('is-in')});return}[].forEach.call(c,function(x){var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){x.classList.add('is-in');io.disconnect()}},{threshold:.25});io.observe(x)})})();</script>\n</body>")
    html=re.sub(r'<p class="au-note">Illustrative[^<]*</p>','',html)  # v507 (Partha): no 'Illustrative example' notes on this page
    html=brandify(html)
    open(ROOT+'/why-revolte.html','w').write(html);print('why-revolte',len(out),'sections')
if __name__=='__main__': build()
