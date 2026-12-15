#!/usr/bin/env python3
"""why-revolte-security.html (Why Revolte for security leaders) as its own homepage, in the Enterprise family (Partha, Dec 15:
"more like the enterprises", black hero, a shield in the centre with the Revolte mark, controls on both sides that fill it,
interactive). Copy comes verbatim from src/why-revolte-security.html. Backgrounds are Security-only textures from
tools/make_sec_textures.py (assets/security/bg). Components reuse aud.css / ent.css / st.css; page-only styles are in
css/sec.css under .asc, prefix sc-; the shield logic is js/sec.js.
Don't hand-edit the generated page, and don't run build_pages.py or build_audience.py for this slug."""
import re,os,sys,math
from bs4 import BeautifulSoup as BS
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from brands import seal, logo, brandify
from build_audience import ROOT,SHELL,ARROW,PLUS,CK,use,inner,txt,head,sec
BG='assets/security/bg/'
DOTS='<span class="au-dots"><i></i><i></i><i></i></span>'
def bar(t,s='',k=''): return f'<div class="au-win__bar">{DOTS}<span class="au-win__t">{t}</span>'+(f'<span class="au-win__s{k}">{s}</span>' if s else '')+'</div>'
def frame(img,w,cls=''): return f'<div class="au-uic en-gvf {cls}"><div aria-hidden="true" class="x-ph" style="background-image:url({BG}{img}.jpg)"></div><div class="en-gvf__in">{w}</div></div>'
def rule(k,t): return f'<span class="ae-rule is-{k}"><i></i>{t}</span>'
def mark():
    p=BS(open(ROOT+'/index.html').read(),'html.parser').select_one('#nav .logo svg path')
    return str(p)

# ---------------------------------------------------------------- hero shield
def _poly(segs,n=60):
    pts=[]
    for s in segs:
        if s[0]=='L':
            (x0,y0),(x1,y1)=s[1],s[2]
            pts+=[(x0+(x1-x0)*t/n,y0+(y1-y0)*t/n) for t in range(n+1)]
        else:
            p0,p1,p2,p3=s[1:]
            for t in range(n+1):
                u=t/n;a=(1-u)**3;b=3*(1-u)**2*u;c=3*(1-u)*u*u;d=u**3
                pts.append((a*p0[0]+b*p1[0]+c*p2[0]+d*p3[0],a*p0[1]+b*p1[1]+c*p2[1]+d*p3[1]))
    return pts
def _at(pts,f):
    L=[0]
    for a,b in zip(pts,pts[1:]): L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    t=f*L[-1]
    for i in range(1,len(L)):
        if L[i]>=t:
            a,b=pts[i-1],pts[i];u=(t-L[i-1])/((L[i]-L[i-1]) or 1)
            return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
    return pts[-1]
def shield(h):
    """Centre shield with the Revolte mark. Its rim is cut into one segment per control; each control is a button on the
    left (what the run is held to) or right (what Revolte is held to), wired to its own segment. Switching a control on
    lights its line and segment and raises the level inside the shield."""
    HALF=[('C',(0,-135),(40,-116),(80,-104),(114,-102)),('L',(114,-102),(114,6)),('C',(114,6),(114,80),(60,120),(0,142))]
    def d_half(sx): return f'M0 -135C{40*sx} -116 {80*sx} -104 {114*sx} -102V6C{114*sx} 80 {60*sx} 120 0 142'
    FULL='M0 -135C40 -116 80 -104 114 -102V6C114 80 60 120 0 142C-60 120 -114 80 -114 6V-102C-80 -104 -40 -116 0 -135Z'
    left=[('sandbox','i-box','Isolated sandbox','A new sandbox for every run, removed when it ends, with credentials scoped to the run.'),
          ('scope','i-lock','Scoped access','You choose the repositories, projects and accounts.'),
          ('gates','i-usercheck','Approval gates','Risky actions wait for a named approver.'),
          ('audit','i-list','Complete audit trail','Every agent action, tool call and approval recorded per run.')]
    tl=[x.strip() for x in txt(h.select_one('.a-trustline')).split('·')]
    RD={'SOC 2 Type 2':'Revolte is SOC 2 Type 2 certified, and the report is available under NDA.','GDPR':'Revolte is also GDPR compliant.',
        'Zero code retention':"Nothing from the run's checkout is kept after it ends.",'No training on customer code':'Customer code is never used to train any model.',
        'BYOC on AWS and Google Cloud':'With BYOC, agent sandboxes run in your AWS account or Google Cloud project, under your network controls and IAM.'}
    def ric(t):
        if t.startswith('SOC'): return seal('SOC 2')
        if t=='GDPR': return seal('GDPR')
        if 'BYOC' in t: return logo('AWS')+logo('Google Cloud')
        if 'training' in t: return use('i-cpu')
        return use('i-shield')
    right=[(f'r{i}',ric(t),t,RD.get(t,'')) for i,t in enumerate(tl)]
    W,H,K=1200,440,1.0;CX,CY=W/2,H/2;OY=2.5
    pts=_poly(HALF)
    def tgt(i,n,sx):
        x,y=_at(pts,(i+.5)/n);return (CX+sx*x*K,CY+(y-OY)*K)
    lys=[30,None,None,410];lex=[336,262,356,300]     # left pills: right-edge x (uneven on purpose, like Enterprise)
    rys=[46,None,None,330,396];rex=[852,930,872,944,846]
    def route(px,py,tx,ty,sx,vert):
        # from the pill (px,py) to the rim (tx,ty). vert: arrive from above or below; else arrive from the side.
        if vert:
            r=min(40,abs(ty-py)-2);dy=r if ty>py else -r
            return f'M{px:.1f} {py:.1f}H{tx-sx*r:.1f}Q{tx:.1f} {py:.1f} {tx:.1f} {py+dy:.1f}V{ty:.1f}'
        if abs(py-ty)<6: return f'M{px:.1f} {ty:.1f}H{tx:.1f}'
        bx=(px+tx)/2+sx*30;r=min(36,abs(ty-py)/2);dy=r if ty>py else -r
        return f'M{px:.1f} {py:.1f}H{bx-sx*r:.1f}Q{bx:.1f} {py:.1f} {bx:.1f} {py+dy:.1f}V{ty-dy:.1f}Q{bx:.1f} {ty:.1f} {bx+sx*r:.1f} {ty:.1f}H{tx:.1f}'
    lines=pulses=nodes=pills=segs=''
    for side,items,ys,ex,sx in (('l',left,lys,lex,-1),('r',right,rys,rex,1)):
        n=len(items)
        for i,(k,ic,lab,det) in enumerate(items):
            tx,ty=tgt(i,n,sx);vert=i in (0,n-1);py=ys[i] if ys[i] is not None else ty;px=ex[i]
            # sx is the side of the shield; lines travel from the pill towards the centre
            d=route(px-sx*10,py,tx,ty,-sx,vert)
            lines+=f'<path class="is-on" data-s="{k}" d="{d}"/>'
            pulses+=f'<path class="is-on" data-s="{k}" d="{d}" pathLength="100" style="--pd:{(i*1.3+(0 if sx<0 else .7))%6:.2f}s"/>'
            nodes+=f'<circle class="is-on" data-s="{k}" cx="{px-sx*10:.1f}" cy="{py:.1f}" r="3"/><circle class="is-on t" data-s="{k}" cx="{tx:.1f}" cy="{ty:.1f}" r="2.4"/>'
            icon=use(ic) if side=='l' else ic
            pos=(f'right:{(1-px/W)*100:.2f}%' if sx<0 else f'left:{px/W*100:.2f}%')+f';top:{py/H*100:.2f}%'
            pills+=(f'<button type="button" class="sc-pl sc-pl--{side} is-on" aria-pressed="true" data-k="{k}" data-d="{det}" style="{pos}">'
                    f'<span class="sc-pl__i">{icon}</span><b>{lab}</b><i class="sc-pl__s" aria-hidden="true">{CK}</i></button>')
            segs+=f'<path class="is-on" data-s="{k}" d="{d_half(sx)}" pathLength="{n}" stroke-dasharray=".8 {n}" stroke-dashoffset="{-(i+.1):.2f}"/>'
    total=len(left)+len(right)
    sw=260*K/W*100
    # v572 (Partha's reference): a raised shield in the Revolte tile material. Bevelled rim lit from the top, a recessed
    # groove, a dark plate with a fine hex mesh, and the Revolte mark built from dots.
    M=mark()
    sh=(f'<svg class="sc-shd" viewBox="-130 -150 260 305" aria-hidden="true" style="width:{sw:.2f}cqw">'
        '<defs>'
        '<linearGradient id="sc-rim" x1=".3" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#5c5c60"/><stop offset=".35" stop-color="#2c2c2f"/><stop offset="1" stop-color="#0f0f11"/></linearGradient>'
        '<linearGradient id="sc-grv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050506"/><stop offset=".7" stop-color="#1c1c1e"/><stop offset="1" stop-color="#303033"/></linearGradient>'
        '<radialGradient id="sc-pl" cx=".38" cy=".22" r=".85"><stop offset="0" stop-color="#2a2a2d"/><stop offset=".6" stop-color="#151517"/><stop offset="1" stop-color="#0c0c0d"/></radialGradient>'
        '<linearGradient id="sc-hi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset=".3" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        '<pattern id="sc-hex" width="7" height="12.124" patternUnits="userSpaceOnUse"><path d="M3.5 0 7 2.02v4.04L3.5 8.08 0 6.06V2.02ZM3.5 8.08V12.124M0 12.124" fill="none" stroke="#fff" stroke-opacity=".055" stroke-width=".6"/></pattern>'
        '<pattern id="sc-dot" width=".84" height="1.455" patternUnits="userSpaceOnUse"><circle cx=".21" cy=".364" r=".29" fill="#d9d9dc"/><circle cx=".63" cy="1.091" r=".29" fill="#d9d9dc"/></pattern>'
        f'<clipPath id="sc-clip"><path d="{FULL}" transform="scale(.8)"/></clipPath></defs>'
        f'<path class="sc-shd__b" d="{FULL}" fill="url(#sc-rim)"/>'
        f'<path class="sc-shd__g" d="{FULL}" transform="scale(.89)" fill="url(#sc-grv)"/>'
        f'<path class="sc-shd__p" d="{FULL}" transform="scale(.8)" fill="url(#sc-pl)"/>'
        f'<g clip-path="url(#sc-clip)"><rect x="-130" y="-150" width="260" height="305" fill="url(#sc-hex)"/><rect class="sc-shd__lv" x="-130" y="-150" width="260" height="305"/></g>'
        f'<path class="sc-shd__hi" d="{FULL}" stroke="url(#sc-hi)"/>'
        f'<g class="sc-shd__sg">{segs}</g>'
        f'<svg class="sc-shd__m" x="-40" y="-31" width="80" height="49.6" viewBox="1.4 2 27.4 17" fill="none"><g class="sc-mk0">{M}</g><g class="sc-mk1">{M}</g></svg>'
        f'</svg>')
    return (f'<div class="sc-sh" style="--n:{total};--t:{total}" role="group" aria-label="Controls on every Revolte run. Switch one off or on to see the shield change.">'
            f'<svg class="sc-sh__w" viewBox="0 0 {W} {H}" aria-hidden="true"><g class="sc-ln">{lines}</g><g class="sc-pu">{pulses}</g><g class="sc-nd">{nodes}</g></svg>'
            f'{sh}{pills}</div>'
            f'<p class="sc-sh__st" aria-live="polite"><span data-base=""></span></p>')

def build():
    raw=open(ROOT+'/src/why-revolte-security.html').read().replace('{{AR}}','')
    meta=dict(re.findall(r'^(title|description): (.*)$',raw,re.M))
    src=BS(raw,'html.parser');m=src.find('main');S=m.find_all('section',recursive=False);out=[]
    # 1 hero: solid black, title left, copy and buttons right (Enterprise layout), then the shield
    h=S[0];ct=h.select('.pg-ctas a')
    h1=inner(h.select_one('.x-dh1')).replace('<span class="fs">.</span>','.').replace('AI agents in','AI agents<br/>in',1).replace('engineering. ','engineering.<br/>',1)
    out.append(f'''<section class="en-hero sc-hero x-dark dark" id="top">
<div class="ps-w en-hero__c">
<h1 class="en-h1">{h1}</h1>
<p class="en-lede">{inner(h.select_one(".pg-lede"))}</p>
<div class="ps-ctas en-ctas"><a class="ps-btn ps-btn--w" href="#">{txt(ct[0])} {ARROW}</a><a class="ps-btn ps-btn--d" href="#">{txt(ct[1])}</a></div>
</div>
<div class="ps-w">{shield(h)}</div>
</section>''')
    # 2 short answer: the site's word-fill statement
    s=S[1]
    out.append(f'<section class="ps-def x-dark dark st-def"><div class="ps-w"><h2 class="ps-mono">{inner(s.h2)}</h2><p>{inner(s.p)}</p></div></section>')
    # 3 where / reach / do: Enterprise's sticky index, one product picture per question
    s=S[2];q=s.select('.a-q3 > div');sf=h.select_one('.a-sf');hd=sf.select('.a-sfh span')
    run=txt(hd[0]).split(' · ')[0]
    # where: the three places a sandbox can run, each with a per-run sandbox
    def place(lg,name,sub): return f'<li><span class="sc-wh__l">{lg}</span><b>{name}</b><span class="sc-wh__s"><i></i>{sub}</span></li>'
    MK=f'<svg aria-hidden="true" viewBox="1.4 2 27.4 17" fill="none" class="sc-mk">{mark()}</svg>'
    where=(f'<div class="au-win sc-wh">{bar("Sandboxes",run)}<ul>'
           +place(MK,'Revolte Cloud','Sandbox per run')+place(logo('AWS')+logo('Google Cloud'),'Your AWS or Google Cloud account','Sandbox per run')+place(use('i-term'),'Locally','Sandbox per run')
           +f'</ul><p class="sc-wh__f">{use("i-x")}<span>No long-lived agent hosts to track down</span></p></div>')
    # reach: the connections of that run, from the audit trail in the source
    reach=(f'<div class="au-win ae-pol sc-rc">{bar("Connections",run)}<div class="ae-pol__h"><span>Scope</span></div><ol>'
           f'<li><span class="sc-rc__n">{logo("GitHub")}GitHub · 6 repositories</span>{rule("ok","Read")}{rule("ok","Branch write")}</li>'
           f'<li><span class="sc-rc__n">{logo("Jira")}Jira</span>{rule("ok","Comment")}</li>'
           f'<li><span class="sc-rc__n">{use("i-server")}Production</span>{rule("no","No access")}</li></ol></div>')
    # do: the run's audit trail (the source's hero window)
    log=''
    for li in sf.select('.a-tline li'):
        sp=li.find_all('span');ap=li.select_one('.a-ap')
        log+=f'<li><time>{txt(sp[0])}</time><i></i><span>{txt(sp[1])}</span>'+(f'<em class="sc-ap">{CK}{txt(ap)}</em>' if ap else '')+'</li>'
    do=f'<div class="au-win sc-do">{bar(txt(hd[0]),txt(hd[1])," is-ok")}<ol class="au-tl">{log}</ol></div>'
    VIS=[('where',where),('reach',reach),('do',do)];nav=pan=''
    for i,d in enumerate(q):
        num,name=[x.strip() for x in txt(d.select_one('.a-n')).split('·')]
        nav+=f'<li><a href="#gv-{i}"><i class="ps-mono">{num}</i>{name}</a></li>'
        chips=''.join(f'<li>{CK}<span>{inner(li)}</span></li>' for li in d.select('ul li'))
        img,v=VIS[i]
        pan+=(f'<div class="en-gp sc-gp" id="gv-{i}"><span class="ps-mono">{num} · {name}</span><div class="sc-gp__t"><h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></div>'
              f'{frame(img,v)}<ul class="sc-ck">{chips}</ul></div>')
    sl=s.select_one('.a-statline > div');sv=txt(sl.find('span'));so=''
    mm=re.search(r'\s*(Okta, .*?)\.?$',sv)
    if mm: so=mm.group(1);sv=sv[:mm.start()].strip()
    stat=(f'<div class="sc-stat"><p><b>{txt(sl.b)}</b> <span>{sv}</span></p>'+(f'<span class="sc-stat__s">{logo("Okta")}<span>{so}</span></span>' if so else '')+'</div>')
    out.append(f'<section class="ps-cx au-sec ps-cx--d x-dark dark en-gov sc-gov"><div class="ps-w">{head(s)}'
               f'<div class="en-gx"><nav aria-label="Where, reach and do"><ol>{nav}</ol></nav><div class="en-gps">{pan}</div></div>{stat}</div></section>')
    # 4 risks and controls: the site's master table, the risk on the left, the control that answers it on the right
    s=S[3];t=s.table;ths=[txt(x) for x in t.select('thead th')];tr=''
    RIC=['i-lock','i-pr','i-alert','i-code','i-clock','i-server','i-search']
    for k,r in enumerate(t.select('tbody tr')):
        c=r.find_all(['th','td'])
        tr+=(f'<tr><th scope="row"><span class="st-ti">{use(RIC[k%len(RIC)])}</span>{inner(c[0])}</th>'
             f'<td class="a-y" data-l="{ths[1]}"><div class="st-c">{CK}<span>{inner(c[1])}</span></div></td></tr>')
    tbl=f'<div class="a-scroll"><table class="st-tb sc-tb sc-tb--2"><thead><tr>'+''.join(f'<th>{x}</th>' for x in ths)+f'</tr></thead><tbody>{tr}</tbody></table></div>'
    out.append(sec(head(s)+tbl,True,'sc-risk'))
    # 5 the code's journey: one band, four stops with the real marks, the checkout travelling through and gone at the end
    s=S[4];sp=s.select_one('.a-split');st=sp.select('.a-journey > div')
    JIC=[use('i-box'),logo('Claude'),logo('GitHub'),use('i-x')]
    JT=['Sandbox','Claude models','Pull request','Removed']
    stops=''.join(f'<li class="{"is-end" if k==len(st)-1 else ""}"><span class="sc-jr__n">{JIC[k]}</span><span class="ps-mono">{k+1:02d}</span></li>' for k in range(len(st)))
    cols=''.join(f'<li><h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></li>' for d in st)
    band=(f'<div class="sc-jr"><div class="sc-jr__v"><div aria-hidden="true" class="x-ph" style="background-image:url({BG}journey.jpg)"></div>'
          f'<ol class="sc-jr__s" aria-hidden="true">{stops}</ol></div><ol class="sc-jr__c">{cols}</ol></div>')
    hd5=(f'<div class="ps-cx__head en-dih"><div><span class="ps-mono ps-eb">{inner(sp.select_one(".pg-eb"))}</span><h2 class="ps-h2">{inner(sp.find("h2"))}</h2></div>'
         f'<div><p class="ps-cx__lede">{inner(sp.select_one(".pg-lede"))}</p></div></div>')
    out.append(sec(hd5+band,False,'sc-jrs'))
    # 6 controls and evidence: master table, three columns
    s=S[5];t=s.table;ths=[txt(x) for x in t.select('thead th')];tr=''
    CIC=['i-lock','i-pr','i-usercheck','i-list','i-shield','i-link']
    for k,r in enumerate(t.select('tbody tr')):
        c=r.find_all(['th','td'])
        tr+=(f'<tr><th scope="row"><span class="st-ti">{use(CIC[k%len(CIC)])}</span>{inner(c[0])}</th><td data-l="{ths[1]}"><div class="st-c"><span>{inner(c[1])}</span></div></td>'
             f'<td class="a-y" data-l="{ths[2]}"><div class="st-c">{use("i-doc")}<span>{inner(c[2])}</span></div></td></tr>')
    tbl=f'<div class="a-scroll"><table class="st-tb sc-tb"><thead><tr>'+''.join(f'<th>{x}</th>' for x in ths)+f'</tr></thead><tbody>{tr}</tbody></table></div>'
    out.append(sec(head(s)+tbl,True,'sc-ctl'))
    # 7 security workflows: six cards. The way each one closes is the picture; what it does sits below.
    s=S[6];t=s.table;ths=[txt(x) for x in t.select('thead th')];cards=''
    WIC=['i-shield','i-search','i-alert','i-list','i-doc','i-check']
    for k,r in enumerate(t.select('tbody tr')):
        c=r.find_all(['th','td'])
        cards+=(f'<article class="sc-wf"><div class="sc-wf__v" style="background-image:url({BG}wf{k+1}.jpg)"><div class="sc-wf__g"><span class="ps-mono">{ths[2]}</span>'
                f'<p>{CK}<span>{inner(c[2])}</span></p></div></div><div class="sc-wf__b"><span class="au-ic">{use(WIC[k%len(WIC)])}</span><h3>{inner(c[0])}</h3><p>{inner(c[1])}</p></div></article>')
    out.append(sec(head(s)+f'<div class="sc-wfs">{cards}</div>',False,'sc-wfsec'))
    # 8 adopt at your pace: the site's timeline, four steps
    s=S[7];sp=s.select_one('.a-split');ph=sp.select('.a-journey > div');TLI=['i-eye','i-pr','i-server','i-layers']
    ticks=''.join('<i class="b"></i>' if k%5==0 else '<i></i>' for k in range(21))
    labs=''.join(f'<span style="left:{k*100/len(ph):.2f}%">{k+1:02d}</span>' for k in range(len(ph)))
    lis=''.join(f'<li class="ps-tl__c" style="--x:{k*16:.1f}%"><span aria-hidden="true" class="ps-tl__ic">{use(TLI[k])}</span><div class="ps-tl__m"><h3>{txt(d.h3)}</h3><p>{txt(d.p)}</p></div></li>' for k,d in enumerate(ph))
    out.append(sec(head(sp)+f'<div class="ps-tl en-ptl st-tl sc-tl"><div aria-hidden="true" class="ps-tl__ruler"><div class="ps-tl__ticks">{ticks}</div><div class="ps-tl__labs">{labs}</div></div><ol class="ps-tl__list">{lis}</ol></div>',True,'sc-adopt'))
    # 9 FAQ
    s=S[8];qs=''
    for q_,a in re.findall(r'\{\{Q\|(.*?)\|(.*?)\}\}',str(s)):
        qs+=f'<div class="q"><button aria-expanded="false" type="button">{q_}{PLUS}</button><div class="a" role="region"><p>{a}</p></div></div>'
    out.append(f'<section class="faq pg-faq" id="faq"><div class="wrap g"><div class="l rv"><span class="mono">FAQ</span><h2>{inner(s.h2)}</h2></div><div class="pg-qs rv">{qs}</div></div></section>')
    # 10 rest of the team
    s=S[9];rows=''.join(f'<a href="{a["href"]}"><b>{(lambda t:t[0].upper()+t[1:])(txt(a.select_one(".a-lab")).replace("For ",""))}</b><span>{inner(a.h3)}</span>{ARROW}</a>' for a in s.select('.a-siblings a'))
    out.append(f'<section class="ps-under x-dark dark au-sib"><div class="ps-w"><span class="ps-mono ps-eb">{txt(s.select_one(".pg-eb"))}</span><h2 class="ps-h2">{inner(s.h2)}</h2><div class="ps-rows">{rows}</div></div></section>')
    # 11 close
    s=S[10];cc=s.select('.pg-ctas a')
    out.append(f'<section class="ps-close x-dark dark ae-demo en-close" id="start"><div aria-hidden="true" class="x-ph" style="background-image:url({BG}close.jpg)"></div><div class="ps-w"><div class="ps-close__g"><h2>{inner(s.h2).replace("<span class=\"fs\">.</span>",".")}</h2><div class="ps-ctas"><a class="ps-btn ps-btn--w" href="#">{txt(cc[0])} {ARROW}</a><a class="ps-btn ps-btn--d" href="#">{txt(cc[1])}</a></div></div></div></section>')
    doc=BS(SHELL,'html.parser');main=doc.find('main')
    main['id']='p-security';main['class']=['x-nn','pg','ax','ps5','aud','aent','ast','asc']
    sprite=str(main.select_one('svg.rv-sprite') or '')
    main.clear();main.append(BS(sprite+'\n'+'\n'.join(out),'html.parser'))
    for prev,css in (('css/ps5.css','css/aud.css'),('css/aud.css','css/ent.css'),('css/ent.css','css/st.css'),('css/st.css','css/sec.css')):
        if not doc.find('link',href=css): doc.find('link',href=prev).insert_after(doc.new_tag('link',rel='stylesheet',href=css))
    doc.title.string=meta.get('title','Revolte')
    d=doc.find('meta',attrs={'name':'description'})
    if d and meta.get('description'): d['content']=meta['description']
    for x in doc.find_all('script',type='application/ld+json'): x.decompose()
    ld=src.find('script',type='application/ld+json')
    html=str(doc)
    html=re.sub(r'assets/img/tx-[a-z-]+\.jpg',BG+'close.jpg',html)  # no shared site photos here
    io="<script>(function(){var c=document.querySelectorAll('.ps-tl,.sc-jr,.sc-wfs,.sc-stat');if(!('IntersectionObserver'in window)){[].forEach.call(c,function(x){x.classList.add('is-in')});return}[].forEach.call(c,function(x){var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){x.classList.add('is-in');io.disconnect()}},{threshold:.2});io.observe(x)})})();</script>"
    html=html.replace('</body>',(str(ld)+'\n' if ld else '')+'<script src="js/rv.js" defer></script>\n<script src="js/ent.js" defer></script>\n<script src="js/sec.js" defer></script>\n'+io+'\n</body>')
    html=brandify(html)
    open(ROOT+'/why-revolte-security.html','w').write(html);print('why-revolte-security',len(out),'sections')
if __name__=='__main__': build()
