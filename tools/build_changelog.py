#!/usr/bin/env python3
"""Build changelog.html. Design approved by Partha on Dec 11 (hero, filter tabs with search, dated timeline with sticky dates,
coloured tags, dark card on a photo). Content is his changelog (uploaded Dec 11), stored in src/changelog.json:
latest release, "The shift" figure, three eras, each with dated periods and entries tagged Added / Improved / Milestone.
Head, nav and footer come from src/wf-base/workflows.html. The page reuses the glossary hub's base styles
(main id p-gloss, css/gloss.css) and adds css/changelog.css (cl- classes) and js/changelog.js. Do not hand-edit changelog.html."""
import json
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
D=json.load(open(ROOT+'/src/changelog.json'))
ARROW='<svg aria-hidden="true" class="gx-ar" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
SEARCH='<svg aria-hidden="true" class="gx-ic" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>'
CATS=[('all','All'),('new','Added'),('imp','Improved'),('mile','Milestone')]
PTS=[(8,195,'November 2024'),(228,162,'September 2025'),(448,118,'March 2026'),(668,68,'October 2026')]
def figure(sh):
    g=''
    for i,(x,y,_) in enumerate(PTS):
        lab=sh['cols'][i]['d'];w=len(lab)*7.6+18;cx=max(x,w/2)
        g+=(f'<line x1="{x}" y1="{y-28}" x2="{x}" y2="{y-9}" stroke="#111110" stroke-width="1" stroke-dasharray="2 3" opacity=".6"/>'
            f'<rect x="{cx-w/2:.1f}" y="{y-52}" width="{w:.1f}" height="24" rx="4" fill="#111110"/>'
            f'<text x="{cx:.1f}" y="{y-36}" text-anchor="middle" fill="#fff" font-size="11.5" font-weight="500">{lab}</text>'
            f'<circle cx="{x}" cy="{y}" r="6.5" fill="#fff" stroke="{"#FF473A" if i==3 else "#111110"}" stroke-width="3"/>')
    return (f'<svg viewBox="0 0 880 252" role="img" aria-label="{sh["desc"]}" preserveAspectRatio="xMidYMid meet">'
            '<path d="M 8 195 C 118 195 118 162 228 162 C 338 162 338 118 448 118 C 558 118 558 68 668 68" fill="none" stroke="#111110" stroke-width="2" stroke-linecap="round"/>'
            '<path d="M 668 68 C 740 58 810 44 872 24" fill="none" stroke="#FF473A" stroke-width="2" stroke-linecap="round" stroke-dasharray="2 9"/>'+g+'</svg>')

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

def item(e):
    return (f'<div class="cl-i" data-cat="{e["k"]}"><span class="cl-tag cl-tag--{e["k"]}">{e["tag"]}</span><h3>{e["t"]}</h3>'
            +''.join(f'<p>{x}</p>' for x in e['p'])+''.join(f'<p class="cl-lk">{x}</p>' for x in e['lk'])+'</div>')
def row(r):
    sub=f'<span>{r["sub"]}</span>' if r['sub'] else ''
    return (f'<article class="cl-e gx-rv" id="{r["id"]}"><div class="cl-e__d"><div><time>{r["d"]}</time>{sub}</div></div>'
            f'<div class="cl-e__b">{"".join(item(e) for e in r["e"])}</div></article>')
def era(e):
    return (f'<section class="cl-era" id="{e["id"]}"><header class="cl-era__h gx-rv"><span class="gx-eb">{e["k"]}</span><h2 class="gx-h2">{e["h"]}</h2><p>{e["p"]}</p></header>'
            +''.join(row(r) for r in e['rows'])+'</section>')
L=D['latest'];SH=D['shift']
tabs=''.join(f'<button aria-selected="{"true" if i==0 else "false"}" data-cat="{k}" role="tab" type="button">{n}</button>' for i,(k,n) in enumerate(CATS))
cols=''.join(f'<div><span>{c["d"]}</span><h3>{c["h"]}</h3><p>{c["p"]}</p></div>' for c in SH['cols'])
body=f'''
<section class="gx-hero cl-hero">
<div class="ps-w">
<div class="gx-hero__t"><div><h1 class="gx-h1">{D['h1']}<span class="fs">.</span></h1></div>
<p class="gx-lede">{D['lead']}</p></div>
<div class="cl-vis cl-latest gx-rv"><a class="cl-lt" href="{L['href']}"><span class="cl-lt__k">{L['ey']}</span><b>{L['h']}</b><p>{L['p']}</p><span class="cl-lt__go">{L['go']} {ARROW}</span></a></div>
<div class="cl-shift gx-rv"><div class="cl-shift__h"><div><span class="gx-eb">{SH['ey']}</span><h2 class="gx-h2">{SH['h']}</h2></div><p>{SH['p']}</p></div>
<figure>{figure(SH)}<div class="cl-shift__c">{cols}</div><figcaption>{SH['cap']}</figcaption></figure></div>
<div class="cl-bar gx-rv"><div aria-label="Filter releases" class="cl-tabs" id="ct" role="tablist">{tabs}</div>
<label class="gx-q cl-q">{SEARCH}<span class="gx-sr">Search releases</span><input autocomplete="off" id="cq" placeholder="Search releases" type="search"/></label></div>
<div class="cl-list" id="cl">{"".join(era(e) for e in D['eras'])}</div>
<p class="gx-empty" hidden id="ce">No matching release.</p>
</div>
</section>
<section class="gx-sec gx-close dark">
<div class="ps-w gx-close__g"><div class="gx-rv"><h2 class="gx-h2">Try the latest release on your own code.</h2><p class="gx-sub">Run a governed AI workflow on your own repository on the free plan.</p></div>
<div class="gx-close__c gx-rv" style="--d:1"><a class="gx-btn gx-btn--w" href="#">Start free {ARROW}</a><a class="gx-btn gx-btn--od" href="#">Book a demo</a></div></div>
</section>
'''
doc,main=shell('Revolte Changelog','What changed in Revolte and when. Every release, newest first.')
main.clear();main.append(BS(body,'html.parser'))
open(ROOT+'/changelog.html','w').write(str(doc).replace('</body>','<script src="js/changelog.js"></script>\n</body>'));print('changelog.html built')
