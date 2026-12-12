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
# v428: About Revolte fact sheet as a bento of product cards (same words, split on the source's own separators)
E=dict(D['entity'])
def _sp(v):return [x.strip() for x in v.split(' · ') if x.strip()]
def _hd(k):return f'<span class="gx-bk">{k}</span>'
CICONS=['<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><rect height="8" rx="2" width="8" x="3" y="3"></rect> <path d="M7 11v4a2 2 0 0 0 2 2h4"></path> <rect height="8" rx="2" width="8" x="13" y="13"></rect></svg>', '<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"></path> <path d="M14 2v5a1 1 0 0 0 1 1h5"></path> <path d="M10 9H8"></path> <path d="M16 13H8"></path> <path d="M16 17H8"></path></svg>', '<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"></path> <path d="m3.3 7 8.7 5 8.7-5"></path> <path d="M12 22V12"></path></svg>', '<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83z"></path> <path d="M2 12a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 12"></path> <path d="M2 17a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 17"></path></svg>', '<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"></path> <path d="m9 12 2 2 4-4"></path></svg>', '<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M12 16v5"></path> <path d="M16 14.639V21"></path> <path d="M20 10.656V21"></path> <path d="m22 3-8.646 8.646a.5.5 0 0 1-.708 0L9.354 8.354a.5.5 0 0 0-.707 0L2 15"></path> <path d="M4 18.463V21"></path> <path d="M8 14.656V21"></path></svg>']
SEALS='<svg class="seal" viewBox="0 0 80 80" role="img" aria-label="SOC 2 Type 2"><defs><path id="sr-gx" d="M40,40 m-29,0 a29,29 0 1,1 58,0 a29,29 0 1,1 -58,0"/></defs><circle cx="40" cy="40" r="38" class="s1"/><circle cx="40" cy="40" r="22" class="s2"/><text class="st"><textPath href="#sr-gx" startOffset="0" textLength="178">INDEPENDENTLY AUDITED · SECURITY · </textPath></text><text x="40" y="41" class="sb" text-anchor="middle">SOC 2</text><text x="40" y="51" class="ss" text-anchor="middle">TYPE 2</text><circle cx="40" cy="25.5" r="1.6" class="sd"/></svg><svg class="seal" viewBox="0 0 80 80" role="img" aria-label="GDPR compliant"><circle cx="40" cy="40" r="38" class="s1"/><circle cx="40" cy="40" r="22" class="s2"/><circle cx="69.00" cy="40.00" r="1.5" class="sd"/><circle cx="65.11" cy="54.50" r="1.5" class="sd"/><circle cx="54.50" cy="65.11" r="1.5" class="sd"/><circle cx="40.00" cy="69.00" r="1.5" class="sd"/><circle cx="25.50" cy="65.11" r="1.5" class="sd"/><circle cx="14.89" cy="54.50" r="1.5" class="sd"/><circle cx="11.00" cy="40.00" r="1.5" class="sd"/><circle cx="14.89" cy="25.50" r="1.5" class="sd"/><circle cx="25.50" cy="14.89" r="1.5" class="sd"/><circle cx="40.00" cy="11.00" r="1.5" class="sd"/><circle cx="54.50" cy="14.89" r="1.5" class="sd"/><circle cx="65.11" cy="25.50" r="1.5" class="sd"/><text x="40" y="41" class="sb" text-anchor="middle">GDPR</text><text x="40" y="51" class="ss" text-anchor="middle">COMPLIANT</text></svg>'
CK2='<svg aria-hidden="true" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
XX2='<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg>'
def _bento():
    o=[]
    cat=_sp(E['Category'])
    o.append(f'<div class="gx-bc gx-bc--hero">{_hd("Tagline")}<p class="gx-bc__tag">{E["Tagline"]}</p><div class="gx-bc__foot">{_hd("Category")}<div class="gx-pills">'+''.join(f'<span>{c}</span>' for c in cat)+'</div></div></div>')
    comp=_sp(E['Components'])
    o.append(f'<div class="gx-bc gx-bc--comp">{_hd("Components")}<ol class="gx-stack">'+''.join(f'<li style="--k:{i}"><i>{CICONS[i]}</i><b>{c}</b></li>' for i,c in enumerate(comp))+'</ol></div>')
    runs=_sp(E['Runs'])
    o.append(f'<div class="gx-bc gx-bc--runs">{_hd("Runs")}<ul class="gx-runs">'+''.join(f'<li class="{"is-soon" if "coming soon" in r else ""}"><i></i>{r}</li>' for r in runs)+'</ul></div>')
    o.append(f'<div class="gx-bc gx-bc--models">{_hd("Models")}<p>{E["Models"]}</p><div class="gx-mdl" aria-hidden="true"><span>Anthropic</span><span>OpenAI</span><span>xAI</span></div></div>')
    ig=_sp(E['Integrations'])
    o.append(f'<div class="gx-bc gx-bc--int">{_hd("Integrations")}<ul class="gx-chk">'+''.join(f'<li>{CK2}{x}</li>' for x in ig)+'</ul><div class="gx-mdl" aria-hidden="true"><span>GitHub</span><span>Jira</span><span>Figma</span><span>MCP</span></div></div>')
    sec=_sp(E['Security'])
    o.append(f'<div class="gx-bc gx-bc--sec">{_hd("Security")}<div class="gx-seals seals">'+SEALS+'</div><ul class="gx-chk">'+''.join(f'<li>{CK2}{x}</li>' for x in sec[2:])+'</ul></div>')
    isn=E['Is not']
    parts=[x.strip() for x in isn.replace(', or ',', ').split(', ')]
    o.append(f'<div class="gx-bc gx-bc--not">{_hd("Is not")}<p class="gx-sr">{isn}</p><ul class="gx-nots" aria-hidden="true">'+''.join(f'<li>{XX2}<s>{x[0].upper()+x[1:]}</s></li>' for x in parts)+'</ul></div>')
    return '<div class="gx-bento gx-rv" style="--d:1">'+''.join(o)+'</div>'
BENTO=_bento()
cmap=('<div class="gx-tabs" role="tablist">'+''.join(f'<button aria-selected="{"true" if i==0 else "false"}" class="gx-tab{" is-on" if i==0 else ""}" role="tab" type="button"><i>0{i+1}</i><b>{c["h"]}</b></button>' for i,c in enumerate(D['cmap']))+'</div>'
      +''.join(f'<div class="gx-pane{" is-on" if i==0 else ""}" role="tabpanel"{"" if i==0 else " hidden"}><div><span class="gx-eb">{c["lv"]}</span><h3>{c["h"]}</h3><p>{c["p"]}</p></div><nav>'
             +''.join(f'<a href="#{a}"><i>{j+1:02d}</i><b>{n}</b>{ARROW}</a>' for j,(a,n) in enumerate(c['a']))+'</nav></div>' for i,c in enumerate(D['cmap'])))
F=BY['t-ai-sdlc']
guides=''.join(f'<a href="{t["guide"]}"><b>{t["n"]}</b>{ARROW}</a>' for t in T if t.get('guide') and t['id']!='t-ai-sdlc-platform')

# v414 hero (Partha): a line-drawn globe with gently moving meridians (SVG, no 3D, no interaction), a frosted search bar as
# the focus, and a background pattern of tiny repeating A to Z letters that grow under the pointer and jump to that letter.
import math
LET=[g for g in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' if any(t['n'][:1].upper()==g for t in T)]
def _lineglobe():
    R=200;c=210;o=[f'<circle class="gx-lg__o" cx="{c}" cy="{c}" r="{R}"/>']
    for lat in (-60,-40,-20,0,20,40,60):
        y=c-R*math.sin(math.radians(lat));rx=R*math.cos(math.radians(lat))
        o.append(f'<ellipse class="gx-lg__p" cx="{c}" cy="{y:.1f}" rx="{rx:.1f}" ry="{rx*.16:.1f}"/>')
    n=9;dur=36
    for k in range(n):
        ph=180/n*k
        vals=';'.join(f'{R*abs(math.cos(math.radians(ph+j*15))):.1f}' for j in range(13))
        o.append(f'<ellipse class="gx-lg__m" cx="{c}" cy="{c}" rx="{R*abs(math.cos(math.radians(ph))):.1f}" ry="{R}"><animate attributeName="rx" dur="{dur}s" repeatCount="indefinite" values="{vals}" calcMode="linear"/></ellipse>')
    o.append(f'<circle class="gx-lg__glint" cx="{c}" cy="{c}" r="{R}" pathLength="100"/>')
    o.append(f'<ellipse class="gx-lg__glint gx-lg__glint--2" cx="{c}" cy="{c}" rx="{R}" ry="{R*.16:.1f}" pathLength="100"/>')
    return f'<svg class="gx-lg" viewBox="0 0 420 420" aria-hidden="true">{"".join(o)}</svg>'
LGLOBE=_lineglobe()

GDS=[t for t in T if t.get('guide') and t['id']!='t-ai-sdlc-platform']
GCV=dict(zip(['glossary-ai-sdlc.html','glossary-ai-software-factory.html','glossary-agentic-sdlc.html','glossary-ai-engineering-workflows.html','glossary-context-engineering.html','glossary-long-running-agents.html','glossary-agent-governance.html'],
 ['platform-and-context','governance-and-trust','agentic-sdlc','why-we-build-it-this-way','evidence-and-quality','leadership-and-operating-model','platform-and-context']))
def _gcards():
    o=''
    for j,t in enumerate(GDS):
        side='l' if j<4 else 'r'
        cv=GCV.get(t['guide'],'platform-and-context')
        o+=f'<a class="gx-gc gx-gc--{side}" data-i="{j}" href="{t["guide"]}" style="--gi:{j}"><b>{t["n"]}</b></a>'
    return f'<svg class="gx-gw" aria-hidden="true"></svg>{o}'
GCARDS=_gcards()
AZP='<div class="gx-azp" id="gazp" aria-hidden="true"></div>'

body=f'''
<section class="gx-gb gx-gb--l" id="ggb" data-let="{''.join(LET)}">
{AZP}
<div class="ps-w">
<div class="gx-gb__t"><h1 class="gx-h1">The language of AI software delivery, explained in practice<span class="fs">.</span></h1>
<p class="gx-lede">What each term means, how it shows up in real engineering work, how Revolte applies it, and what it's often confused with.</p></div>
<div class="gx-gb__s">
{LGLOBE}
{GCARDS}
<form class="gx-hq gx-gb__q" id="ghf" role="search">{SEARCH}<label class="gx-sr" for="ghq">Search terms</label><input autocomplete="off" id="ghq" placeholder="Search {len(T)} terms" type="search"/><button aria-label="Search" type="submit">{ARROW}</button></form>
</div>
<nav aria-label="Guides" class="gx-gl gx-gl--m gx-rv"><span class="gx-eb">Read the guide</span><div>{guides}</div></nav>
</div>
</section>
<section class="gx-sec gx-about dark">
<div class="ps-w">
<div class="gx-ab gx-rv"><span class="gx-eb">About Revolte</span><div><h2>Revolte is an AI SDLC platform.</h2>
<p>Revolte runs engineering work as governed AI workflows. <span>Long-running agents plan, build, test, secure, modernise and operate software, around the clock, in Revolte's cloud, the customer's cloud or locally. People define the intent, approve the outcomes and sign off every run.</span></p></div></div>
{BENTO}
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
open(ROOT+'/glossary.html','w').write(str(doc).replace('family=Geist+Mono:wght@400&amp;display','family=Geist+Mono:wght@400&amp;family=Cinzel:wght@400;500&amp;display').replace('</body>','<script src="js/gloss.js"></script>\n</body>'));print('glossary.html built')
