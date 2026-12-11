#!/usr/bin/env python3
"""Build changelog.html. The template (hero, filter tabs with search, dated timeline with sticky dates, chips, title,
dark product visual on a photo, tagged lists) was approved by Partha on Dec 11 and must not change.
Content is his file "Changelog-new-layout" (Dec 11), stored in src/changelog.json: 13 releases, each with groups
(Added / Improved / Milestone) of items (title + one line). His file had no visuals; the visuals in VIS below were added
at his request and only reuse words from the entries they sit in.
Head, nav and footer come from src/wf-base/workflows.html. The page reuses the glossary hub's base styles
(main id p-gloss, css/gloss.css) and adds css/changelog.css (cl- classes) and js/changelog.js. Do not hand-edit changelog.html."""
import json
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
ARROW='<svg aria-hidden="true" class="gx-ar" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
SEARCH='<svg aria-hidden="true" class="gx-ic" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>'
CHECK='<svg aria-hidden="true" class="gx-ic" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
CATS=[('all','All'),('feature','New features'),('improvement','Improvements'),('milestone','Milestones')]
KEY={'New feature':'feature','Improvement':'improvement','Milestone':'milestone'}
TAG={'Added':'new','Improved':'improved','Milestone':'milestone'}
ENTRIES=json.load(open(ROOT+'/src/changelog.json'))

def ui(h,k,rows,f1,f2): return ('<div class="cl-vis" aria-hidden="true"><div class="cl-ui"><div class="cl-ui__h"><b>'+h+'</b><span>'+k+'</span></div>'
    +''.join(f'<div class="cl-ui__r"><span>{t}</span><i{" class=on" if on else ""}></i></div>' for t,on in rows)+f'<div class="cl-ui__f"><span>{f1}</span><em>{f2}</em></div></div></div>')
def flow(steps): return '<div class="cl-vis" aria-hidden="true"><div class="cl-flow">'+'<u></u>'.join(f'<div><span>{a}</span><b>{b}</b></div>' for a,b in steps)+'</div></div>'
def nset(h,items): return f'<div class="cl-vis" aria-hidden="true"><div class="cl-set"><span>{h}</span><div>'+''.join(f'<b>{x}</b>' for x in items)+'</div></div></div>'
def term(lines): return '<div class="cl-vis" aria-hidden="true"><div class="cl-term"><div class="cl-term__h"><i></i><i></i><i></i></div>'+''.join(f'<p><span>{a}</span>{b}</p>' for a,b in lines)+'</div></div>'
VIS={ # release title -> (visual after the title, visual after the first list)
 'Revolte 2.0':(ui('Get Started','Four steps',[('Connect GitHub',1),('Create an application',1),('Link a Jira project',1),('Run a workflow',0)],'Appearance','Dark · Light · System'),
                term([('$','npm i @revolte.ai/cli'),('','Start workflows'),('','Check runs'),('','Open sandboxes')])),
 'Revolte 1.1':(flow([('Node','Trigger'),('Node','Action'),('Node','Agent'),('Node','If/Else')]),''),
 'Revolte 1.0':(flow([('Start','Jira issue or chat'),('Template','Template Library'),('Tools','MCP servers you turn on'),('Result','Deployment')]),''),
 'Updates in July 2026':(flow([('01','Planning'),('02','Approval'),('03','Runs'),('04','Review'),('05','Deployment')]),''),
 'Updates in May 2026':(flow([('01','Pull request opens'),('02','Review starts'),('03','Summary for reviewers')]),''),
 'Updates in April 2026':(ui('Agent','Your approval',[('Agree the plan first',1),('Ask before acting',1),('Autonomous mode',1),('Loop mode',1)],'Governed','Autonomous execution'),''),
 'Updates in March 2026':(flow([('01','Chat-first workspace'),('02','Live sandbox you choose'),('03','Installs its own dependencies')]),''),
 'Updates in January 2026':(nset('AWS environments',['Environments','Networking','Cost']),''),
 'July to September 2025':(nset('One set of services',['Managed databases','Redis','S3 storage','Security','Cost management','Logs','Alerting','Role-based access control']),''),
 'April to June 2025':(flow([('Service configuration','Pre-script'),('Runs','Deployment'),('Service configuration','Post-script')]),''),
 'January to March 2025':(nset('One name, one logo, one look',['Console','Website','Docs']),''),
 'October to December 2024':(nset('One platform from code to production',['Installation','Onboarding','Builds','Deployments','Secrets','User management','Billing']),''),
}

def shell(title,desc):
    doc=BS(open(ROOT+'/src/wf-base/workflows.html').read(),'html.parser')
    main=doc.find('main');main['id']='p-gloss';main['class']=['pg','ax','ps5','gx','clg']
    for l in doc.find_all('link',href='css/parts-workflows.css'): l.decompose()
    rv=doc.find('link',href='css/rv.css')
    if not doc.find('link',href='css/ps5.css'): rv.insert_after(doc.new_tag('link',rel='stylesheet',href='css/ps5.css'))
    g=doc.new_tag('link',rel='stylesheet',href='css/gloss.css');doc.find('link',href='css/ps5.css').insert_after(g)
    g.insert_after(doc.new_tag('link',rel='stylesheet',href='css/changelog.css'))
    if doc.title: doc.title.string=title
    m=doc.find('meta',attrs={'name':'description'})
    if m: m['content']=desc
    for s in doc.find_all('script',type='application/ld+json'): s.decompose()
    return doc,main

def entry(e,i):
    chips=''.join(f'<em>{c}</em>' for c in e['chips']);v1,v2=VIS.get(e['t'],('',''))
    lists=''
    for n,(h,xs) in enumerate(e['g']):
        lists+=f'<div class="cl-l"><h4 class="cl-tag cl-tag--{TAG[h]}">{h}</h4><ul>'+''.join(f'<li>{CHECK}<span><strong>{t}</strong>{d}</span></li>' for t,d in xs)+'</ul></div>'
        if n==0 and v2: lists+=v2
    return (f'<article class="cl-e gx-rv" data-cat="{" ".join(KEY[c] for c in e["chips"])}"><div class="cl-e__d"><time>{e["d"]}</time></div>'
            f'<div class="cl-e__b"><div class="cl-chips">{chips}</div><h3>{e["t"]}</h3>{v1}<div class="cl-ls">{lists}</div></div></article>')

tabs=''.join(f'<button aria-selected="{"true" if i==0 else "false"}" data-cat="{k}" role="tab" type="button">{n}</button>' for i,(k,n) in enumerate(CATS))
body=f'''
<section class="gx-hero cl-hero">
<div class="ps-w">
<div class="gx-hero__t"><div><span class="gx-eb">Changelog</span>
<h1 class="gx-h1">What's new in Revolte<span class="fs">.</span></h1></div>
<p class="gx-lede">New features, improvements, integrations and fixes, in the order they shipped.</p></div>
<div class="cl-bar gx-rv"><div aria-label="Filter releases" class="cl-tabs" id="ct" role="tablist">{tabs}</div>
<label class="gx-q cl-q">{SEARCH}<span class="gx-sr">Search releases</span><input autocomplete="off" id="cq" placeholder="Search releases" type="search"/></label></div>
<div class="cl-list" id="cl">{"".join(entry(e,i) for i,e in enumerate(ENTRIES))}</div>
<p class="gx-empty" hidden id="ce">No matching release.</p>
</div>
</section>
<section class="gx-sec gx-close dark">
<div class="ps-w gx-close__g"><div class="gx-rv"><h2 class="gx-h2">Try the latest release on your own code.</h2><p class="gx-sub">Run a governed AI workflow on your own repository on the free plan.</p></div>
<div class="gx-close__c gx-rv" style="--d:1"><a class="gx-btn gx-btn--w" href="#">Start free {ARROW}</a><a class="gx-btn gx-btn--od" href="#">Book a demo</a></div></div>
</section>
'''
doc,main=shell('Changelog: What\'s new in Revolte | Revolte','New features, improvements, integrations and fixes in Revolte, in the order they shipped.')
main.clear();main.append(BS(body,'html.parser'))
open(ROOT+'/changelog.html','w').write(str(doc).replace('</body>','<script src="js/changelog.js"></script>\n</body>'));print('changelog.html built')
