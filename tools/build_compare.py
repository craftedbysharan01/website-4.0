#!/usr/bin/env python3
"""Rebuild the Compare hub and the six "Revolte vs X" pages in the Dec 11 design (Partha: treat Compare like the
Integrations / Workflows / Platform pages; UI cards are black on a gradient photo; tables use the master table style).
Input: src/compare*.html (section copy) and src/cmp-base/*.html, the earlier builds of these pages (copy from the Compare artifact XwPoujtU2mP557yCq8grhv,
with nav, footer, FAQ and close already in place). Copy and section order are kept; only the markup of each section
is rebuilt with cp- classes (css/cmp.css, js/cmp.js). Do not hand-edit compare*.html; re-run this script."""
from bs4 import BeautifulSoup as BS
import re
ROOT=__file__.rsplit('/tools/',1)[0]
AR='<svg aria-hidden="true" class="cp-ar" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
XX='<svg aria-hidden="true" class="cp-x" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg>'
DK='<svg aria-hidden="true" class="cp-dck" viewBox="0 0 28 24"><path d="m2 13 4.5 4.5L15 8"/><path d="m11.5 16 1.5 1.5L21.5 8"/></svg>'
CK='<svg aria-hidden="true" class="cp-ck" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
def _mark():
    d=BS(open(ROOT+'/src/cmp-base/compare.html').read(),'html.parser');sv=(d.find('header') or d.find('nav')).find('svg')
    subs=re.findall(r'M[^M]*',''.join(x['d'] for x in sv.find_all('path')))
    ps=['<path fill-rule="evenodd" d="'+''.join(m for m in subs if float(re.match(r'M\s*(-?[\d.]+)',m).group(1))<26)+'"/>']
    return '<svg aria-hidden="true" viewBox="0 0 26 21" fill="currentColor">'+''.join(ps)+'</svg>'
MARK=_mark()
import json
LOGOS=json.load(open(ROOT+'/src/compare-logos.json'))
ALIAS=[('GitHub Copilot','GitHub Copilot'),('Claude Code','Claude Code'),('Copilot','GitHub Copilot'),('Claude','Claude Code'),('Devin','Devin'),('Factory','Factory'),('Ona','Ona'),('Port','Port')]
def lg(n): return f'<i class="cp-lg" aria-hidden="true">{LOGOS[n]}</i>'
def brand_of(t):
    for k,n in ALIAS:
        if re.search(r'\b'+re.escape(k)+r'\b',t): return n
def add_logos(doc):
    """Partha (Dec 11): every brand slot shows its logo; tables show logos with the names."""
    sel='.cp-fit__n, .cp-vn__n, .cp-venn__n, .cp-vt__h [role=columnheader]:not(.is-rv), .cp-them__h, .cp-tbl thead th, .cp-pick a > span, .cp-pk__n, .cp-ld__t a, .cp-l4__t a, .cp-us--links nav a b, .cp-card__v b'
    for el in doc.select(sel):
        if el.find(class_='cp-lg') or 'x-us' in (el.get('class') or []): continue
        n=brand_of(el.get_text(' ',strip=True))
        if not n: continue
        el.insert(0,BS(lg(n),'html.parser'))
        el['class']=list(dict.fromkeys((el.get('class') or [])+['cp-bl']))
    for el in doc.select('.cp-ld__t'):
        if el.get_text(strip=True)=='Revolte': el.clear();el.append(BS(f'<span class="cp-chip"><i class="cp-lg" aria-hidden="true">{MARK}</i>Revolte</span>','html.parser'))
P={ # page -> (competitor name, photo key)
 'compare':(None,'jira'),'compare-devin':('Devin','jira'),'compare-factory':('Factory','aws'),'compare-ona':('Ona','google-cloud'),
 'compare-port':('Port','github'),'compare-claude-code':('Claude Code','figma'),'compare-copilot':('GitHub Copilot','mcp')}
NAME={'compare-devin.html':'Devin','compare-factory.html':'Factory','compare-ona.html':'Ona','compare-port.html':'Port','compare-claude-code.html':'Claude Code','compare-copilot.html':'GitHub Copilot'}
PH={'Devin':'jira','Factory':'aws','Ona':'google-cloud','Port':'github','Claude Code':'figma','GitHub Copilot':'mcp'}
def inner(el): return el.decode_contents().strip() if el else ''
def mono(n): return f'<i class="cp-mono" aria-hidden="true">{n[0]}</i>'
def lock(n,cls=''): return f'<span class="cp-lock {cls}"><b><i class="cp-mono cp-mono--rv" aria-hidden="true">{MARK}</i>Revolte</b><u>vs</u><b>{mono(n)}{n}</b></span>'
def head(w):
    eb=w.find(class_='pg-eb',recursive=False);h=w.find('h2',recursive=False)
    return f'<div class="cp-head cp-rv">'+(f'<span class="cp-eb">{inner(eb)}</span>' if eb else '')+(f'<h2 class="cp-h2">{inner(h)}</h2>' if h else '')+'</div>'
def note(w):
    n=w.find('p',class_='a-illu',recursive=False)
    if n and n.get_text(strip=True).startswith('From each vendor'): return ''  # Partha (Dec 12): no source note under the seven-product table
    return ''  # Partha (Dec 12, v390): no source notes under sections
def lis(ul): return ''.join(f'<li>{CK}<span>{inner(li)}</span></li>' for li in ul.find_all('li',recursive=False))
PHOTO='assets/img/tx-platform.jpg'
def rvh(t='Revolte'): return f'<span class="cp-rvh"><i aria-hidden="true">{MARK}</i>{t}</span>'
CURSOR='<svg aria-hidden="true" class="cp-dk__cur" viewBox="0 0 28 28"><path d="M6 3.5v19l5.2-4.6 3.4 7.6 3.3-1.5-3.4-7.5h7z" fill="#2b2b2e" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>'
DOCK_RV=f'<span class="cp-dk__t cp-dk__rv"><i aria-hidden="true">{MARK}</i><span class="cp-dk__sp" aria-hidden="true"></span>{CURSOR}<span class="cp-dk__n"><b>Revolte</b></span></span>'
def hero(s,key,comp,ph):
    t=s.find(class_='pg-hero__t');v=s.find(class_='pg-hero__v')
    ctas=''.join(f'<a class="cp-btn {"cp-btn--w" if i==0 else "cp-btn--od"}" href="{a.get("href","#")}">{a.get_text(" ",strip=True)}{AR if i==0 else ""}</a>' for i,a in enumerate(t.find(class_='pg-ctas').find_all('a')))
    crumb=f'<nav aria-label="Breadcrumb" class="cp-crumb"><a href="compare.html">Compare</a><span>/</span><span>Revolte vs {comp}</span></nav>' if comp else ''  # Partha (Dec 12): no Compare label on the hub hero
    cap=v.find(class_='a-illu')
    if comp:
        rows=v.find(class_='a-cx').find_all(class_='a-r',recursive=False)
        hd=[inner(d) for d in rows[0].find_all('div',recursive=False)]
        cells=[[inner(d) for d in r.find_all('div',recursive=False)] for r in rows[1:]]
        them=''.join(f'<div><dt>{c[0]}</dt><dd>{c[1]}</dd></div>' for c in cells)
        us=''.join(f'<div><dt>{c[0]}</dt><dd>{CK}<span>{c[2]}</span></dd></div>' for c in cells)
        cards=f'<div class="cp-dk__cards"><div class="cp-them cp-rv"><span class="cp-them__h">{hd[1]}</span><dl>{them}</dl></div><div class="cp-us cp-rv"><div class="cp-us__h">{rvh(hd[2])}<span class="cp-dots" aria-hidden="true"><i></i><i></i><i></i></span></div><dl>{us}</dl></div></div>'
        g='<span class="cp-dk__t cp-dk__g cp-dk__t--{}" aria-hidden="true"></span>'
        tiles=g.format('s1')+f'<span class="cp-dk__t cp-dk__t--s3"><i aria-hidden="true">{LOGOS[comp]}</i><span class="cp-dk__n"><b>{comp}</b></span></span>'+DOCK_RV+g.format('s3')+g.format('s1')
        # Partha (Dec 12, v384): on versus pages the gradient box holds the them/us UI cards; the dock is for the hub cover only
        stage=f'<div class="cp-dk cp-dk--vs cp-dk--cards">{cards}</div>';after=''
    else:
        hh=[inner(x) for x in v.find(class_='a-sfh').find_all('span')]
        its=[(d.a["href"],NAME[d.a["href"]],inner(d.find(class_="a-lab"))) for d in v.find(class_='a-sfb').find_all('div',recursive=False)]
        def tile(i,sz): h,n,l=its[i];return f'<a class="cp-dk__t cp-dk__t--{sz}" href="{h}"><i aria-hidden="true">{LOGOS[n]}</i><span class="cp-dk__n"><b>{n}</b><em>{l}</em></span></a>'
        tiles=tile(0,'s1')+tile(1,'s2')+tile(2,'s3')+DOCK_RV+tile(3,'s3')+tile(4,'s2')+tile(5,'s1')
        lst=''.join(f'<a href="{h}"><i class="cp-lg" aria-hidden="true">{LOGOS[n]}</i><span><b>{n}</b><em>{l}</em></span>{AR}</a>' for h,n,l in its)
        stage=f'<div class="cp-dk"><div class="cp-dk__bar">{tiles}</div><span class="cp-dk__k">{hh[0]}</span></div>';after=f'<nav class="cp-dk__list" aria-label="{hh[0]}">{lst}</nav>'
    tl=t.find(class_='a-trustline')
    tr='<span></span>'  # Partha (Dec 12): no trust line under the Compare hero
    foot='<div class="cp-w cp-hero__f">'+tr+'</div>'  # Partha (Dec 12, v389): no "Summary. Detail and sources below." caption
    return f'''<section class="cp-hero cp-hero--dock dark"><div class="cp-w">{crumb}<h1 class="cp-sr">{inner(t.find("h1"))}</h1>
<div class="cp-hero__g"><p class="cp-h1">{inner(t.find(class_="x-dh1"))}</p>
<div class="cp-hero__r"><p class="cp-lede">{inner(t.find(class_="pg-lede"))}</p><div class="cp-ctas">{ctas}</div></div></div></div>
{stage}</section>
<div class="cp-after dark{"" if comp else " cp-after--hub"}"><div class="cp-after__in">{after}</div>{foot}</div>'''
def answer(w):
    a=w.find(class_='a-ans2');p=a.find('p');txt=inner(p)
    if '<' not in txt:
        names=([COMP,COMP.split()[-1]] if COMP else list(NAME.values())+['Copilot','Coding','The others','Others','Most']);out=[];mut=False
        for x in re.split(r'(?<=[.?!])\s+',txt):
            if x.startswith('Revolte'): mut=False
            elif any(x.startswith(n) for n in names): mut=True
            out.append(f'<span>{x}</span>' if mut else x)
        txt=' '.join(out)
    return f'<div class="cp-ans cp-rv"><h2>{inner(a.find("h2"))}</h2><p>{txt}</p></div>'
def two(d,ph):
    out=''
    for c in d.find_all('div',recursive=False):
        rv='rv' in c.get('class',[]);li=c.find_all('li')
        if rv: out+=f'<div class="cp-flow is-rv"><div class="cp-flow__in"><h3>{rvh(inner(c.find(class_="a-th")))}</h3><ol>'+''.join(f'<li><i>{i+1:02d}</i><span>{inner(x)}</span></li>' for i,x in enumerate(li))+'</ol></div></div>'
        else: out+=f'<div class="cp-flow is-them"><div class="cp-flow__in"><h3>{inner(c.find(class_="a-th"))}</h3><ol>'+''.join(f'<li><i>{i+1:02d}</i><span>{inner(x)}</span></li>' for i,x in enumerate(li))+'</ol></div></div>'
    return f'<div class="cp-two cp-rv">{out}</div>'
def lab(h): return re.sub(r"<[^>]+>","",h)
def vt(sc):
    t=sc.find('table')
    for x in t.find_all(class_='a-ck'): x.decompose()  # Partha (Dec 12, v408): no 'You build' / 'Included' labels
    hs=[inner(x) for x in t.find('tr').find_all(['th','td'])]
    out=f'<div class="cp-vt__h" role="row"><span></span><span role="columnheader">{hs[1]}</span><span class="is-rv" role="columnheader">{rvh(hs[2])}</span></div>'
    for r in t.find('tbody').find_all('tr'):
        c=r.find_all(['th','td'])
        out+=f'<div class="cp-vt__r" role="row"><h3 role="rowheader">{inner(c[0])}</h3><div class="cp-vt__c" role="cell">{XX}<p><b class="cp-vt__l">{lab(hs[1])}</b>{inner(c[1])}</p></div><div class="cp-vt__c is-rv" role="cell">{DK}<p><b class="cp-vt__l">{lab(hs[2])}</b>{inner(c[2])}</p></div></div>'
    return f'<div class="cp-vt cp-rv" role="table">{out}</div>'
def table(sc):
    t=sc.find('table')
    if len(t.find('tr').find_all(['th','td']))==3: return vt(sc)
    t.attrs={}
    for c in t.find_all(['th','td']):
        if 'rv' in c.get('class',[]): c['class']=['x-us']
        elif c.get('class') is not None and not c.get('class'): del c['class']
    h=t.find('thead').find('th',class_='x-us')
    if h and h.get_text(strip=True)=='Revolte': h.clear();h.append(BS(f'<i class="cp-lg cp-lg--rv" aria-hidden="true">{MARK}</i><span>Revolte</span>','html.parser'))
    return f'<div class="cp-tbl cp-rv">{t}</div>'
def choose(d,ph):
    out=''
    for c in d.find_all('div',recursive=False):
        rv='rv' in c.get('class',[]);ct=c.find(class_='a-ctas')
        btn=''.join(f'<a class="cp-btn {"cp-btn--k" if i==0 else "cp-btn--ol"}" href="{a.get("href","#")}">{a.get_text(" ",strip=True)}{AR if i==0 else ""}</a>' for i,a in enumerate(ct.find_all('a'))) if ct else ''
        lab=c.find(class_='a-lab').get_text(' ',strip=True);w=lab.split(' ')
        nm=' '.join(w[1:-1]);pre,post=w[0],w[-1]
        head=f'{pre} {rvh(nm)} {post}' if rv else f'{pre} <b class="cp-fit__n">{nm}</b> {post}'
        ic='<i class="cp-fit__i cp-fit__i--y">'+CK+'</i>' if rv else '<i class="cp-fit__i cp-fit__i--n">'+XX+'</i>'
        rows=''.join(f'<li>{ic}<span>{inner(li.span) if li.span else inner(li)}</span></li>' for li in c.find('ul').find_all('li',recursive=False))
        out+=f'<div class="cp-fit__c{" is-rv" if rv else ""}"><h3 class="cp-fit__h">{head}</h3><ul>{rows}</ul>'+(f'<div class="cp-ctas">{btn}</div>' if btn else '')+'</div>'
    return f'<div class="cp-fit cp-rv">{out}</div>'

XSVG={
 'repeatable':'<path d="M70 26A34 34 0 1 1 40.6 43"/><path d="M33.7 47L40.6 43L40.6 51"/><path d="M65 50L81 60L65 70Z"/>',
 'governable':'<path d="M70 16l40 14v28c0 26-18 40-40 46-22-6-40-20-40-46V30z"/><path d="M54 60l12 12 22-24"/>',
 'provable':'<rect x="34" y="14" width="72" height="92" rx="6"/><path d="M48 36h44M48 50h44M48 64h24"/><circle cx="92" cy="88" r="12"/><path d="M86 88l4 4 8-8"/>',
 'port':'<rect x="20" y="22" width="44" height="34" rx="4"/><rect x="76" y="22" width="44" height="34" rx="4"/><rect x="20" y="66" width="44" height="34" rx="4"/><rect x="76" y="66" width="44" height="34" rx="4"/>',
 'revolte':'<rect x="22" y="22" width="96" height="76" rx="6"/><path d="M22 40h96"/><circle cx="32" cy="31" r="2.5"/><circle cx="42" cy="56" r="7"/><circle cx="70" cy="74" r="7"/><circle cx="98" cy="56" r="7"/><path d="M48 60l16 10M76 70l16-10"/>',
 'connected through mcp':'<rect x="12" y="42" width="40" height="36" rx="5"/><rect x="88" y="42" width="40" height="36" rx="5"/><path d="M52 60h36"/><circle cx="70" cy="60" r="6"/>',
 'copilot':'<path d="M20 100h100"/><rect x="26" y="78" width="16" height="22" rx="2"/><rect x="50" y="56" width="16" height="44" rx="2"/><rect x="74" y="66" width="16" height="34" rx="2"/><rect x="98" y="30" width="16" height="70" rx="2"/>',
 'revolte$':'<path d="M20 100h100"/><path d="M24 58h92"/><circle cx="24" cy="58" r="4"/><circle cx="116" cy="58" r="4"/><path d="M24 72h92" stroke-dasharray="2 4"/>',
}
def split(d):
    l=d.find('div',recursive=False);lede=l.find(class_='pg-lede')
    lis=d.find(class_='a-plist').find_all('li',recursive=False);n=len(lis);cols=''
    for i,li in enumerate(lis):
        t=li.b.get_text(' ',strip=True).lower()
        svg=XSVG.get('revolte$' if (t=='revolte' and n==2) else t,XSVG['revolte'])
        cols+=f'<li class="xw-c"><span class="xw-n">{i+1:02d}</span><svg aria-hidden="true" class="xw-a" viewBox="0 0 140 120">{svg}</svg><h3>{inner(li.b)}</h3><p>{inner(li.span)}</p></li>'
    hd=f'<div class="cp-xh cp-rv"><div><span class="cp-eb">{inner(l.find(class_="pg-eb"))}</span><h2 class="cp-h2">{inner(l.find("h2"))}</h2></div>'+(f'<p class="cp-sub">{inner(lede)}</p>' if lede else '')+'</div>'
    return f'{hd}<ol class="xw cp-xw cp-xw--{n} is-wait">{cols}</ol>'

def ovl(d,ph):
    # v410: Daylight "Not all PPAs are built the same" pattern. One joined card:
    # competitor muted panel left, Revolte on the g1 gradient right; shared points as a strip below.
    cs={}
    for c in d.find_all('div',recursive=False):
        cl=c.get('class',[])
        cs['rv' if 'a-us' in cl else 'mid' if 'a-mid' in cl else 'th']=c
    def rows(c,ic=''):
        return ''.join(f'<li>{ic}<span>{inner(li)}</span></li>' for li in c.ul.find_all('li',recursive=False))
    th,mid,rv=cs['th'],cs['mid'],cs['rv']
    tlab=inner(th.find(class_='a-lab'))
    name=tlab.split(' goes')[0]
    top=(f'<div class="cp-sx">'
         f'<div class="cp-sx__p is-them"><span class="cp-sx__eb">{tlab}</span><h3>{inner(th.h3)}</h3><ul>{rows(th,CK)}</ul></div>'
         f'<div class="cp-sx__p is-rv"><span class="cp-sx__pill">{inner(rv.find(class_="a-lab"))}</span><h3>{inner(rv.h3)}</h3><ul>{rows(rv,CK)}</ul></div>'
         f'</div>')
    both=(f'<div class="cp-sb"><div class="cp-sb__h"><span class="cp-sx__eb">{inner(mid.find(class_="a-lab"))}</span><h3>{inner(mid.h3)}</h3></div>'
          f'<ul>{rows(mid,CK)}</ul></div>')
    return f'<div class="cp-sxw cp-rv">{top}{both}</div>'

def lay(d):
    out='';hd=None
    for r in d.find_all(class_='a-row',recursive=False):
        a,b,c=r.find_all('div',recursive=False)
        def cell(x,rv):
            w=x.find(class_='a-who');f=w.find('b');foc=''  # Partha (Dec 12, v404): no 'Focus' chips
            if f: f.extract()
            return w.get_text(strip=True),f'<div class="cp-vt__c{" is-rv" if rv else ""}" role="cell">{DK if rv else XX}<p><b class="cp-vt__l">{w.get_text(strip=True)}</b>{foc}{inner(x.p)}</p></div>'
        nb,cb=cell(b,False);nc,cc=cell(c,True)
        if hd is None: hd=f'<div class="cp-vt__h" role="row"><span></span><span role="columnheader">{nb}</span><span class="is-rv" role="columnheader">{rvh(nc)}</span></div>'
        out+=f'<div class="cp-vt__r" role="row"><h3 role="rowheader">{inner(a.h3)}<small>{inner(a.p)}</small></h3>{cb}{cc}</div>'
    return f'<div class="cp-vt cp-vt--lay cp-rv" role="table">{hd}{out}</div>'
def sources(w):
    m=w.find(class_='a-method');s=''.join(f'<li>{inner(li)}</li>' for li in w.find(class_='a-srcs').find_all('li'))
    return f'<div class="cp-src cp-rv"><div><span class="cp-eb">{inner(w.find(class_="pg-eb"))}</span><h2 class="cp-h3">{inner(w.h2)}</h2><p>{inner(m)}</p></div><ul>{s}</ul></div>'
# hub-only blocks
def land(d):
    # Partha (Dec 12, v374): four cards in a row like the Governance roles cards; only the Revolte card sits on the gradient
    ic=['<path d="M4 6l5 6-5 6"/><path d="M12 18h8"/>','<rect x="4" y="7" width="16" height="12" rx="3"/><path d="M12 3v4"/><circle cx="9" cy="13" r="1"/><circle cx="15" cy="13" r="1"/>','<path d="M12 3 3 8l9 5 9-5-9-5z"/><path d="m3 13 9 5 9-5"/>']
    out='';k=0
    for c in d.find_all('div',recursive=False):
        rv='rv' in c.get('class',[])
        if rv: chip=f'<span class="cp-l4__ic cp-l4__ic--rv">{MARK}</span>'
        else: chip=f'<span class="cp-l4__ic"><svg aria-hidden="true" viewBox="0 0 24 24">{ic[k%3]}</svg></span>';k+=1
        out+=f'<div class="cp-l4__c{" is-rv" if rv else ""}">{chip}<h3>{inner(c.h3)}</h3><p>{inner(c.p)}</p><div class="cp-l4__t">{inner(c.find(class_="a-tools")).replace(" · ","")}</div></div>'
    return f'<div class="cp-l4 cp-rv">{out}</div>'
def pick(d):
    # Partha (Dec 12, v375): same layout as "Under the hood" on Plan and specify: big name with logo left, need right, arrow
    out=''
    for a in d.find_all('a',recursive=False):
        n=inner(a.find('span'));rv=n.strip()=='Revolte'
        if '(' in n: x=n.index('(');n=n[:x].rstrip()+f'<small>{n[x:]}</small>'
        nm=f'<i class="cp-lg cp-lg--rv" aria-hidden="true">{MARK}</i>{n}' if rv else n
        out+=f'<a class="{"is-rv" if rv else ""}" href="{a["href"]}"><b class="cp-pk__n">{nm}</b><span>{inner(a.b)}</span>{AR}</a>'
    return f'<div class="cp-pk cp-rv">{out}</div>'
def cards(d):
    out=''
    for gi,a in enumerate(d.find_all('a',recursive=False)):  # Partha (Dec 12, v385): a different shade per card
        n=NAME[a['href']]
        out+=f'<a class="cp-card" href="{a["href"]}"><span class="cp-card__v" style="background-image:url(assets/dw/g{gi+1}.jpg)"><small>Revolte vs</small><b>{n}</b></span><span class="cp-card__b"><h3>{inner(a.h3)}</h3><p>{inner(a.p)}</p><span class="cp-card__go">{inner(a.find(class_="a-go")).replace("→","").strip()}{AR}</span></span></a>'
    return f'<div class="cp-cards cp-rv">{out}</div>'

def build(key):
    global COMP
    comp,ph=P[key];COMP=comp;doc=BS(open(f'{ROOT}/src/cmp-base/{key}.html').read(),'html.parser');main=doc.find('main')
    main['class']=list(dict.fromkeys(main.get('class',[])+['cp']))
    if not doc.find('link',href='css/cmp.css'): doc.find('link',href='css/rv.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/cmp.css'))
    src=BS(open(f'{ROOT}/src/{key}.html').read().replace('{{AR}}',''),'html.parser').find_all('section')
    base=main.find_all('section',recursive=False)
    if len(src)!=len(base): raise SystemExit(f'{key}: section count differs {len(src)} {len(base)}')
    for s,o in zip(base,src):
        cl=s.get('class',[]);w=o.find(class_='wrap')
        if 'pg-faq' in cl: continue
        if 'pg-close' in cl:
            x=s.find(class_='x-ph')
            if x: x['style']=f'background-image:url({PHOTO})'
            s['class']=cl+['cp-close'];continue
        if 'pg-hero' in cl: new=hero(o,key,comp,ph)
        else:
            dark='dark' in cl;body=''
            if w.find(class_='a-ans2',recursive=False): body=answer(w);k='cp-sec--ans';dark=True
            elif w.find(class_='a-split',recursive=False): body=split(w.find(class_='a-split'));k='cp-sec--xw';dark=True
            elif w.find(class_='a-srcs',recursive=False): s.decompose();continue  # Partha (Dec 12, v387): no 'How we built this comparison' section
            else:
                k='';body=head(w)
                for c in w.find_all('div',recursive=False):
                    c1=c.get('class',[])
                    if 'a-two' in c1: body+=two(c,ph)
                    elif 'a-scroll' in c1 or 'a-cmx-wrap' in c1: body+=table(c)
                    elif 'a-choose' in c1: body+=choose(c,ph)
                    elif 'a-ovl' in c1: body+=ovl(c,ph);dark=False;k='cp-sec--ovl'
                    elif 'a-lay' in c1: body+=lay(c)
                    elif 'a-land' in c1: body+=land(c)
                    elif 'a-pick' in c1: body+=pick(c);dark=True;k='cp-sec--pick'
                    elif 'a-cards6' in c1: body+=cards(c)
                    else: raise SystemExit(f'{key}: unhandled block {c1}')
                body+=note(w)
            sid=f' id="{s["id"]}"' if s.get('id') else ''
            bgx='<div class="cp-xph" aria-hidden="true"></div>' if k=='cp-sec--xw' else ''
            new=f'<section class="cp-sec {k}{" dark" if dark else ""}"{sid}>{bgx}<div class="cp-w">{body}</div></section>'
        s.replace_with(BS(new,'html.parser'))
    add_logos(doc)
    html=str(doc)
    if 'js/cmp.js' not in html: html=html.replace('</body>','<script src="js/cmp.js"></script>\n</body>')
    open(f'{ROOT}/{key}.html','w').write(html);print(key,'built')
for k in P: build(k)
