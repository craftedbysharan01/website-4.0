#!/usr/bin/env python3
"""Build glossary.html (the glossary hub). Copy follows the Glossary artifact (PgBec1L6EU8LFN3BTv1v9X),
stored in src/glossary-terms.json; its notes, VERIFY flags and SEO blocks are internal and never on the site.
Head, nav and footer come from src/wf-base/workflows.html. Styles: css/gloss.css. Script: js/gloss.js.
The seven term guide pages (glossary-*.html) are still built by the older import. Do not hand-edit glossary.html."""
import json
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
D=json.load(open(ROOT+'/src/glossary-terms.json'));T=D['terms'];BY={t['id']:t for t in T}
ARROW='<svg aria-hidden="true" class="gx-ar" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
SEARCH='<svg aria-hidden="true" class="gx-ic" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>'
CHEV='<svg aria-hidden="true" class="gx-ic gx-chev" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg>'
PLUS='<svg aria-hidden="true" class="gx-ic gx-plus" viewBox="0 0 24 24"><path d="M5 12h14"/><path class="v" d="M12 5v14"/></svg>'

def shell(title,desc):
    doc=BS(open(ROOT+'/src/wf-base/workflows.html').read(),'html.parser')
    main=doc.find('main');main['id']='p-gloss';main['class']=['pg','ax','ps5','gx']
    for l in doc.find_all('link',href='css/parts-workflows.css'): l.decompose()
    rv=doc.find('link',href='css/rv.css')
    if not doc.find('link',href='css/ps5.css'): rv.insert_after(doc.new_tag('link',rel='stylesheet',href='css/ps5.css'))
    doc.find('link',href='css/ps5.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/gloss.css'))
    if doc.title: doc.title.string=title
    m=doc.find('meta',attrs={'name':'description'})
    if m: m['content']=desc
    for s in doc.find_all('script',type='application/ld+json'): s.decompose()
    return doc,main

def rows(t):
    return ''.join(f'<div class="gx-r{" is-rv" if k=="In Revolte" else ""}"><dt>{k}</dt><dd>{v}</dd></div>' for k,v in t['rows'])
def entry(t):
    rel=''.join(f'<a href="#{i}">{n}</a>' for i,n in t.get('rel',[]))
    rel=f'<div class="gx-rel"><span>Related</span>{rel}</div>' if rel else ''
    guide=f'<a class="gx-guide" href="{t["guide"]}">Read the guide {ARROW}</a>' if t.get('guide') else ''
    foot=f'<div class="gx-foot">{rel}{guide}</div>' if rel or guide else ''
    body=f'<div class="gx-body"><dl>{rows(t)}</dl>{foot}</div>' if t['rows'] or foot else ''
    return (f'<details class="gx-t" data-cat="{t["cat"]}" id="{t["id"]}"><summary><span class="gx-t__h"><h3>{t["n"]}</h3><em>{t["catn"]}</em></span>'
            f'<p>{t["def"]}</p>{PLUS}</summary>{body}</details>')

letters=[]
for t in T:
    L=t['n'][0].upper()
    if not letters or letters[-1][0]!=L: letters.append([L,[]])
    letters[-1][1].append(t)
have={l for l,_ in letters}
az=''.join(f'<a href="#az-{c}">{c}</a>' if c in have else f'<span>{c}</span>' for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')
groups=''.join(f'<section class="gx-g" id="az-{l}"><b aria-hidden="true">{l}</b><div>{"".join(entry(t) for t in ts)}</div></section>' for l,ts in letters)
opts=''.join(f'<option value="{v}">{n}</option>' for v,n in D['cats'])
ent=''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in D['entity'])
cmap=('<div class="gx-tabs" role="tablist">'+''.join(f'<button aria-selected="{"true" if i==0 else "false"}" class="gx-tab{" is-on" if i==0 else ""}" role="tab" type="button"><i>0{i+1}</i><b>{c["h"]}</b></button>' for i,c in enumerate(D['cmap']))+'</div>'
      +''.join(f'<div class="gx-pane{" is-on" if i==0 else ""}" role="tabpanel"{"" if i==0 else " hidden"}><div><span class="gx-eb">{c["lv"]}</span><h3>{c["h"]}</h3><p>{c["p"]}</p></div><nav>'
             +''.join(f'<a href="#{a}"><i>{j+1:02d}</i><b>{n}</b>{ARROW}</a>' for j,(a,n) in enumerate(c['a']))+'</nav></div>' for i,c in enumerate(D['cmap'])))
F=BY['t-ai-sdlc']
guides=''.join(f'<a href="{t["guide"]}"><b>{t["n"]}</b>{ARROW}</a>' for t in T if t.get('guide') and t['id']!='t-ai-sdlc-platform')

body=f'''
<section class="gx-wh">
<div class="ps-w">
<div class="gx-wh__g"><h1 class="gx-h1">The language of AI software delivery, explained in practice<span class="fs">.</span></h1>
<div class="gx-wh__r"><p class="gx-lede">What each term means, how it shows up in real engineering work, how Revolte applies it, and what it's often confused with.</p>
<form class="gx-hq" id="ghf" role="search">{SEARCH}<label class="gx-sr" for="ghq">Search terms</label><input autocomplete="off" id="ghq" placeholder='Search terms, such as "MCP" or "flaky"' type="search"/><button aria-label="Search" type="submit">{ARROW}</button></form></div></div>
<div class="gx-ig gx-rv">
<svg aria-hidden="true" class="gx-ig__w" preserveAspectRatio="none" viewBox="0 0 1200 520"><path d="M344 142 C 392 142 386 215 434 215"/><path d="M344 378 C 392 378 386 305 434 305"/><path d="M856 142 C 808 142 814 215 766 215"/><path d="M856 378 C 808 378 814 305 766 305"/></svg>
<div class="gx-ig__c gx-ig__c--1"><i>01</i><span>What it means</span><p>{F['def']}</p></div>
<div class="gx-ig__c gx-ig__c--2"><i>02</i><span>{F['rows'][0][0]}</span><p>{F['rows'][0][1]}</p></div>
<a class="gx-ig__t" href="#{F['id']}"><span class="gx-ig__k">{F['catn']}</span><b>{F['n']}</b><span class="gx-ig__az" aria-hidden="true">{''.join(f'<u>{c}</u>' for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')}</span></a>
<div class="gx-ig__c gx-ig__c--3"><i>03</i><span>{F['rows'][1][0]}</span><p>{F['rows'][1][1]}</p></div>
<div class="gx-ig__c gx-ig__c--4"><i>04</i><span>{F['rows'][2][0]}</span><p>{F['rows'][2][1]}</p></div>
</div>
<nav aria-label="Guides" class="gx-gl gx-rv"><span class="gx-eb">Read the guide</span><div>{guides}</div></nav>
</div>
</section>
<section class="gx-sec gx-about dark">
<div class="ps-w">
<div class="gx-ab gx-rv"><span class="gx-eb">About Revolte</span><div><h2>Revolte is an AI SDLC platform.</h2>
<p>Revolte runs engineering work as governed AI workflows. <span>Long-running agents plan, build, test, secure, modernise and operate software, around the clock, in Revolte's cloud, the customer's cloud or locally. People define the intent, approve the outcomes and sign off every run.</span></p></div></div>
<dl class="gx-ent gx-rv" style="--d:1">{ent}</dl>
</div>
</section>
<section class="gx-sec gx-map">
<div class="ps-w">
<div class="gx-head gx-rv"><span class="gx-eb">How the terms fit together</span><h2 class="gx-h2">From category to components.</h2></div>
<div class="gx-cmx gx-rv" id="gcm">{cmap}</div>
</div>
</section>
<section class="gx-sec gx-all" id="all">
<div class="ps-w">
<div class="gx-head gx-head--tools gx-rv"><div><span class="gx-eb">All terms</span><h2 class="gx-h2">Browse every term, A to Z.</h2></div>
<div class="gx-tools" role="search"><label class="gx-q">{SEARCH}<span class="gx-sr">Search terms</span><input autocomplete="off" id="gq" placeholder='Search terms, such as "MCP" or "flaky"' type="search"/></label>
<label class="gx-sel"><span class="gx-sr">Category</span><select aria-label="Category" id="gc">{opts}</select>{CHEV}</label></div></div>
<nav aria-label="Jump to letter" class="gx-az" id="gaz">{az}</nav>
<div class="gx-list" id="gl">{groups}</div>
<p class="gx-empty" hidden id="ge">No matching term. <a href="#">Suggest one</a> and we'll add it.</p>
</div>
</section>
<section class="gx-sec gx-close dark">
<div class="ps-w gx-close__g"><div class="gx-rv"><h2 class="gx-h2">See these ideas working in one platform.</h2><p class="gx-sub">Run a governed AI workflow on your own repository on the free plan.</p></div>
<div class="gx-close__c gx-rv" style="--d:1"><a class="gx-btn gx-btn--w" href="#">Start free {ARROW}</a><a class="gx-btn gx-btn--od" href="#">Book a demo</a></div></div>
</section>
'''
doc,main=shell('AI SDLC Glossary: Agentic Software Engineering Terms | Revolte',"Definitions, practical context and Revolte's approach for the key terms in AI software delivery, from AI SDLC and AI software factory to agent governance.")
main.clear();main.append(BS(body,'html.parser'))
open(ROOT+'/glossary.html','w').write(str(doc).replace('</body>','<script src="js/gloss.js"></script>\n</body>'));print('glossary.html built')
