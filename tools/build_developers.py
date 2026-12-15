#!/usr/bin/env python3
"""why-revolte-developers.html (Why Revolte for developers) as its own homepage, same family as the approved Enterprise and
frozen Startups pages. Copy comes verbatim from src/why-revolte-developers.html. Backgrounds are Developers-only textures
from tools/make_dv_textures.py (assets/developers/bg). Components reuse aud.css / ent.css / st.css (main also carries .ast,
so the Startups table, trust row and window styles apply); page-only styles are in css/dv.css under .adv, prefix dv-.
Don't hand-edit the generated page, and don't run build_pages.py or build_audience.py for this slug."""
import re,json,os,sys
from bs4 import BeautifulSoup as BS
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from brands import seal, logo, brandify
from build_audience import ROOT,SHELL,ARROW,PLUS,CK,use,inner,txt,head,sec,plist
BG='assets/developers/bg/'
LG=json.load(open(os.path.join(ROOT,'src','dv-logos.json')))
DOTS='<span class="au-dots"><i></i><i></i><i></i></span>'
XS='<svg aria-hidden="true" class="dv-x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M7 7l10 10M17 7 7 17"/></svg>'
def bar(t,s=''): return f'<div class="au-win__bar">{DOTS}<span class="au-win__t">{t}</span>'+(f'<span class="au-win__s">{s}</span>' if s else '')+'</div>'
def frame(img,w,cls=''): return f'<div class="au-uic {cls}"><div aria-hidden="true" class="x-ph" style="background-image:url({BG}{img}.jpg)"></div>{w}</div>'
def lg(n,cls='dv-lg'): return f'<span class="{cls}" title="{n}">{LG[n]}</span>'
def ok(t): return f'<span class="ae-rule is-ok"><i></i>{t}</span>'
def shot(page):
    s=open(os.path.join(ROOT,page)).read();i0=s.index('<div class="x-shot');i1=s.index('<section',i0);x=s[i0:i1].rstrip()
    while x.count('</div>')>len(re.findall(r'<div\b',x)): x=x[:x.rindex('</div>')].rstrip()
    return x
def build():
    raw=open(ROOT+'/src/why-revolte-developers.html').read().replace('{{AR}}','')
    meta=dict(re.findall(r'^(title|description): (.*)$',raw,re.M))
    src=BS(raw,'html.parser');m=src.find('main');S=m.find_all('section',recursive=False);out=[]
    # 1 hero: title, copy, buttons, the trust line as chips; the CLI session as a terminal on its own texture
    h=S[0];ct=h.select('.pg-ctas a')
    tl=[x.strip() for x in txt(h.select_one('.a-trustline')).split('·')]
    def ti(t):
        if 'GitHub' in t: return lg('github-icon','dv-tlg')
        if 'retention' in t: return use('i-lock')
        if 'CLI' in t: return use('i-term')
        return use('i-check')
    trust=''.join(f'<li>{ti(t)}<span>{t}</span></li>' for t in tl)
    pre=h.select_one('.a-term pre');lines=[]
    for ln in pre.decode_contents().split('\n'):
        t=BS(ln,'html.parser');s_=txt(t)
        if not s_: continue
        k='cmd' if s_.startswith('$') else 'ok' if s_.startswith('✓') else 'pr' if s_.startswith('→') else 'd'
        if k=='cmd': body=f'<span class="p">$</span>{s_[1:].strip()}'
        elif k=='ok': body=f'<span class="g">✓</span>{s_[1:].strip()}'
        elif k=='pr': body=f'<span class="p">→</span><b>{s_[1:].strip()}</b>'
        else: body=f'<span class="m">›</span>{s_[1:].strip()}'
        lines.append(f'<li class="dv-t--{k}" style="--i:{len(lines)}">{body}</li>')
    term=f'<div class="au-win dv-term">{bar("revolte","payments-api")}<ol>{"".join(lines)}<li class="dv-cur" style="--i:{len(lines)}"><span class="p">$</span><i></i></li></ol></div>'
    out.append(f'''<section class="en-hero st-hero dv-hero x-dark dark" id="top">
<div class="ps-w st-hero__g">
<div class="st-hero__t"><h1 class="en-h1">{inner(h.select_one(".x-dh1")).replace('<span class="fs">.</span>','.')}</h1>
<p class="en-lede">{inner(h.select_one(".pg-lede"))}</p>
<div class="ps-ctas en-ctas"><a class="ps-btn ps-btn--w" href="#">{txt(ct[0])} {ARROW}</a><a class="ps-btn ps-btn--d" href="{ct[1].get("href","#")}">{txt(ct[1])}</a></div>
<ul class="st-trust dv-trust">{trust}</ul></div>
<div class="st-hero__v">{frame("term",term,"dv-termf")}</div>
</div></section>''')
    # 2 short answer: the site's word-fill statement
    s=S[1]
    out.append(f'<section class="ps-def x-dark dark st-def"><div class="ps-w"><h2 class="ps-mono">{inner(s.h2)}</h2><p>{inner(s.p)}</p></div></section>')
    # 3 what you can delegate: the site's master table (Startups style), an icon per workflow
    s=S[2];t=s.table;ths=[txt(x) for x in t.select('thead th')];TIC=['i-refresh','i-layers','i-shield','i-check','i-repeat','i-doc'];tr=''
    for k,r in enumerate(t.select('tbody tr')):
        c=r.find_all(['th','td'])
        tr+=(f'<tr><th scope="row"><span class="st-ti">{use(TIC[k])}</span>{inner(c[0])}</th><td data-l="{ths[1]}"><div class="st-c">{use("i-alert")}<span>{inner(c[1])}</span></div></td>'
             f'<td class="a-y" data-l="{ths[2]}"><div class="st-c">{CK}<span>{inner(c[2])}</span></div></td></tr>')
    tbl=f'<div class="a-scroll"><table class="st-tb dv-tb"><thead><tr>'+''.join(f'<th>{x}</th>' for x in ths)+f'</tr></thead><tbody>{tr}</tbody></table></div>'
    out.append(sec(head(s)+tbl,True,'dv-del'))
    # 4 inside a pull request: the five points left, the pull request itself right (sticky, like the Startups SOC 2 screen)
    s=S[3];sp=s.select_one('.a-split');pr=sp.select_one('.a-pr')
    prt=txt(pr.select_one('.a-prh b'));title,_,num=prt.rpartition(' · ')
    BIC={'Why':'i-doc','Verified':'i-check','Scope':'i-folder','Open question':'i-alert','Run record':'i-list'}
    blk=''
    for b in pr.select('.a-blk'):
        l=txt(b.select_one('.a-lab'));v=txt(b.find_all('span')[-1])
        blk+=f'<li class="{"is-q" if l=="Open question" else ""}"><span class="ic">{use(BIC.get(l,"i-check"))}</span><span class="k">{l}</span><span class="t">{v}</span></li>'
    w=(f'<div class="au-win dv-pr">{bar(num,"")}<div class="dv-pr__h">{lg("github-icon","dv-prg")}<div><b>{title}</b>'
       f'<span>{ok(txt(pr.select_one(".a-prh .a-st")))}</span></div></div><ul>{blk}</ul></div>')
    out.append(sec(f'<div class="au-split st-soc dv-prs"><div>{head(sp)}{plist(sp.select_one(".a-plist"),True)}</div><div class="au-split__r">{frame("pr",w)}</div></div>',True,'dv-prsec'))
    # 5 verification: three tiles, each with its proof drawn on its own texture, then the survey number
    s=S[4];q=s.select('.a-q3 > div');sl=s.select_one('.a-statline > div')
    VIS=[
      ('v1',f'<ul class="dv-vt"><li class="is-no"><span class="k">Before</span>{XS}<span class="b"><i></i></span></li><li class="is-ok"><span class="k">After</span>{CK}<span class="b"><i></i></span></li></ul>'),
      ('v2',f'<div class="dv-vs"><span class="k">{use("i-search")}Re-scan</span><span class="b"><i></i></span>{ok("Clean")}</div>'),
      ('v3',f'<div class="dv-vu"><code><span>Old</span><i></i><i></i><i></i></code><b>=</b><code><span>New</span><i></i><i></i><i></i></code></div>'),
    ]
    tiles=''
    for k,d in enumerate(q):
        img,v=VIS[k]
        tiles+=(f'<article class="dv-v"><div class="dv-v__v" style="background-image:url({BG}{img}.jpg)"><div class="dv-v__g">{v}</div></div>'
                f'<div class="dv-v__b"><span class="st-cv__q">{txt(d.select_one(".a-n"))}</span><h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></div></article>')
    sv=txt(sl.find('span'));src_=''
    mm=re.search(r'\.?\s*(Stack Overflow Developer Survey.*?)\.?$',sv)
    if mm: src_=mm.group(1);sv=sv[:mm.start()].strip()+'.'
    dots=''.join(f'<i{" class=on" if k<24 else ""}></i>' for k in range(50))
    stat=(f'<div class="dv-stat"><div class="dv-stat__l"><p class="dv-stat__t"><b>{txt(sl.b)}</b> <span>{sv}</span></p>'+(f'<span class="dv-stat__s">{lg("stackoverflow-icon","dv-tlg")}{src_}</span>' if src_ else '')+f'</div><div class="dv-stat__v" aria-hidden="true"><div class="dv-dots">{dots}</div></div></div>')
    out.append(sec(head(s)+f'<div class="dv-vs3">{tiles}</div>{stat}',True,'dv-ver'))
    # 6 how a run works: the site's timeline, six steps
    s=S[5];sp=s.select_one('.a-split');ph=sp.select('.a-journey > div');TLI=['i-play','i-folder','i-box','i-check','i-pr','i-refresh']
    ticks=''.join('<i class="b"></i>' if k%5==0 else '<i></i>' for k in range(31))
    labs=''.join(f'<span style="left:{k*100/6:.2f}%">{k+1:02d}</span>' for k in range(len(ph)))
    lis=''.join(f'<li class="ps-tl__c" style="--x:{k*9.6:.1f}%"><span aria-hidden="true" class="ps-tl__ic">{use(TLI[k])}</span><div class="ps-tl__m"><h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></div></li>' for k,d in enumerate(ph))
    out.append(sec(head(sp)+f'<div class="ps-tl en-ptl st-tl dv-tl"><div aria-hidden="true" class="ps-tl__ruler"><div class="ps-tl__ticks">{ticks}</div><div class="ps-tl__labs">{labs}</div></div><ol class="ps-tl__list">{lis}</ol></div>',True,'dv-run'))
    # 7 works with your setup: each tool with its real logo
    s=S[6];sp=s.select_one('.a-split');IL={'GitHub':['github-icon'],'Jira':['jira'],'CLI and web console':['bash-icon'],'MCP':['model-context-protocol-icon'],'Your coding assistant':['claude-icon','cursor-icon','github-copilot']}
    rows=''
    for x in sp.select('.a-plist > li'):
        b=txt(x.b);ls=IL.get(b,[])
        rows+=f'<li><span class="dv-int__l">{"".join(lg(n) for n in ls) if ls else use("i-plug")}</span><div><b>{inner(x.b)}</b><span>{inner(x.find("span"))}</span></div></li>'
    out.append(sec(f'<div class="dv-setup"><div class="dv-setup__h">{head(sp)}</div><div class="dv-setup__p"><div aria-hidden="true" class="x-ph" style="background-image:url({BG}setup.jpg)"></div><ul class="dv-int">{rows}</ul></div></div>',True,'dv-set'))
    # 8 what Revolte never does: six plain lines, a "never" mark on each
    s=S[7];nv=''
    for d in s.select('.a-nots > div'):
        nv+=f'<li><span class="dv-nv__i">{XS}</span><h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></li>'
    out.append(sec(head(s)+f'<ul class="dv-nv">{nv}</ul>',True,'dv-never'))
    # 9 customise: title left, description and button right, the real Workflow Studio screen, then the four parts as a row (v555, Partha)
    s=S[8];sp=s.select_one('.a-split');cta=sp.select_one('.a-ctas a')
    PIC={'Workflow Studio':'i-split','Saved Agents':'i-bot','Context Studio':'i-folder','Model per step':'i-cpu'}
    parts=''.join(f'<li><span class="au-ic">{use(PIC.get(txt(x.b),"i-check"))}</span><b>{inner(x.b)}</b><span>{inner(x.find("span"))}</span></li>' for x in sp.select('.a-plist > li'))
    hd2=(f'<div class="ps-cx__head en-dih"><div><span class="ps-mono ps-eb">{inner(sp.select_one(".pg-eb"))}</span><h2 class="ps-h2">{inner(sp.find("h2"))}</h2></div>'
         f'<div><p class="ps-cx__lede">{inner(sp.select_one(".pg-lede"))}</p>'+(f'<a class="ps-btn ps-btn--d dv-docs" href="{cta.get("href","#")}">{txt(cta)} {ARROW}</a>' if cta else '')+'</div></div>')
    out.append(sec(f'{hd2}<div class="en-dis dv-studio"><div aria-hidden="true" class="x-ph" style="background-image:url({BG}studio.jpg)"></div><div class="en-dis__in">{shot("workflows-and-agents.html")}</div></div><ul class="dv-parts">{parts}</ul>',True,'dv-cus'))
    # 10 quickstart (v556, Partha: make it about taking action): a get-started checklist, every step is a button you can press now
    s=S[9];docs=ct[1].get('href','#')
    QA=[('#','i-usercheck'),('integrations-github.html',None),('workflows.html','i-play'),(docs,'i-doc')];st=''
    for k,d in enumerate(s.select('.a-wk > div')):
        href,ic=QA[k];lab=txt(d.select_one('.a-t'));h3=txt(d.h3)
        btn=f'<a class="ps-btn {"ps-btn--w" if k==0 else "ps-btn--d"} dv-qa__b" href="{href}">{h3} {ARROW}</a>'
        st+=(f'<li class="{"is-next" if k==0 else ""}"><span class="dv-qa__n">{k+1}</span><div class="dv-qa__t"><span class="ps-mono">{lab}</span>'
             f'<h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></div>{btn}</li>')
    out.append(sec(f'<div class="dv-qs2"><div class="dv-qs2__h">{head(s)}</div><div class="dv-quick"><div aria-hidden="true" class="x-ph" style="background-image:url({BG}getstarted.jpg)"></div><ol class="dv-qa">{st}</ol></div></div>',True,'dv-qs'))
    # 11 FAQ
    s=S[10];qs=''
    for q_,a in re.findall(r'\{\{Q\|(.*?)\|(.*?)\}\}',str(s)):
        qs+=f'<div class="q"><button aria-expanded="false" type="button">{q_}{PLUS}</button><div class="a" role="region"><p>{a}</p></div></div>'
    out.append(f'<section class="faq pg-faq" id="faq"><div class="wrap g"><div class="l rv"><span class="mono">FAQ</span><h2>{inner(s.h2)}</h2></div><div class="pg-qs rv">{qs}</div></div></section>')
    # 12 rest of the team
    s=S[11];rows=''.join(f'<a href="{a["href"]}"><b>{(lambda t:t[0].upper()+t[1:])(txt(a.select_one(".a-lab")).replace("For ",""))}</b><span>{inner(a.h3)}</span>{ARROW}</a>' for a in s.select('.a-siblings a'))
    out.append(f'<section class="ps-under x-dark dark au-sib"><div class="ps-w"><span class="ps-mono ps-eb">{txt(s.select_one(".pg-eb"))}</span><h2 class="ps-h2">{inner(s.h2)}</h2><div class="ps-rows">{rows}</div></div></section>')
    # 13 close
    s=S[12];cc=s.select('.pg-ctas a')
    out.append(f'<section class="ps-close x-dark dark ae-demo en-close" id="start"><div aria-hidden="true" class="x-ph" style="background-image:url({BG}close.jpg)"></div><div class="ps-w"><div class="ps-close__g"><h2>{inner(s.h2).replace("<span class=\"fs\">.</span>",".")}</h2><div class="ps-ctas"><a class="ps-btn ps-btn--w" href="#">{txt(cc[0])} {ARROW}</a><a class="ps-btn ps-btn--d" href="{cc[1].get("href","#")}">{txt(cc[1])}</a></div></div></div></section>')
    doc=BS(SHELL,'html.parser');main=doc.find('main')
    main['id']='p-developers';main['class']=['x-nn','pg','ax','ps5','aud','aent','ast','adv']
    sprite=str(main.select_one('svg.rv-sprite') or '')
    main.clear();main.append(BS(sprite+'\n'+'\n'.join(out),'html.parser'))
    for prev,css in (('css/ps5.css','css/aud.css'),('css/aud.css','css/ent.css'),('css/ent.css','css/st.css'),('css/st.css','css/dv.css')):
        if not doc.find('link',href=css): doc.find('link',href=prev).insert_after(doc.new_tag('link',rel='stylesheet',href=css))
    doc.title.string=meta.get('title','Revolte')
    d=doc.find('meta',attrs={'name':'description'})
    if d and meta.get('description'): d['content']=meta['description']
    for x in doc.find_all('script',type='application/ld+json'): x.decompose()
    ld=src.find('script',type='application/ld+json')
    html=str(doc)
    html=re.sub(r'assets/img/tx-[a-z-]+\.jpg',BG+'term.jpg',html)  # no shared site photos here
    io="<script>(function(){var c=document.querySelectorAll('.ps-tl,.dv-vs3,.dv-term,.dv-nv,.dv-qa,.dv-stat');if(!('IntersectionObserver'in window)){[].forEach.call(c,function(x){x.classList.add('is-in')});return}[].forEach.call(c,function(x){var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){x.classList.add('is-in');io.disconnect()}},{threshold:.2});io.observe(x)})})();</script>"
    html=html.replace('</body>',(str(ld)+'\n' if ld else '')+'<script src="js/rv.js" defer></script>\n'+io+'\n</body>')
    html=re.sub(r'<p class="au-note">Illustrative[^<]*</p>','',html)
    html=brandify(html)
    open(ROOT+'/why-revolte-developers.html','w').write(html);print('why-revolte-developers',len(out),'sections')
if __name__=='__main__': build()
