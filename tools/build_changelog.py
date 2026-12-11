#!/usr/bin/env python3
"""Build changelog.html. Layout reference from Partha (Dec 11): a hero, filter tabs with search, then a dated release timeline.
The ENTRIES below are SAMPLE copy written to show the template; replace them with real releases before launch.
Head, nav and footer come from src/wf-base/workflows.html. The page reuses the glossary hub's base styles
(main id p-gloss, css/gloss.css) and adds css/changelog.css (cl- classes) and js/changelog.js. Do not hand-edit changelog.html."""
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
ARROW='<svg aria-hidden="true" class="gx-ar" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
SEARCH='<svg aria-hidden="true" class="gx-ic" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>'
CHECK='<svg aria-hidden="true" class="gx-ic" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
CATS=[('all','All'),('feature','New features'),('improvement','Improvements'),('integration','Integrations'),('security','Security'),('fix','Fixes')]
NAME=dict(CATS)|{'feature':'New feature','improvement':'Improvement','integration':'Integration','fix':'Fix'}

V_STUDIO='''<div class="cl-vis" aria-hidden="true"><div class="cl-ui"><div class="cl-ui__h"><b>Triage and defect resolution</b><span>Workflow Studio</span></div>
<div class="cl-ui__r"><span>Approval before merge</span><i class="on"></i></div>
<div class="cl-ui__r"><span>Run tests in a sandbox</span><i class="on"></i></div>
<div class="cl-ui__r"><span>Open pull request as draft</span><i></i></div>
<div class="cl-ui__f"><span>Saved to your library</span><em>Version 3</em></div></div></div>'''
V_FLOW='''<div class="cl-vis" aria-hidden="true"><div class="cl-flow"><div><span>Source</span><b>Figma frame</b></div><u></u><div><span>Context</span><b>Tokens and components</b></div><u></u><div><span>Result</span><b>Pull request</b></div></div></div>'''

ENTRIES=[
 dict(d='8 December 2026',c=['feature'],t='Tune any template in Workflow Studio',
  p='Every workflow template can now be adjusted before it runs. Change approvals, test steps and how the pull request is opened, then save the result to your own library.',
  v=V_STUDIO,l=[('New',['Edit the steps of any library template','Save a tuned workflow as your own version']),('Improved',['Templates open faster in the Studio'])]),
 dict(d='24 November 2026',c=['integration','feature'],t='Figma designs as context',
  p='Connect Figma and a workflow reads the frame, its tokens and its components before it writes code, so the pull request matches the design.',
  v=V_FLOW,l=[('New',['Link a Figma frame to a run','Design tokens are read as context'])]),
 dict(d='10 November 2026',c=['security'],t='Named sign-off on every run',
  p='Each run now records who approved it and when. The record sits in the audit trail beside what the agent read and what it changed.',
  l=[('New',['Named approver on the run record','Export the audit trail for a run']),('Fixed',['Approval requests no longer expire while a run is paused'])]),
 dict(d='27 October 2026',c=['improvement'],t='Faster context for large repositories',
  p='Context Studio builds its map of a large repository in less time, and only reads what changed on later runs.',
  l=[('Improved',['Shorter first index on large repositories','Later runs read only changed files']),('Fixed',['Renamed files keep their history in the context map'])]),
 dict(d='13 October 2026',c=['integration'],t='Connect any tool with MCP',
  p='Add an MCP server and its tools become available to your workflows, with the same access rules as the built-in integrations.',
  l=[('New',['Add MCP servers from the Integrations page','Set which workflows may call each tool'])]),
 dict(d='29 September 2026',c=['feature','improvement'],t='Delivery Intelligence dashboards',
  p='See what your AI workflows return: runs completed, time saved and where people stepped in.',
  l=[('New',['Dashboards by team and by workflow']),('Improved',['Run history loads more quickly']),('Fixed',['Totals now match the run list when a filter is set'])]),
]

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
    chips=''.join(f'<em>{NAME[c]}</em>' for c in e['c'])
    lists=''.join(f'<div class="cl-l"><h4 class="cl-tag cl-tag--{h.lower()}">{h}</h4><ul>'+''.join(f'<li>{CHECK}<span>{x}</span></li>' for x in xs)+'</ul></div>' for h,xs in e['l'])
    return (f'<article class="cl-e gx-rv" data-cat="{" ".join(e["c"])}"><div class="cl-e__d"><time>{e["d"]}</time></div>'
            f'<div class="cl-e__b"><div class="cl-chips">{chips}</div><h3>{e["t"]}</h3><p>{e["p"]}</p>{e.get("v","")}<div class="cl-ls">{lists}</div></div></article>')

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
