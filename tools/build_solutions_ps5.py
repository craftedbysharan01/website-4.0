#!/usr/bin/env python3
"""Rebuild the seven Solutions sub-pages on the Plan and specify (ps5) template.
Reads the pre-template pages kept in src/ps5-base/, keeps their copy and section order,
and swaps the shared sections for the ps5 components. Custom sections keep their markup
and are restyled by css/ps5.css (.ps5 .ps-cx)."""
import re,sys,copy
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
PAGES=['fleet-operations','forward-engineering','modernisation-and-migration','non-functional-assurance','one-off-assessments','quality-engineering','run-and-operate']
ps=BS(open(ROOT+'/solutions-plan-and-specify.html').read(),'html.parser')
wa=BS(open(ROOT+'/workflows-and-agents.html').read(),'html.parser')
ARROW=str(ps.select_one('.ps-hero .ps-btn--w svg'))
ROWARROW=str(ps.select_one('.ps-rows a svg'))
# node templates by kind
NODES={}
for src in (wa,ps):
    for li in src.select('.rvw-track li'):
        kind=li.select_one('header').get_text(strip=True).replace('···','')
        NODES.setdefault(kind,li)
TABICONS=[str(s) for s in wa.select('.rvw-tabs .rvw-ti svg')]+[str(s) for s in ps.select('.rvw-tabs .rvw-ti svg')]
JIRA=str(ps.select_one('.ps-sc__ic--b svg'))
SCICONS=[str(s) for s in ps.select('.ps-sc__c--a .ps-sc__ic svg')][1:]
CHK=str(ps.select_one('.ps-sc__c--a em svg'));LOCK=str(ps.select_one('.ps-sc__c--b em svg'))
PEN='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg>'
AV=['assets/av/maya.jpg','assets/av/priya.jpg','assets/av/tl.jpg']
SPRITE=str(ps.select_one('svg.rv-sprite'))
TAIL_JS=[str(s) for s in ps.find_all('script') if s.string and ('ps-sc' in s.string or "pg-faq .q button" in s.string)]
JR_JS="<script>(function(){var r=document.querySelector('.ps-jr');if(!r||!('IntersectionObserver'in window))return;var s=[].slice.call(r.querySelectorAll('.ps-jr__s')),p=r.querySelectorAll('.ps-jr__p');var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var i=s.indexOf(e.target);s.forEach(function(x,j){x.classList.toggle('is-on',j===i);p[j].classList.toggle('is-on',j===i)})})},{rootMargin:'-45% 0px -45% 0px'});s.forEach(function(x){io.observe(x)})})();</script>"
CYC_JS="<script>(function(){var cs=document.querySelectorAll('.a-cyc--v,.ps-sav,.rf,.ps-xw,.ps-gt,.ps-tl,.oo-uc,.oo-rep,.ps-rt,.oo-fx');if(!cs.length)return;cs.forEach(function(c){if(!('IntersectionObserver'in window)){c.classList.add('is-in');return}var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){c.classList.add('is-in');io.disconnect()}},{threshold:.3});io.observe(c)})})();</script>"
# hero copy trimmed so every page keeps the Plan and specify hero layout (Partha, Dec 9)
HERO={
'fleet-operations':("Revolte runs vulnerability fixes, dependency bumps and cost changes across the whole estate in controlled phases, with proof for every repository.","Watch a fleet run"),
'forward-engineering':("Revolte builds features and fixes defects, and every pull request arrives with the tests, checks and reasoning your reviewers need.","See a pull request"),
'modernisation-and-migration':("Revolte upgrades frameworks, translates COBOL, PL/I and RPG, and moves databases, proving each piece behaves exactly as before.","See the proof"),
'non-functional-assurance':("Revolte takes findings from scans, pen tests and audits through to verified fixes and audit-ready evidence. Risk decisions stay with your people.","How findings close"),
'one-off-assessments':("Revolte reads the code or cloud estate you've inherited and hands back a ranked backlog where every finding points to the evidence.","See what you get"),
'quality-engineering':("Revolte writes the tests your changes need, stabilises flaky ones and prunes what no longer earns its place, so a green build means something.","See the rules"),
'run-and-operate':("Revolte triages incidents under a human commander and works tickets through to resolution, so your on-call team spends its time deciding, not digging.","See an incident run"),
}
TICONS={'Scanner findings (SAST, DAST, dependencies)':'i-search','Pen-test findings':'i-shield','Performance regressions':'i-gauge','Resilience gaps':'i-server','Licence violations':'i-doc','Audit evidence gaps':'i-list','New features':'i-sparkle','Bug fixes':'i-alert','API changes':'i-plug','Data models':'i-db','Mobile':'i-panel','CI pipelines':'i-gauge','Security vulnerabilities':'i-shield','Low or missing test coverage':'i-check','Outdated frameworks':'i-layers','Cloud waste':'i-trend','Stale or missing documentation':'i-doc'}
def inner(el): return el.decode_contents().strip() if el else ''
def node(kind,text,i):
    k={'Condition':'Condition','Loop':'Loop','Approval':'Approval','Agent':'Agent','Action':'Action'}.get(kind,'Action')
    li=copy.copy(NODES[k]);li=BS(str(li),'html.parser').li
    li.select_one('.t b').string=text
    li.select_one('.t div span').string='Step %02d'%i
    return str(li)
INT={'integrations':("No migration and no new inbox. Revolte reads what each run needs from your tools and delivers its work back into them.","Check your stack"),
'integrations-github':("Revolte delivers every change as a pull request with tests, checks and reasoning attached. It never merges on its own, and your branch protections apply.","All integrations"),
'integrations-jira':("A Jira status change can start a workflow. Progress and results come back to the same issue, with links to the evidence.","All integrations"),
'integrations-figma':("Link a frame to a story and Revolte reads it as context, so criteria and code follow the real design. It never edits your files.","All integrations"),
'integrations-aws':("Run agent sandboxes inside your own AWS account, review the estate against Well-Architected, and prove cost savings in windows you approve.","Book a demo"),
'integrations-google-cloud':("Run agent sandboxes inside your own project, then find and prove cost savings and test resilience, read-only unless you approve a change.","Book a demo"),
'integrations-mcp':("Connect observability, chat, ITSM and internal systems through MCP. You decide what each workflow may use, and every call is logged.","All integrations")}
HERO.update(INT)
def build(slug):
    f=(slug if slug.startswith('integrations') else 'solutions-'+slug)+'.html'
    isint=slug.startswith('integrations')
    par=('<a href="index.html">Home</a>' if slug=='integrations' else '<a href="integrations.html">Integrations</a>') if isint else '<a href="solutions.html">Solutions</a>'
    doc=BS(open(ROOT+'/src/ps5-base/'+f).read(),'html.parser')
    main=doc.find('main');main['class']=main.get('class',[])+['ps5']
    if not doc.find('link',href='css/ps5.css'):
        l=doc.new_tag('link',rel='stylesheet',href='css/ps5.css');doc.find('link',href='css/rv.css').insert_after(l)
    secs=main.find_all('section',recursive=False)
    out=[]
    # hero
    h=secs[0];stage=main.find('div',class_='x-stage',recursive=False)
    crumb=h.select_one('.x-crumb');name=crumb.find_all('span')[-1].get_text()
    cta=h.select('.pg-ctas a');photo=h.select_one('.x-ph')['style']
    c2=cta[1];[s.decompose() for s in c2.find_all('svg')]
    ui=inner(stage.select_one('.x-plate > div:not(.x-ph)'))
    out.append(f'''<section class="ps-hero x-dark dark">
<div class="ps-w">
<div class="ps-hero__top"><nav aria-label="Breadcrumb" class="ps-crumb">{par}<span>/</span><span>{name}</span></nav><h1 class="ps-sr">{inner(h.select_one('.x-h1eb'))}</h1></div>
<div class="ps-hero__g">
<p class="ps-dh{' ps-dh--l' if len(h.select_one('.x-dh1').get_text())>46 else ''}">{inner(h.select_one('.x-dh1'))}</p>
<div class="ps-hero__r"><p class="ps-lede">{HERO[slug][0]}</p><div class="ps-ctas"><a class="ps-btn ps-btn--w" href="{cta[0]['href']}">Start free {ARROW}</a><a class="ps-btn ps-btn--d" href="{c2['href']}">{HERO[slug][1]}</a></div></div>
</div>
</div>
<div class="ps-band ps-band--ui">
<div aria-hidden="true" class="x-ph" style="{photo}"></div>
<div class="ps-band__ui">{ui}</div>
</div>
</section>''')
    for s in secs[1:]:
        cls=s.get('class',[])
        if s.select_one('.a-defq'):
            out.append(f'<section class="ps-def x-dark dark"><div class="ps-w"><h2 class="ps-mono">{inner(s.select_one(".a-defq h2"))}</h2><p>{inner(s.select_one(".a-defq p"))}</p></div></section>')
        elif s.select_one('.a-wfx'):
            tabs=[b.get_text(strip=True).replace(' and ',' & ') for b in s.select('.a-tabs button')]
            lede=s.select_one('.pg-lede')
            tb=''.join(f'<button aria-selected="{"true" if i==0 else "false"}" role="tab"><span class="rvw-ti">{TABICONS[i%len(TABICONS)]}</span><span class="rvw-tl">{t}</span></button>' for i,t in enumerate(tabs))
            panels=[]
            for i,tp in enumerate(s.select('.a-tp')):
                facts=[(d.select_one('.a-lab').get_text(strip=True),inner(d.select_one('p'))) for d in tp.select('.a-facts > div')]
                what=[v for k,v in facts if k=='What it does'][0]
                rest=[(k,v) for k,v in facts if k!='What it does']
                steps=[(li.select_one('.a-t').get_text(strip=True),inner(li.find('span'))) for li in tp.select('.a-steps li')]
                tr=''.join(node(k,t,j+1) for j,(k,t) in enumerate(steps))
                fx=''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in rest)
                panels.append(f'''<div class="a-tp{" a-on" if i==0 else ""}" role="tabpanel">
<p class="rvw-what">{what}</p>
<div class="rvc rvw">
<div class="rvw-bar"><span aria-hidden="true" class="x-tl"><i></i><i></i><i></i></span></div>
<ol class="rvw-track">{tr}</ol>
</div>
<dl class="ps-wff">{fx}</dl>
</div>''')
            out.append(f'''<section class="pg-sec rvx rvw-sec ps-wfx" id="ps-wf" style="--n:{len(tabs)}"><div class="wrap">
<span class="mono pg-eb">{inner(s.select_one('.pg-eb'))}</span>
<h2>{inner(s.select_one('h2'))}</h2>
{f'<p class="ps-wfl">{inner(lede)}</p>' if lede else ''}
<div class="a-tabset"><div aria-label="Workflows" class="a-tabs rvw-tabs" role="tablist">{tb}</div>
{''.join(panels)}
</div>
</div></section>''')
        elif s.select_one('.a-bounds'):
            cols=[(d.select_one('.a-lab').get_text(strip=True),[inner(li) for li in d.select('li')]) for d in s.select('.a-bounds > div')]
            def rowsA(items):
                r=''
                for i,t in enumerate(items):
                    ic=(f'<span class="ps-sc__ic ps-sc__ic--b">{JIRA}</span>' if 'Jira' in t else f'<span class="ps-sc__ic">{SCICONS[i%len(SCICONS)]}</span>')
                    r+=f'<li>{ic}<span>{t}</span><em>{CHK}</em></li>'
                return r
            rowsB=''.join((f'<li><span class="ps-sc__ic">{PEN}</span><span>{t}</span><em>{LOCK}</em></li>' if isint else f'<li><img alt="" src="{AV[i%3]}"/><span>{t}</span><em>{LOCK}</em></li>') for i,t in enumerate(cols[1][1]))
            rowsC=''.join(f'<li><span class="ps-sc__ck">{CHK}</span><span>{t}</span></li>' for t in cols[2][1])
            bar='<div class="ps-sc__bar"><i></i><i></i><i></i></div>'
            out.append(f'''<section class="ps-scope ps-sc"><div class="ps-w">
<div class="ps-sc__head"><span class="ps-mono ps-eb">{inner(s.select_one('.pg-eb'))}</span><h2 class="ps-h2">{inner(s.select_one('h2'))}</h2></div>
<div class="ps-sc__g">
<div class="ps-sc__c ps-sc__c--a"><div class="ps-sc__v"><div class="ps-sc__ui">{bar}<ul class="ps-sc__rows">{rowsA(cols[0][1])}</ul></div></div><div class="ps-sc__t"><span class="ps-mono">{cols[0][0]}</span></div></div>
<div class="ps-sc__c ps-sc__c--b"><div class="ps-sc__v"><div class="ps-sc__ui">{bar}<ul class="ps-sc__rows ps-sc__rows--h">{rowsB}</ul></div></div><div class="ps-sc__t"><span class="ps-mono">{cols[1][0]}</span></div></div>
<div class="ps-sc__c ps-sc__c--c"><div class="ps-sc__v"><div class="ps-sc__ui">{bar}<div class="ps-sc__pr"><span><b class="ps-sc__n">0</b> / {len(cols[2][1])}</span><div class="ps-sc__pb"><i></i></div></div><ul class="ps-sc__rows ps-sc__rows--k">{rowsC}</ul></div></div><div class="ps-sc__t"><span class="ps-mono">{cols[2][0]}</span></div></div>
</div>
</div></section>''')
        elif s.select_one('.a-proofb'):
            photo=s.select_one('.x-ph')['style']
            rows=''.join(f'<a href="{a["href"]}"><b>{inner(a.b)}</b><span>{inner(a.span)}</span>{ROWARROW}</a>' for a in s.select('.a-pc'))
            rel=''.join(f'<a href="{a["href"]}"><b>{inner(a.b)} →</b><span>{inner(a.span)}</span></a>' for a in s.select('.a-relr a'))
            cust=s.select_one('.a-cust');stat=s.select_one('.a-cstat');cb=''
            if cust or stat:
                l=r=''
                if cust:
                    doc_=cust.select_one('.a-doc')
                    l=f'<div class="ps-cust__l"><h3>{inner(cust.h3)}</h3><span class="ps-cust__i">{inner(cust.select_one(".a-ind"))}</span><p>{inner(cust.p)}</p>'+(f'<a class="ps-btn ps-btn--w" href="{doc_["href"]}">{inner(doc_).replace(" →","")} {ARROW}</a>' if doc_ else '')+'</div>'
                if stat:
                    r=f'<div class="ps-cust__r"><b>{inner(stat.select_one(".a-k2"))}</b><p>{inner(stat.p)}</p></div>'
                cb=f'<div class="ps-cust{"" if (cust and stat) else (" ps-cust--1" if cust else " ps-cust--1 ps-cust--s")}">{l}{r}</div>'
            out.append(f'''<section class="ps-under x-dark dark"><div aria-hidden="true" class="x-ph" style="{photo}"></div><div class="ps-w">
<span class="ps-mono ps-eb">{inner(s.select_one('.pg-eb'))}</span><h2 class="ps-h2">{inner(s.select_one('h2'))}</h2>
<div class="ps-rows">{rows}</div>
{cb}
<div class="ps-rel"><span class="ps-mono">{inner(s.select_one('.a-relr .a-lab'))}</span>{rel}</div>
</div></section>''')
        elif 'pg-faq' in cls:
            out.append(str(s))
        elif 'pg-close' in cls:
            photo=s.select_one('.x-ph')['style'];a=s.select('.pg-ctas a');b=a[1];[x.decompose() for x in b.find_all('svg')]
            out.append(f'''<section class="ps-close x-dark dark"><div aria-hidden="true" class="x-ph" style="{photo}"></div><div class="ps-w">
<span class="ps-mono">Next step</span>
<div class="ps-close__g"><h2>{inner(s.h2)}</h2><div class="ps-ctas"><a class="ps-btn ps-btn--w" href="{a[0]['href']}">Start free {ARROW}</a><a class="ps-btn ps-btn--d" href="{b['href']}">{b.get_text(strip=True)}</a></div></div>
</div></section>''')
        else:
            # custom section: keep the body, ps5 heading
            dark='dark' in cls
            for td in s.select('table.a-ck tbody tr > td:first-child, table.a-src tbody tr > td:first-child'):
                ic=TICONS.get(td.get_text(strip=True))
                if ic: td.insert(0,BS(f'<span class="ps-tic"><svg aria-hidden="true" class="i"><use href="#{ic}"></use></svg></span>','html.parser'))
            for x in s.select(':scope > .x-ph, :scope > .x-wash'): x.decompose()
            s['class']=['ps-cx']+(['ps-cx--d','x-dark','dark'] if dark else [])
            w=s.find('div',class_='wrap',recursive=False);w['class']=['ps-w']
            hd=w.select_one('.pg-h2')
            if hd:
                eb=hd.select_one('.pg-eb');h2=hd.h2;ld=hd.select_one('.pg-lede')
                new=BS(f'<div class="ps-cx__head">'+(f'<span class="ps-mono ps-eb">{inner(eb)}</span>' if eb else '')+f'<h2 class="ps-h2">{inner(h2)}</h2>'+(f'<p class="ps-cx__lede">{inner(ld)}</p>' if ld else '')+'</div>','html.parser')
                hd.replace_with(new)
            out.append(str(s))
    if not doc.select_one('svg.rv-sprite'): out.insert(0,SPRITE)
    new_main=BS('\n'.join(out),'html.parser')
    main.clear();main.append(new_main)
    html=str(doc)
    html=html.replace('</body>','\n'.join(TAIL_JS+([JR_JS] if 'ps-jr' in html else [])+([CYC_JS] if ('a-cyc--v' in html or 'ps-sav' in html or 'class="rf"' in html or 'ps-xw' in html or 'ps-gt' in html or 'ps-tl' in html or 'oo-uc' in html or 'ps-rt' in html or 'oo-fx' in html) else []))+'\n</body>')
    open(ROOT+'/'+f,'w').write(html)
    print(f,len(out),'sections')
for p in PAGES+[k for k in INT if k not in('integrations','integrations-github','integrations-jira')]: build(p)  # the hub is built by tools/build_integrations_hub.py
