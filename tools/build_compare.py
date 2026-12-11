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
CK='<svg aria-hidden="true" class="cp-ck" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
def _mark():
    d=BS(open(ROOT+'/src/cmp-base/compare.html').read(),'html.parser');sv=(d.find('header') or d.find('nav')).find('svg')
    subs=re.findall(r'M[^M]*',''.join(x['d'] for x in sv.find_all('path')))
    ps=['<path fill-rule="evenodd" d="'+''.join(m for m in subs if float(re.match(r'M\s*(-?[\d.]+)',m).group(1))<26)+'"/>']
    return '<svg aria-hidden="true" viewBox="0 0 26 21" fill="currentColor">'+''.join(ps)+'</svg>'
MARK=_mark()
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
    return f'<p class="cp-note">{inner(n)}</p>' if n else ''
def lis(ul): return ''.join(f'<li>{CK}<span>{inner(li)}</span></li>' for li in ul.find_all('li',recursive=False))
def table(sc):
    t=sc.find('table');t.attrs={}
    for c in t.find_all(['th','td']):
        if 'rv' in c.get('class',[]): c['class']=['x-us']
        elif c.get('class') is not None and not c.get('class'): del c['class']
    return f'<div class="cp-tbl cp-rv">{t}</div>'

def hero(s,key,comp,ph):
    t=s.find(class_='pg-hero__t');v=s.find(class_='pg-hero__v')
    ctas=''.join(f'<a class="cp-btn {"cp-btn--k" if i==0 else "cp-btn--o"}" href="{a.get("href","#")}">{a.get_text(" ",strip=True)}{AR if i==0 else ""}</a>' for i,a in enumerate(t.find(class_='pg-ctas').find_all('a')))
    top=lock(comp) if comp else '<span class="cp-lock"><b><i class="cp-mono cp-mono--rv" aria-hidden="true">'+MARK+'</i>Revolte</b><u>vs</u><b>the alternatives</b></span>'
    if comp:
        rows=v.find(class_='a-cx').find_all(class_='a-r',recursive=False)
        hd=[inner(d) for d in rows[0].find_all('div',recursive=False)]
        body=''.join('<div class="cp-sum__r">'+''.join(f'<{"dt" if i==0 else "dd"}{" class=rv" if i==2 else ""}>{inner(d)}</{"dt" if i==0 else "dd"}>' for i,d in enumerate(r.find_all('div',recursive=False)))+'</div>' for r in rows[1:])
        cap=v.find(class_='a-illu')
        card=f'<div class="cp-sum"><div class="cp-sum__h"><span></span><span>{hd[1]}</span><span class="rv">{hd[2]}</span></div><dl>{body}</dl></div>'+(f'<p class="cp-cap">{inner(cap)}</p>' if cap else '')
    else:
        hh=[inner(x) for x in v.find(class_='a-sfh').find_all('span')]
        items=''.join(f'<a href="{d.a["href"]}">{mono(NAME[d.a["href"]])}<span><b>{NAME[d.a["href"]]}</b><em>{inner(d.find(class_="a-lab"))}</em></span>{AR}</a>' for d in v.find(class_='a-sfb').find_all('div',recursive=False))
        card=f'<div class="cp-sum cp-sum--links"><div class="cp-sum__h cp-sum__h--2"><span>{hh[0]}</span><span>{hh[1]}</span></div><nav>{items}</nav></div>'
    tl=t.find(class_='a-trustline')
    return f'''<section class="cp-hero"><div class="cp-w cp-hero__g">
<div class="cp-hero__t">{top}<h1 class="cp-eb">{inner(t.find("h1"))}</h1><p class="cp-h1">{inner(t.find(class_="x-dh1"))}</p>
<p class="cp-lede">{inner(t.find(class_="pg-lede"))}</p><div class="cp-ctas">{ctas}</div>{f'<p class="cp-trust">{inner(tl)}</p>' if tl else ''}</div>
<div class="cp-panel cp-rv" style="background-image:url(assets/dw/ig-{ph}-d.jpg)">{card}</div></div></section>'''

def answer(w):
    a=w.find(class_='a-ans2')
    return f'<div class="cp-ans cp-rv"><div><span class="cp-eb">{inner(a.find(class_="a-lab"))}</span><h2 class="cp-h2">{inner(a.find("h2"))}</h2></div><p>{inner(a.find("p"))}</p></div>'
def two(d,ph):
    cols=''.join(f'<div class="cp-steps{" is-rv" if "rv" in c.get("class",[]) else ""}"><h3>{inner(c.find(class_="a-th"))}</h3><ol>'+''.join(f'<li><i>{i+1:02d}</i><span>{inner(li)}</span></li>' for i,li in enumerate(c.find_all('li')))+'</ol></div>' for c in d.find_all('div',recursive=False))
    return f'<div class="cp-panel cp-panel--2 cp-rv" style="background-image:url(assets/dw/ig-{ph}-d.jpg)">{cols}</div>'
def choose(d,ph):
    out=''
    for c in d.find_all('div',recursive=False):
        rv='rv' in c.get('class',[]);ct=c.find(class_='a-ctas')
        btn=''.join(f'<a class="cp-btn {"cp-btn--w" if i==0 else "cp-btn--od"}" href="{a.get("href","#")}">{a.get_text(" ",strip=True)}{AR if i==0 else ""}</a>' for i,a in enumerate(ct.find_all('a'))) if ct else ''
        st=f' style="background-image:url(assets/dw/ig-{ph}-d.jpg)"' if rv else ''
        out+=f'<div class="cp-ch{" is-rv" if rv else ""}"{st}><div class="cp-ch__in"><h3>{inner(c.find(class_="a-lab"))}</h3><ul>{lis(c.find("ul"))}</ul>'+(f'<div class="cp-ctas">{btn}</div>' if btn else '')+'</div></div>'
    return f'<div class="cp-choose cp-rv">{out}</div>'
def split(d):
    l=d.find('div',recursive=False);lede=l.find(class_='pg-lede')
    rows=''.join(f'<li><b>{inner(li.b)}</b><span>{inner(li.span)}</span></li>' for li in d.find(class_='a-plist').find_all('li',recursive=False))
    return f'<div class="cp-split"><div class="cp-rv"><span class="cp-eb">{inner(l.find(class_="pg-eb"))}</span><h2 class="cp-h2">{inner(l.find("h2"))}</h2>'+(f'<p class="cp-sub">{inner(lede)}</p>' if lede else '')+f'</div><ul class="cp-plist cp-rv">{rows}</ul></div>'
def ovl(d,ph):
    out=''
    for c in d.find_all('div',recursive=False):
        k=' is-rv' if 'a-us' in c.get('class',[]) else (' is-mid' if 'a-mid' in c.get('class',[]) else '')
        st=f' style="background-image:url(assets/dw/ig-{ph}-d.jpg)"' if k==' is-rv' else ''
        out+=f'<div class="cp-ov{k}"{st}><div class="cp-ch__in"><span class="cp-eb">{inner(c.find(class_="a-lab"))}</span><h3>{inner(c.h3)}</h3><ul>{lis(c.ul)}</ul></div></div>'
    return f'<div class="cp-ovl cp-rv">{out}</div>'
def lay(d):
    out=''
    for r in d.find_all(class_='a-row',recursive=False):
        a,b,c=r.find_all('div',recursive=False)
        def cell(x):
            w=x.find(class_='a-who');f=w.find('b');foc=f'<em>{inner(f)}</em>' if f else ''
            if f: f.extract()
            return f'<div class="cp-lay__c{" is-focus" if foc else ""}"><span class="cp-who">{w.get_text(strip=True)}{foc}</span><p>{inner(x.p)}</p></div>'
        out+=f'<div class="cp-lay__r"><div><h3>{inner(a.h3)}</h3><p>{inner(a.p)}</p></div>{cell(b)}{cell(c)}</div>'
    return f'<div class="cp-lay cp-rv">{out}</div>'
def sources(w):
    m=w.find(class_='a-method');s=''.join(f'<li>{inner(li)}</li>' for li in w.find(class_='a-srcs').find_all('li'))
    return f'<div class="cp-src cp-rv"><div><span class="cp-eb">{inner(w.find(class_="pg-eb"))}</span><h2 class="cp-h3">{inner(w.h2)}</h2><p>{inner(m)}</p></div><ul>{s}</ul></div>'
# hub-only blocks
def land(d):
    out=''
    for c in d.find_all('div',recursive=False):
        rv='rv' in c.get('class',[]);st=' style="background-image:url(assets/dw/ig-jira-d.jpg)"' if rv else ''
        out+=f'<div class="cp-ld{" is-rv" if rv else ""}"{st}><div class="cp-ch__in"><span class="cp-eb">{inner(c.find(class_="a-who"))}</span><h3>{inner(c.h3)}</h3><p>{inner(c.p)}</p><div class="cp-ld__t">{inner(c.find(class_="a-tools"))}</div></div></div>'
    return f'<div class="cp-land cp-rv">{out}</div>'
def pick(d):
    out=''.join(f'<a href="{a["href"]}"><b>{inner(a.b)}</b><span>{inner(a.find("span"))}</span>{AR}</a>' for a in d.find_all('a',recursive=False))
    return f'<div class="cp-pick cp-rv">{out}</div>'
def cards(d):
    out=''
    for a in d.find_all('a',recursive=False):
        n=NAME[a['href']]
        out+=f'<a class="cp-card" href="{a["href"]}"><span class="cp-card__v" style="background-image:url(assets/dw/ig-{PH[n]}-d.jpg)">{lock(n,"cp-lock--d")}</span><span class="cp-card__b"><h3>{inner(a.h3)}</h3><p>{inner(a.p)}</p><span class="cp-card__go">{inner(a.find(class_="a-go")).replace("→","").strip()}{AR}</span></span></a>'
    return f'<div class="cp-cards cp-rv">{out}</div>'

def build(key):
    comp,ph=P[key];doc=BS(open(f'{ROOT}/src/cmp-base/{key}.html').read(),'html.parser');main=doc.find('main')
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
            if x: x['style']=f'background-image:url(assets/dw/ig-{ph}-d.jpg)'
            s['class']=cl+['cp-close'];continue
        if 'pg-hero' in cl: new=hero(o,key,comp,ph)
        else:
            dark='dark' in cl;body=''
            if w.find(class_='a-ans2',recursive=False): body=answer(w);k='cp-sec--ans'
            elif w.find(class_='a-split',recursive=False): body=split(w.find(class_='a-split'));k='cp-sec--split'
            elif w.find(class_='a-srcs',recursive=False): body=sources(w);k='cp-sec--src'
            else:
                k='';body=head(w)
                for c in w.find_all('div',recursive=False):
                    c1=c.get('class',[])
                    if 'a-two' in c1: body+=two(c,ph)
                    elif 'a-scroll' in c1 or 'a-cmx-wrap' in c1: body+=table(c)
                    elif 'a-choose' in c1: body+=choose(c,ph)
                    elif 'a-ovl' in c1: body+=ovl(c,ph)
                    elif 'a-lay' in c1: body+=lay(c)
                    elif 'a-land' in c1: body+=land(c)
                    elif 'a-pick' in c1: body+=pick(c)
                    elif 'a-cards6' in c1: body+=cards(c)
                    else: raise SystemExit(f'{key}: unhandled block {c1}')
                body+=note(w)
            sid=f' id="{s["id"]}"' if s.get('id') else ''
            new=f'<section class="cp-sec {k}{" dark" if dark else ""}"{sid}><div class="cp-w">{body}</div></section>'
        s.replace_with(BS(new,'html.parser'))
    html=str(doc)
    if 'js/cmp.js' not in html: html=html.replace('</body>','<script src="js/cmp.js"></script>\n</body>')
    open(f'{ROOT}/{key}.html','w').write(html);print(key,'built')
for k in P: build(k)
