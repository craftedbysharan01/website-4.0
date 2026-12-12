#!/usr/bin/env python3
"""Build the seven glossary guide pages (glossary-<slug>.html) in the blog article layout (Partha, Dec 12).
Content: src/glossary-guides.json, extracted from the Glossary artifact (PgBec1L6EU8LFN3BTv1v9X) with its notes and
VERIFY flags removed. Shell, cover, close and article styles come from tools/build_blog.py and css/blog.css;
guide-only parts (short answer, takeaways, tables) are in css/guide.css. Do not hand-edit the generated pages."""
import json
ROOT=__file__.rsplit('/tools/',1)[0]
src=open(ROOT+'/tools/build_blog.py').read()
ns={'__file__':__file__};exec(src[:src.index('# ---------- listing ----------')],ns)
G=json.load(open(ROOT+'/src/glossary-guides.json'))
ARROW=ns['ARROW'];cover=ns['cover'];shell=ns['shell']
CIMG=['platform-and-context','governance-and-trust','agentic-sdlc','why-we-build-it-this-way','evidence-and-quality','leadership-and-operating-model','platform-and-context']
for i,g in enumerate(G): ns['IDX']['gd-'+g['slug']]=ns['PAL'].index(CIMG[i])
BY={g['slug']:g for g in G}
PLUS='<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14"/> <path d="M12 5v14"/></svg>'
def sib(href,name):
    sl=href[len('glossary-'):-len('.html')] if href.startswith('glossary-') and href.endswith('.html') else None
    if sl in BY: k,d='Guide',BY[sl]['ans']['p'].split('. ')[0]+'.'
    else: k,d='Term','Read the definition in the glossary.'
    return k,name,d,href
for g in G:
    q,_,sub=g['h1'].partition(' · ')
    upd=g['updated'].replace('Updated ','').split(' · ')[0]
    P={'slug':'gd-'+g['slug'],'t':g['title']}
    toc=''.join(f'<a href="#{s["id"]}"{" class=\'on\'" if i==0 else ""}>{s["h"]}</a>' for i,s in enumerate(g['secs']))
    secs=''.join(f'<section class="bl-s" id="{s["id"]}"><h2>{s["h"]}</h2>{s["html"].replace("<ul>","<ul class=\"bl-ul\">").replace("<ol>","<ol class=\"bl-ol\">")}</section>' for s in g['secs'])
    kt=''.join(f'<li>{x}</li>' for x in g['kt'])
    faq=''.join(f'<div class="q"><button aria-expanded="false" type="button">{a}{PLUS}</button><div class="a" role="region">{b}</div></div>' for a,b in g['faq'])
    rel=''.join(f'<a class="bl-ex bl-rv" href="{u}" style="--d:{i}"><em>{k}</em><b>{t}</b><span>{d}</span>{ARROW}</a>' for i,(k,t,d,u) in enumerate(sib(*s) for s in g['sib']))
    doc,main=shell(g['ans']['h'].rstrip('?')+'? | Revolte Glossary' if not g['ans']['h'].endswith('?') else g['ans']['h']+' | Revolte Glossary',g['ans']['p'][:160],['bl-a','gd'])
    doc.find('link',href='css/blog.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/guide.css'))
    body=f'''<article class="bl-art">
<header class="bl-ah">
<div class="ps-w bl-ah__w">
<nav aria-label="Breadcrumb" class="bl-crumb"><a href="glossary.html">Glossary</a><span>/</span><a href="glossary.html#all">Guides</a></nav>
<div class="bl-ah__g"><div><h1 class="bl-h1 bl-h1--a">{q}</h1>
<p class="bl-lede">{sub}</p></div>
<dl class="bl-meta"><div><dt>Format</dt><dd>Glossary guide</dd></div><div><dt>Updated</dt><dd>{upd}</dd></div></dl></div>
</div>
<div class="ps-w">{cover(P,'bl-cv--hero')}</div>
</header>
<div class="ps-w bl-ag">
<aside class="bl-toc"><span class="bl-eb">On this page</span><nav aria-label="On this page"><i aria-hidden="true" class="bl-toc__r">{"<b></b>"*48}</i><i aria-hidden="true" class="bl-toc__m"></i>{toc}</nav></aside>
<div class="bl-body">
<div class="gd-ans"><span class="bl-eb">{g['ans']['lab']}</span><h2>{g['ans']['h']}</h2><p>{g['ans']['p']}</p></div>
<div class="gd-kt"><b>Key takeaways</b><ul>{kt}</ul></div>
{secs}
</div>
</div>
</article>
<section class="faq pg-faq gd-faq" id="faq">
<div class="wrap g">
<div class="l rv"><span class="mono">FAQ</span><h2>{g['faqh']}</h2></div>
<div class="pg-qs rv">{faq}</div>
</div>
</section>
<section class="bl-sec bl-expl">
<div class="ps-w">
<div class="bl-head bl-head--split bl-rv"><div><span class="bl-eb">Related</span><h2 class="bl-h2">Keep reading</h2></div><a class="bl-more bl-more--k" href="glossary.html">Full glossary {ARROW}</a></div>
<div class="bl-exg">{rel}</div>
</div>
</section>
<section class="bl-close">
<i aria-hidden="true" class="bl-ph" style="background-image:url(assets/dw/wf-hero.jpg)"></i>
<div class="ps-w"><div class="bl-rv"><h2>{g['close']['h'].rstrip('.')}<span class="fs">.</span></h2><p class="gd-close__p">{g['close']['p']}</p></div>
<div class="bl-close__c bl-rv"><a class="bl-btn bl-btn--o" href="#">Book a Demo</a><a class="bl-btn bl-btn--k" href="#">Start Free {ARROW}</a></div></div>
</section>
'''
    ns['write'](doc,main,body,f'glossary-{g["slug"]}.html')
