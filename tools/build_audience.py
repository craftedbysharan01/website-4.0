#!/usr/bin/env python3
"""Roles pages (5) and Why Revolte audience pages (startups, developers, security) on the Solutions (ps5) template.
Copy and section order come verbatim from src/<page>.html (imported from Partha's Roles and Why Revolte artifacts).
Shell (head, nav, footer, sprite, scripts) comes from solutions-quality-engineering.html. New components: css/aud.css (au-).
Don't hand-edit the generated pages."""
import re,json
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
PAGES={'roles-platform-engineers':'idp','roles-qa':'workflows','roles-sre':'harness','roles-architects':'context-studio','roles-data-engineers':'delivery-intelligence',
       'why-revolte-startups':'platform','why-revolte-developers':'workflows-and-agents','why-revolte-security':'governance'}
SHELL=open(ROOT+'/solutions-quality-engineering.html').read()
ARROW='<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg>'
PLUS='<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M5 12h14"></path> <path d="M12 5v14"></path></svg>'
CK='<svg aria-hidden="true" class="au-ck" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
NO='<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="m5.7 5.7 12.6 12.6"/></svg>'
def use(i): return f'<svg aria-hidden="true" class="i"><use href="#{i}"></use></svg>'
KW=[('approv','i-usercheck'),('owner','i-usercheck'),('lead','i-usercheck'),('quarantin','i-clock'),('audit','i-eye'),('removal','i-x'),('migrat','i-repeat'),('performance','i-gauge'),('accessib','i-eye'),
    ('record','i-doc'),('doc','i-doc'),('github','i-gh'),('jira','i-jira'),('cloud','i-server'),('infrastructure','i-layers'),('mcp','i-plug'),('tool','i-plug'),('context','i-layers'),('workflow','i-split'),
    ('visib','i-chart'),('cost','i-trend'),('saving','i-trend'),('credit','i-trend'),('quer','i-search'),('reconcil','i-check'),('sign','i-usercheck'),('soc','i-shield'),('secur','i-shield'),('scan','i-search'),
    ('code','i-code'),('cli','i-term'),('model','i-cpu'),('agent','i-bot'),('blueprint','i-layers'),('requirement','i-list'),('decision','i-doc'),('observ','i-chart'),('incident','i-alert'),('slack','i-bell'),
    ('verif','i-check'),('scope','i-box'),('question','i-alert'),('link','i-link'),('change','i-pr'),('connection','i-plug'),('rule','i-shield')]
def icon(t):
    t=t.lower()
    for k,i in KW:
        if k in t: return i
    return 'i-check'
def inner(e): return e.decode_contents().strip() if e else ''
def txt(e): return ' '.join(e.get_text(' ',strip=True).split()) if e else ''
def head(s,cls=''):
    eb=s.select_one('.pg-eb');h2=s.find('h2');ld=s.select_one('.pg-lede');ct=s.select_one('.a-ctas a')
    return ('<div class="ps-cx__head %s">'%cls+(f'<span class="ps-mono ps-eb">{inner(eb)}</span>' if eb else '')+f'<h2 class="ps-h2">{inner(h2)}</h2>'+(f'<p class="ps-cx__lede">{inner(ld)}</p>' if ld else '')
            +(f'<a class="ps-btn au-btn" href="{ct["href"]}">{txt(ct)} {ARROW}</a>' if ct else '')+'</div>')
def sec(body,dark=False,cls=''):
    return f'<section class="ps-cx au-sec{" ps-cx--d x-dark dark" if dark else ""}{" "+cls if cls else ""}"><div class="ps-w">{body}</div></section>'
def win(sf):
    """hero / inline product card -> dark window"""
    if sf is None: return ''
    if 'a-term' in sf.get('class',[]):
        return f'<div class="au-win au-term"><div class="au-win__bar"><span class="au-dots"><i></i><i></i><i></i></span><span class="au-win__t">Terminal</span></div>{sf.pre}</div>'
    hd=sf.select_one('.a-sfh,.a-prh');parts=hd.find_all(['span','b'],recursive=False)
    st=parts[1] if len(parts)>1 else None;stt=txt(st) if st else ''
    k=' is-ok' if (st is not None and ('a-ok' in st.get('class',[]) or stt.lower() in('complete','checks passing'))) else (' is-hold' if stt.lower() in('on hold',) else '')
    bar=f'<div class="au-win__bar"><span class="au-dots"><i></i><i></i><i></i></span><span class="au-win__t">{txt(parts[0])}</span>'+(f'<span class="au-win__s{k}">{stt}</span>' if stt else '')+'</div>'
    if sf.select_one('.a-tline'):
        li=''
        for x in sf.select('.a-tline li'):
            sp=x.find_all('span',recursive=False);ap=txt(sp[2]) if len(sp)>2 else ''
            li+=f'<li><time>{txt(sp[0])}</time><i></i><span>{inner(sp[1])}</span>'+(f'<em>{CK}{ap}</em>' if ap else '')+'</li>'
        body=f'<ol class="au-tl">{li}</ol>'
    elif sf.select('.a-blk'):
        body='<dl class="au-kv">'+''.join(f'<div><dt>{txt(b.select_one(".a-lab"))}</dt><dd>{inner(b.find_all("span")[-1])}</dd></div>' for b in sf.select('.a-blk'))+'</dl>'
    else:
        cells=''
        for d in sf.select('.a-ans > div'):
            lab=d.select_one('.a-lab');l=txt(lab);lab.extract();ps=[p.strip() for p in txt(d).split(' · ')]
            cells+=f'<div><span class="ps-mono">{l}</span><b>{ps[0]}</b>'+''.join(f'<p>{p}</p>' for p in ps[1:])+'</div>'
        body=f'<div class="au-cells">{cells}</div>'
    return f'<div class="au-win">{bar}{body}</div>'
def stat(sl):
    if sl is None: return ''
    src=sl.select_one('.a-src');s=txt(src) if src else ''
    if src: src.extract()
    b=sl.find('b');t=txt(sl)
    if not s:
        m=re.match(r'^(.*?\.)\s+([^.]+\.)$',t)
        if m and len(m.group(2))<80: t,s=m.group(1),m.group(2).rstrip('.')
    nums=re.findall(r'\d+%',t)[:3]
    ns=''.join(f'<div class="au-stat__n"><b>{n}</b>'+(f'<i style="--v:{int(n[:-1])}"></i>' if int(n[:-1])<=100 else '<i class="is-over"></i>')+'</div>' for n in nums)
    if not nums and b: ns=f'<div class="au-stat__n au-stat__n--w"><b>{txt(b)}</b><i style="--v:48"></i></div>'
    return f'<div class="au-stat{"" if ns else " au-stat--t"}{" au-stat--3" if len(nums)>2 else ""}">'+(f'<div class="au-stat__ns">{ns}</div>' if ns else '')+f'<div><p>{t}</p>'+(f'<cite>{s}</cite>' if s else '')+'</div></div>'
def plist(ul,dark):
    li=''
    for x in ul.find_all('li',recursive=False):
        b=x.find('b');sp=x.find('span')
        li+=f'<li><span class="au-ic">{use(icon(txt(b)+" "+txt(sp)[:40]))}</span><div><b>{inner(b)}</b><span>{inner(sp)}</span></div></li>'
    return f'<ul class="au-list">{li}</ul>'
def table3(t,hl=True):
    ths=[inner(x) for x in t.thead.find_all('th')];rows=''
    for tr in t.tbody.find_all('tr'):
        c=tr.find_all(['th','td']);rows+='<tr>'+''.join(f'<td{" class=\"a-y\"" if (hl and i==len(c)-1) else ""} data-l="{ths[i] if i else ""}">{(CKS if (hl and i==len(c)-1) else "")}{inner(x)}</td>' for i,x in enumerate(c))+'</tr>'
    return '<div class="a-scroll"><table class="a-ck a-stack au-tb"><thead><tr>'+''.join(f'<th>{h}</th>' for h in ths)+f'</tr></thead><tbody>{rows}</tbody></table></div>'
CKS='<span class="a-ok">✓</span> '
def build(slug,photo):
    raw=open(f'{ROOT}/src/{slug}.html').read()
    meta=dict(re.findall(r'^(title|description): (.*)$',raw,re.M))
    raw=raw.replace('{{AR}}','')
    raw=re.sub(r'\{\{Q\|(.*?)\|(.*?)\}\}',lambda m:f'<div class="q"><button aria-expanded="false" type="button">{m.group(1)}{PLUS}</button><div class="a" role="region"><p>{m.group(2)}</p></div></div>',raw)
    src=BS(raw,'html.parser');m=src.find('main');secs=m.find_all('section',recursive=False)
    TB=[0]
    PH=f'background-image:url(assets/img/tx-{photo}.jpg)';out=[];isrole=slug.startswith('roles')
    # ---------- hero
    h=secs[0];cr=h.select('.x-crumb > *');ct=h.select('.pg-ctas a')
    tr=''.join(f'<li>{CK}{t.strip()}</li>' for t in txt(h.select_one('.a-trustline')).split(' · '))
    crumb=f'<span>{txt(cr[0])}</span><span>/</span><span>{txt(cr[-1])}</span>'
    out.append(f'''<section class="ps-hero x-dark dark au-hero">
<div class="ps-w">
<div class="ps-hero__top"><nav aria-label="Breadcrumb" class="ps-crumb">{crumb}</nav><h1 class="ps-sr">{inner(h.select_one('.x-h1eb'))}</h1></div>
<div class="ps-hero__g">
<p class="ps-dh{' ps-dh--l' if len(txt(h.select_one('.x-dh1')))>46 else ''}">{inner(h.select_one('.x-dh1'))}</p>
<div class="ps-hero__r"><p class="ps-lede">{inner(h.select_one('.pg-lede'))}</p><div class="ps-ctas"><a class="ps-btn ps-btn--w" href="{ct[0]['href']}">{txt(ct[0])} {ARROW}</a><a class="ps-btn ps-btn--d" href="{ct[1]['href']}">{txt(ct[1])}</a></div></div>
</div>
</div>
<div class="ps-band ps-band--ui">
<div aria-hidden="true" class="x-ph" style="{PH}"></div>
<div class="ps-band__ui">{win(h.select_one('.a-sf,.a-term'))}<p class="au-illu">{txt(h.select_one('.a-illu'))}</p></div>
</div>
<ul class="au-trust">{tr}</ul>
</section>''')
    for s in secs[1:]:
        cls=s.get('class',[]);dark='dark' in cls
        if s.select_one('.a-ans2'):
            a=s.select_one('.a-ans2');out.append(f'<section class="ps-def x-dark dark"><div class="ps-w"><h2 class="ps-mono">{inner(a.h2)}</h2><p>{inner(a.p)}</p></div></section>')
        elif s.select_one('.a-press'):
            rows=''.join(f'<div><i>{i+1:02d}</i><h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></div>' for i,d in enumerate(s.select('.a-press > div')))
            out.append(sec(head(s)+f'<div class="au-rows">{rows}</div>'+stat(s.select_one('.a-statline')),True,'au-press'))
        elif s.select_one('.a-q3'):
            cols=''
            for d in s.select('.a-q3 > div'):
                n=txt(d.select_one('.a-n'));a,b=(n.split(' · ')+[''])[:2]
                cols+=f'<div><span class="au-q3__n"><i>{a}</i>{b}</span><h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p>'+(('<ul>'+''.join(f'<li>{CK}<span>{inner(li)}</span></li>' for li in d.select('li'))+'</ul>') if d.ul else '')+'</div>'
            out.append(sec(head(s)+f'<div class="au-q3">{cols}</div>'+stat(s.select_one('.a-statline')),True))
        elif s.select_one('.a-journey'):
            ds=s.select('.a-journey > div');n=len(ds);c=3 if n in(3,5,6) else 4
            kinds=['Trigger','Agent','Action','Approval','Condition','Action']
            nodes=''
            for i,d in enumerate(ds):
                t=txt(d.h3).lower();ap=('approv' in (t+' '+txt(d.p).lower()) or 'review' in t)
                ic='i-usercheck' if ap else ('i-zap' if i==0 else ('i-split' if 'halt' in t else ['i-bot','i-play','i-code','i-check'][i%4]))
                e=' is-end' if ((i+1)%c==0) else '';l=' is-last' if i==n-1 else ''
                nodes+=f'<li class="au-node{e}{l}{" is-ap" if ap else ""}"><header>{use(ic)}<span>Step {i+1:02d}</span></header><div><h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></div></li>'
            out.append(sec(head(s)+f'<div class="au-flow"><div aria-hidden="true" class="x-ph" style="{PH}"></div><ol class="au-canvas" style="--c:{c}">{nodes}</ol></div>',dark,'au-jr'))
        elif s.select_one('.a-solx'):
            tabs='';pan=''
            for i,d in enumerate(s.select('.a-s')):
                go=d.select_one('.a-go');hs=go['href'].split('#')[-1]
                tabs+=f'<button aria-selected="{"true" if i==0 else "false"}" role="tab">{txt(d.h3)}</button>'
                pan+=f'<div class="a-tp{" a-on" if i==0 else ""}" role="tabpanel"><div class="au-sol__l"><span class="ps-mono">{txt(d.select_one(".a-n"))}</span><h3>{inner(d.h3)}</h3><p>{inner(d.select_one(".a-why"))}</p><a class="ps-btn ps-btn--w" href="solutions-{hs}.html">{txt(go).replace(" →","")} {ARROW}</a></div><div class="au-sol__r">{table3(d.table,False)}</div></div>'
            out.append(sec(head(s)+f'<div class="a-tabset lv-set au-sol"><div aria-label="Solutions" class="a-tabs" role="tablist">{tabs}</div>{pan}</div>',True,'au-solx'))
        elif s.select_one('.a-bvx'):
            t=s.select_one('.a-bvx');n=len(t.thead.find_all('th'))
            if n==2:
                ths=[txt(x) for x in t.thead.find_all('th')]
                rows=''.join(f'<div><b>{inner(tr.th)}</b><i></i><p>{CK}<span>{inner(tr.td)}</span></p></div>' for tr in t.tbody.find_all('tr'))
                body=f'<div class="au-pairs"><div class="au-pairs__h"><span class="ps-mono">{ths[0]}</span><i></i><span class="ps-mono">{ths[1]}</span></div>{rows}</div>'
            else:
                body=table3(t);dark=TB[0]%2==1;TB[0]+=1
            out.append(sec(head(s)+body,dark))
        elif s.select_one('.a-two'):
            cs=''
            for i,d in enumerate(s.select('.a-two > div')):
                cs+=f'<div class="{"is-hl" if i else ""}"><span class="ps-mono">{txt(d.select_one(".a-th"))}</span><ol>'+''.join(f'<li><i>{j+1:02d}</i><span>{inner(li)}</span></li>' for j,li in enumerate(d.select('li')))+'</ol></div>'
            il=s.select_one('.a-illu')
            out.append(sec(head(s)+f'<div class="au-two">{cs}</div>'+(f'<p class="au-note">{txt(il)}</p>' if il else ''),dark))
        elif s.select_one('.a-nots'):
            out.append(sec(head(s)+'<div class="au-nots">'+''.join(f'<div>{NO}<h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></div>' for d in s.select('.a-nots > div'))+'</div>',True))
        elif s.select_one('.a-roles4'):
            cs=''.join(f'<div><span class="ps-mono">{txt(d.select_one(".a-q"))}</span><h3>{inner(d.h3)}</h3><ul>'+''.join(f'<li>{CK}<span>{inner(li)}</span></li>' for li in d.select('li'))+'</ul></div>' for d in s.select('.a-roles4 > div'))
            il=s.select_one('.a-illu')
            out.append(sec(head(s)+f'<div class="au-r4">{cs}</div>'+(f'<p class="au-note">{txt(il)}</p>' if il else ''),dark))
        elif s.select_one('.a-plans'):
            cs=''.join(f'<div class="{"is-hl" if "a-hl" in d.get("class",[]) else ""}"><h3>{inner(d.h3)}</h3><span class="ps-mono">{txt(d.select_one(".a-who"))}</span><p>{inner(d.find_all("p")[-1])}</p></div>' for d in s.select('.a-plans > div'))
            il=s.select_one('.a-illu')
            out.append(sec(head(s)+f'<div class="au-plans">{cs}</div>'+(f'<p class="au-note">{txt(il)}</p>' if il else '')+'<a class="ps-btn au-btn" href="pricing.html">See pricing '+ARROW+'</a>',dark))
        elif s.select_one('.a-wk'):
            ds=s.select('.a-wk > div')
            st=''.join(f'<div><span class="ps-mono">{txt(d.select_one(".a-t"))}</span><h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></div>' for d in ds)
            out.append(sec(head(s)+f'<div class="au-steps" style="--c:{len(ds)}">{st}</div>',dark))
        elif s.select_one('.a-split'):
            sp=s.select_one('.a-split');ul=sp.select_one('.a-plist');sf=sp.select_one('.a-sf');il=sp.select_one('.a-illu');tl=sp.select_one('.a-trustline')
            r=''
            if ul and not dark and not sf:
                rows=''.join(f'<li><span class="au-ic">{use(icon(txt(x.b)+" "+txt(x.span)[:40]))}</span><div><b>{inner(x.b)}</b><span>{inner(x.span)}</span></div>{CK}</li>' for x in ul.find_all('li',recursive=False))
                r=f'<div class="au-uic"><div aria-hidden="true" class="x-ph" style="{PH}"></div><div class="au-win"><div class="au-win__bar"><span class="au-dots"><i></i><i></i><i></i></span><span class="au-win__t">{txt(sp.select_one(".pg-eb"))}</span></div><ul class="au-list au-list--w">{rows}</ul></div></div>'
            elif ul: r=plist(ul,dark)
            if sf: r+=f'<div class="au-uic"><div aria-hidden="true" class="x-ph" style="{PH}"></div>{win(sf)}</div>'
            if tl: r+='<ul class="au-chips">'+''.join(f'<li>{t.strip()}</li>' for t in txt(tl).split(' · '))+'</ul>'
            if il: r+=f'<p class="au-note">{txt(il)}</p>'
            out.append(sec(f'<div class="au-split">{head(sp)}<div class="au-split__r">{r}</div></div>',dark))
        elif s.select_one('.a-siblings'):
            rows=''.join(f'<a href="{a["href"]}"><b>{(lambda t:t[0].upper()+t[1:])(txt(a.select_one(".a-lab")).replace("For ",""))}</b><span>{inner(a.h3)}</span>{ARROW}</a>' for a in s.select('.a-siblings a'))
            eb=s.select_one('.pg-eb')
            out.append(f'<section class="ps-under x-dark dark au-sib"><div class="ps-w">'+(f'<span class="ps-mono ps-eb">{inner(eb)}</span>' if eb else '')+f'<h2 class="ps-h2">{inner(s.h2)}</h2><div class="ps-rows">{rows}</div></div></section>')
        elif 'pg-faq' in cls:
            out.append(str(s))
        elif 'pg-close' in cls:
            a=s.select('.pg-ctas a')
            out.append(f'''<section class="ps-close x-dark dark"><div aria-hidden="true" class="x-ph" style="{PH}"></div><div class="ps-w">
<span class="ps-mono">Next step</span>
<div class="ps-close__g"><h2>{inner(s.h2)}</h2><div class="ps-ctas"><a class="ps-btn ps-btn--w" href="{a[0]['href']}">{txt(a[0])} {ARROW}</a><a class="ps-btn ps-btn--d" href="{a[1]['href']}">{txt(a[1])}</a></div></div>
</div></section>''')
        else: print('  UNHANDLED',slug,cls,txt(s.find('h2'))[:50])
    doc=BS(SHELL,'html.parser');main=doc.find('main')
    main['id']=m.get('id','p-aud');main['class']=['x-nn','pg','ax','ps5','aud']
    sprite=str(main.select_one('svg.rv-sprite') or '')
    main.clear();main.append(BS(sprite+'\n'+'\n'.join(out),'html.parser'))
    if not doc.find('link',href='css/aud.css'): doc.find('link',href='css/ps5.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/aud.css'))
    doc.title.string=meta.get('title','Revolte')
    d=doc.find('meta',attrs={'name':'description'})
    if d and meta.get('description'): d['content']=meta['description']
    for x in doc.find_all('script',type='application/ld+json'): x.decompose()
    ld=src.find('script',type='application/ld+json')
    html=str(doc)
    html=html.replace('</body>',(str(ld)+'\n' if ld else '')+"<script>(function(){var c=document.querySelectorAll('.au-stat,.au-steps,.au-canvas,.au-pairs');if(!('IntersectionObserver'in window)){[].forEach.call(c,function(x){x.classList.add('is-in')});return}[].forEach.call(c,function(x){var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){x.classList.add('is-in');io.disconnect()}},{threshold:.25});io.observe(x)})})();</script>\n</body>")
    from brands import brandify
    html=brandify(html)
    open(f'{ROOT}/{slug}.html','w').write(html);print(slug,len(out),'sections')
if __name__=='__main__':
    for p,ph in PAGES.items():
        if p not in ('why-revolte-startups','why-revolte-developers','why-revolte-security'): build(p,ph)  # own homepages: tools/build_startups.py, build_developers.py, build_security.py
