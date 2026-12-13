#!/usr/bin/env python3
"""why-revolte-startups.html (Why Revolte for startups) as its own homepage, same family as the approved Enterprise page
(tools/build_enterprise.py). Copy comes verbatim from src/why-revolte-startups.html. Backgrounds are Startups-only
textures from tools/make_st_textures.py (assets/startups/bg). Components reuse aud.css / ent.css; page-only styles are in
css/st.css under .ast. Don't hand-edit the generated page, and don't run build_pages.py or build_audience.py for this slug."""
import re,json,os,sys
from bs4 import BeautifulSoup as BS
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from brands import seal, logo, brandify
from build_audience import ROOT,SHELL,ARROW,PLUS,CK,use,inner,txt,head,sec,plist
BG='assets/startups/bg/'
LG=json.load(open(os.path.join(ROOT,'src','st-logos.json')))
DOTS='<span class="au-dots"><i></i><i></i><i></i></span>'
def bar(t,s='',k=''): return f'<div class="au-win__bar">{DOTS}<span class="au-win__t">{t}</span>'+(f'<span class="au-win__s{k}">{s}</span>' if s else '')+'</div>'
def frame(img,w,cls=''): return f'<div class="au-uic {cls}"><div aria-hidden="true" class="x-ph" style="background-image:url({BG}{img}.jpg)"></div>{w}</div>'
def lg(n): return f'<span class="st-lg" title="{n}">{LG[n]}</span>'
def ok(t): return f'<span class="ae-rule is-ok"><i></i>{t}</span>'
CUSTS=['Lucid','Swimlab','HR Opal','Carbon One']   # Fieldpro has no logo yet (flagged), so it stays text
def build():
    raw=open(ROOT+'/src/why-revolte-startups.html').read().replace('{{AR}}','')
    meta=dict(re.findall(r'^(title|description): (.*)$',raw,re.M))
    src=BS(raw,'html.parser');m=src.find('main');S=m.find_all('section',recursive=False);out=[]
    # 1 hero: title, copy, buttons and the trust line as chips; the "This week" screen on its own texture
    h=S[0];ct=h.select('.pg-ctas a')
    tl=['Free plan','From $20/user/month','SOC 2 Type 2','Code never retained']  # v543 (Partha): shortened from the trust line so all four fit on one line
    TI=[use('i-check'),use('i-check'),None,use('i-lock')]
    trust=''.join(f'<li>{seal(t) if t.startswith("SOC 2") else TI[k]}<span>{t}</span></li>' for k,t in enumerate(tl))
    sf=h.select_one('.a-sf');hd=sf.select('.a-sfh span')
    IC={'Flaky tests':'i-refresh','Security':'i-shield','Upgrades':'i-layers','Release':'i-rocket','For review':'i-pr'}
    rows=''
    for d in sf.select('.a-sfb > div'):
        l=txt(d.select_one('.a-lab'));d.select_one('.a-lab').extract();v=txt(d);a,_,b=v.partition(' · ')
        st=f'<span class="rv-btn pri">Review</span>' if l=='For review' else ok('Done')
        rows+=f'<li class="{"is-rev" if l=="For review" else ""}"><span class="ic">{use(IC.get(l,"i-check"))}</span><span class="k">{l}</span><span class="t"><b>{a}</b>{f"<small>{b}</small>" if b else ""}</span><span class="st">{st}</span></li>'
    week=(f'<div class="au-win st-week">{bar(txt(hd[0]),txt(hd[1]))}<ul>{rows}</ul></div>')
    out.append(f'''<section class="en-hero st-hero x-dark dark" id="top">
<div class="ps-w st-hero__g">
<div class="st-hero__t"><h1 class="en-h1">{inner(h.select_one(".x-dh1")).replace('<span class="fs">.</span>','.')}</h1>
<p class="en-lede">{inner(h.select_one(".pg-lede"))}</p>
<div class="ps-ctas en-ctas"><a class="ps-btn ps-btn--w" href="#">{txt(ct[0])} {ARROW}</a><a class="ps-btn ps-btn--d" href="#st-roles">{txt(ct[1])}</a></div>
<ul class="st-trust">{trust}</ul></div>
<div class="st-hero__v">{frame("week",week,"st-weekf")}</div>
</div>
<div class="en-logos st-logos"><div class="en-mq"><ul>{"".join(f"<li>{logo(n,'cust')}</li>" for n in CUSTS*2)}</ul><ul aria-hidden="true">{"".join(f"<li>{logo(n,'cust')}</li>" for n in CUSTS*2)}</ul></div></div>
</section>''')
    # 2 short answer: the site's word-fill statement
    s=S[1]
    out.append(f'<section class="ps-def x-dark dark st-def"><div class="ps-w"><h2 class="ps-mono">{inner(s.h2)}</h2><p>{inner(s.p)}</p></div></section>')
    # 3 what Revolte covers: four cards, a texture with the tools that work usually lives in, then the three workflows
    s=S[2];CV=[('qa',['playwright','jest']),('sre',['pagerduty','datadog']),('sec',['snyk','dependabot']),('plat',['nodejs-icon','github-actions'])]
    cards=''
    for k,d in enumerate(s.select('.a-roles4 > div')):
        img,ls=CV[k]
        li=''.join(f'<li>{CK}<span>{inner(x)}</span></li>' for x in d.select('li'))
        cards+=(f'<article class="st-cv"><div class="st-cv__v" style="background-image:url({BG}{img}.jpg)"><span class="st-cv__lg">{"".join(lg(n) for n in ls)}</span>'
                f'<span class="st-cv__q">{txt(d.select_one(".a-q"))}</span></div><div class="st-cv__b"><h3>{inner(d.h3)}</h3><ul>{li}</ul></div></article>')
    out.append(f'<section class="ps-cx au-sec ps-cx--d x-dark dark st-cov" id="st-roles"><div class="ps-w">{head(s)}<div class="st-cvs">{cards}</div><p class="ae-line ae-line--d"><span>{txt(s.select_one(".a-illu"))}</span></p></div></section>')
    # 4 where the time goes: the site's master table, with an icon per task
    s=S[3];t=s.table;ths=[txt(x) for x in t.select('thead th')];TIC=['i-layers','i-refresh','i-shield','i-alert','i-doc'];tr=''
    XS='<svg aria-hidden="true" class="st-x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M7 7l10 10M17 7 7 17"/></svg>'
    for k,r in enumerate(t.select('tbody tr')):
        c=r.find_all(['th','td'])
        tr+=(f'<tr><th scope="row"><span class="st-ti">{use(TIC[k])}</span>{inner(c[0])}</th><td data-l="{ths[1]}"><div class="st-c">{XS}<span>{inner(c[1])}</span></div></td>'
             f'<td class="a-y" data-l="{ths[2]}"><div class="st-c">{CK}<span>{inner(c[2])}</span></div></td></tr>')
    tbl=f'<div class="a-scroll"><table class="st-tb"><thead><tr>'+''.join(f'<th>{x}</th>' for x in ths)+f'</tr></thead><tbody>{tr}</tbody></table></div>'
    out.append(sec(head(s)+tbl,True,'st-time'))
    # 5 getting started: the site's timeline (Solutions Modernisation .ps-tl), four steps
    s=S[4];ph=s.select('.a-wk > div');TLI=['i-usercheck','i-plug','i-play','i-layers']
    ticks=''.join('<i class="b"></i>' if k%4==0 else '<i></i>' for k in range(33))
    labs=''.join(f'<span style="left:{k*25}%">{txt(d.select_one(".a-t"))}</span>' for k,d in enumerate(ph))
    lis=''.join(f'<li class="ps-tl__c" style="--x:{k*16}%"><span aria-hidden="true" class="ps-tl__ic">{use(TLI[k])}</span><div class="ps-tl__m"><h3>{inner(d.h3)}</h3><p>{inner(d.p)}</p></div></li>' for k,d in enumerate(ph))
    out.append(sec(head(s)+f'<div class="ps-tl en-ptl st-tl"><div aria-hidden="true" class="ps-tl__ruler"><div class="ps-tl__ticks">{ticks}</div><div class="ps-tl__labs">{labs}</div></div><ol class="ps-tl__list">{lis}</ol></div>',True,'st-start'))
    # 6 selling to larger customers: points left, an evidence pack screen with the two seals right
    s=S[5];sp=s.select_one('.a-split')
    EV=[('i-usercheck','Approvals'),('i-term','Tests'),('i-search','Scans'),('i-branch','Changes')]
    ev=''.join(f'<li><span class="ic">{use(ic)}</span><span class="k">{n}</span><span class="st">{ok("Collected")}</span></li>' for ic,n in EV)
    ev+=f'<li class="is-gap"><span class="ic">{use("i-alert")}</span><span class="k">Gaps</span><span class="st"><span class="ae-rule is-ap"><i></i>Listed</span></span></li>'
    w=(f'<div class="au-win st-ev">{bar("SOC 2 evidence","Control set · period")}<div class="st-ev__s">{seal("SOC 2 Type 2")}{seal("GDPR")}</div><ul>{ev}</ul></div>')
    out.append(sec(f'<div class="au-split st-soc"><div>{head(sp)}{plist(sp.select_one(".a-plist"),True)}</div><div class="au-split__r">{frame("soc",w)}</div></div>',True,'st-socs'))
    # 7 customers: the Lucid story card, then everyone else as logos
    s=S[6];sp=s.select_one('.a-split');sf=sp.select_one('.a-sf');sh=sf.select('.a-sfh span')
    kv=''
    for d in sf.select('.a-sfb > div'):
        l=txt(d.select_one('.a-lab'));d.select_one('.a-lab').extract();kv+=f'<div><dt>{use({"Goal":"i-trend","Workflows":"i-split","Control":"i-usercheck"}.get(l,"i-check"))}{l}</dt><dd>{txt(d)}</dd></div>'
    also=sp.select_one('.a-trustline');names=[x.strip() for x in txt(also.b).split(',')]
    pre=txt(also).split(names[0])[0].strip();post=txt(also).split(names[-1])[-1].strip()
    row=''.join(f'<li>{logo(n,"cust")}</li>' if n!='Fieldpro' else f'<li class="st-tx">{n}</li>' for n in names)
    story=(f'<article class="st-story"><div class="st-story__v" style="background-image:url({BG}story.jpg)">{logo("Lucid","cust")}<span class="ps-mono">{txt(sh[1])}</span></div>'
           f'<div class="st-story__b"><p>{inner(sp.select_one(".pg-lede"))}</p><dl>{kv}</dl></div></article>')
    hh=f'<div class="ps-cx__head"><span class="ps-mono ps-eb">{txt(sp.select_one(".pg-eb"))}</span><h2 class="ps-h2">{inner(sp.h2)}</h2></div>'
    out.append(sec(hh+story+f'<div class="st-also"><span class="ps-mono">{pre}</span><ul>{row}</ul><span class="st-also__m">{post}</span></div>',True,'st-cust'))
    # 8 pricing (v549, Partha): simple pricing cards with the numbers from the Pricing page (pricing.html), not the full detail
    s=S[7]
    pz=BS(open(ROOT+'/pricing.html').read(),'html.parser');pl=''
    for k,c in enumerate(pz.select('.pz-cards .pz-card')):
        nm=txt(c.h3);pr=c.select_one('.pz-price');b_=pr.b;sm=pr.small
        num=txt(b_).replace('$','');cur='<sup>$</sup>' if b_.sup else ''
        lim={txt(d.dt):txt(d.dd) for d in c.select('.pz-lim > div')}
        sh=[txt(x) for x in c.select('.pz-sh li')]
        hl=(nm=='Starter')
        rows=''.join(f'<li><span>{t}</span><b>{lim[t]}</b></li>' for t in ('Credits','Projects','Cloud') if t in lim)
        pl+=(f'<div class="st-pl{" is-hl" if hl else ""}">'+(f'<div aria-hidden="true" class="x-ph" style="background-image:url({BG}plan.jpg)"></div>' if hl else '')
             +f'<h3>{nm}</h3><p class="st-pl__tag">{txt(c.select_one(".pz-tag"))}</p>'
             +f'<div class="st-pl__p"><b>{cur}{num}</b>{f"<small>{txt(sm)}</small>" if sm else ""}</div>'
             +(f'<p class="st-pl__n">{sh[1] if nm in ("Starter","Growth") else sh[0]}</p>' if sh else '')
             +f'<ul>{rows}</ul><a class="ps-btn {"ps-btn--w" if hl else "ps-btn--d"}" href="{"#demo" if nm=="Enterprise" else "#"}">{txt(c.select_one(".pz-btn"))} {ARROW}</a></div>')
    out.append(sec(head(s)+f'<div class="st-pls">{pl}</div><div class="st-plc"><a class="st-plk" href="pricing.html">Compare every plan {ARROW}</a></div>',True,'st-price'))
    # 9 FAQ
    s=S[8];qs=''
    for q,a in re.findall(r'\{\{Q\|(.*?)\|(.*?)\}\}',str(s)):
        qs+=f'<div class="q"><button aria-expanded="false" type="button">{q}{PLUS}</button><div class="a" role="region"><p>{a}</p></div></div>'
    out.append(f'<section class="faq pg-faq" id="faq"><div class="wrap g"><div class="l rv"><span class="mono">FAQ</span><h2>{inner(s.h2)}</h2></div><div class="pg-qs rv">{qs}</div></div></section>')
    # 10 rest of the team
    s=S[9];rows=''.join(f'<a href="{a["href"]}"><b>{(lambda t:t[0].upper()+t[1:])(txt(a.select_one(".a-lab")).replace("For ",""))}</b><span>{inner(a.h3)}</span>{ARROW}</a>' for a in s.select('.a-siblings a'))
    out.append(f'<section class="ps-under x-dark dark au-sib"><div class="ps-w"><span class="ps-mono ps-eb">{txt(s.select_one(".pg-eb"))}</span><h2 class="ps-h2">{inner(s.h2)}</h2><div class="ps-rows">{rows}</div></div></section>')
    # 11 close
    s=S[10];cc=s.select('.pg-ctas a')
    out.append(f'<section class="ps-close x-dark dark ae-demo en-close" id="start"><div aria-hidden="true" class="x-ph" style="background-image:url({BG}close.jpg)"></div><div class="ps-w"><div class="ps-close__g"><h2>{inner(s.h2).replace("<span class=\"fs\">.</span>",".")}</h2><div class="ps-ctas"><a class="ps-btn ps-btn--w" href="#">{txt(cc[0])} {ARROW}</a><a class="ps-btn ps-btn--d" href="{cc[1]["href"]}">{txt(cc[1])}</a></div></div></div></section>')
    doc=BS(SHELL,'html.parser');main=doc.find('main')
    main['id']='p-startups';main['class']=['x-nn','pg','ax','ps5','aud','aent','ast']
    sprite=str(main.select_one('svg.rv-sprite') or '')
    main.clear();main.append(BS(sprite+'\n'+'\n'.join(out),'html.parser'))
    for prev,css in (('css/ps5.css','css/aud.css'),('css/aud.css','css/ent.css'),('css/ent.css','css/st.css')):
        if not doc.find('link',href=css): doc.find('link',href=prev).insert_after(doc.new_tag('link',rel='stylesheet',href=css))
    doc.title.string=meta.get('title','Revolte')
    d=doc.find('meta',attrs={'name':'description'})
    if d and meta.get('description'): d['content']=meta['description']
    for x in doc.find_all('script',type='application/ld+json'): x.decompose()
    ld=src.find('script',type='application/ld+json')
    html=str(doc)
    if re.search(r'assets/img/tx-[a-z-]+\.jpg',html): html=re.sub(r'assets/img/tx-[a-z-]+\.jpg',BG+'hero.jpg',html)  # no shared site photos here
    io="<script>(function(){var c=document.querySelectorAll('.ps-tl,.st-cvs,.st-pls');if(!('IntersectionObserver'in window)){[].forEach.call(c,function(x){x.classList.add('is-in')});return}[].forEach.call(c,function(x){var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){x.classList.add('is-in');io.disconnect()}},{threshold:.2});io.observe(x)})})();</script>"
    html=html.replace('</body>',(str(ld)+'\n' if ld else '')+io+'\n</body>')
    html=re.sub(r'<p class="au-note">Illustrative[^<]*</p>','',html)
    html=brandify(html)
    open(ROOT+'/why-revolte-startups.html','w').write(html);print('why-revolte-startups',len(out),'sections')
if __name__=='__main__': build()
