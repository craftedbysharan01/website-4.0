#!/usr/bin/env python3
"""Build blog.html (the blog listing) and one article page that is the template for every post.
Titles, summaries and categories follow the blog content plan in the sitemap mock artifact (6gvur1fVE7dvSPUeuih4LP),
stored in src/blog-posts.json. The plan holds briefs only: the article body text below is SAMPLE copy for the design.
Head, nav and footer come from src/wf-base/workflows.html. Styles: css/blog.css. Script: js/blog.js.
Do not hand-edit blog.html or blog-*.html."""
import json,hashlib,math
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
D=json.load(open(ROOT+'/src/blog-posts.json'));CATS=D['cats'];POSTS=D['posts']
CN={c['slug']:c['n'] for c in CATS}
IMG={'why-we-build-it-this-way':'ig-jira','governance-and-trust':'ig-mcp','agentic-sdlc':'ig-google-cloud','evidence-and-quality':'ig-github','platform-and-context':'ig-aws','leadership-and-operating-model':'ig-figma'}
TEMPLATE='why-a-test-that-passes-twice-is-discarded'
PAGE='blog-'+TEMPLATE+'.html'
ARROW='<svg aria-hidden="true" class="bl-ar" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
SEARCH='<svg aria-hidden="true" class="bl-ic" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>'
CHEV='<svg aria-hidden="true" class="bl-ic bl-chev" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg>'
# cover colours rotate post by post so a run of one category is not one colour
PAL=['why-we-build-it-this-way','leadership-and-operating-model','governance-and-trust','agentic-sdlc','evidence-and-quality','platform-and-context']
IDX={p['slug']:i for i,p in enumerate(POSTS)}
def h(s): return int(hashlib.md5(s.encode()).hexdigest(),16)
def _wave(i):
    y0=75+i*8.5;a=i*1.9
    pts=' '.join(f'{x},{y0+a*math.sin(x/240*math.pi*3):.1f}' for x in range(0,241,6))
    return f'<polyline points="{pts}"/>'
def graph(k):
    # workflow-graph pattern: rows of step nodes joined by right-angle connectors, varied per post
    cols=[18,66,114,162,210];rows=[22,52,82,112,142]
    out=[]
    for r,y in enumerate(rows):
        for c,x in enumerate(cols):
            on=((k>>(r*5+c))&3)!=0
            if not on: continue
            out.append(f'<rect x="{x-9}" y="{y-5}" width="18" height="10" rx="2.5"/>')
            if c<4:
                y2=rows[(r+((k>>(r+c))%3)-1)%5]
                x1,x2=x+9,cols[c+1]-9;mx=(x1+x2)/2
                out.append(f'<path d="M{x1} {y}H{mx}V{y2}H{x2}"/>')
    return '<svg aria-hidden="true" class="bl-cv__l bl-cv__g2" preserveAspectRatio="xMidYMid slice" viewBox="0 0 228 164">'+''.join(out)+'</svg>'

STEP=[('Agent','b'),('Check','g'),('Approval','n'),('Exit','n')]
def _steps(k):
    out=''
    for j in range(4):
        n,c=STEP[(k+j)%4];out+=f'<span><i>{j+1}.</i><b class="is-{c}">{n}</b><u style="--w:{38+((k>>j)%5)*11}"></u></span>'
    return out
def cover(p,cls=''):
    k=h(p['slug']);x,y=(k%5)*25,((k//5)%5)*25;flip=' is-f' if (k//25)%2 else ''
    v=['t','l','c'][(k//50)%3]
    if 'bl-cv--hero' in cls: v='l'
    long=' is-long' if len(p['t'])>46 else ''
    art=graph(k) if v=='l' else ''
    if v=='c': art=f'<span aria-hidden="true" class="bl-cv__c"><span class="bl-cv__p"><em>Trigger</em><u class="is-box"></u><em>Steps</em>{_steps(k)}</span></span>'
    img=PAL[IDX[p['slug']]%len(PAL)]
    return (f'<span class="bl-cv bl-cv--{v}{flip}{long} {cls}"><i style="background-image:url(assets/blog/cv-{img}.jpg);background-position:{x}% {y}%"></i>'
            f'<i aria-hidden="true" class="bl-cv__g"></i>{art}<b aria-hidden="true" class="bl-cv__t">{p["t"]}</b></span>')
def esc(s): return s.replace('&','&amp;').replace('"','&quot;')
def data(p): return f'data-cat="{p["cat"]}" data-aud="{esc(p["aud"])}" data-q="{esc((p["t"]+" "+p["d"]).lower())}"'
def card(p): return f'<a class="bl-card" {data(p)} href="{PAGE}">{cover(p)}<span class="bl-card__b"><b>{p["t"]}</b><span>{p["d"]}</span><em>{CN[p["cat"]]}</em></span></a>'
def row(p): return f'<a class="bl-row" href="{PAGE}">{cover(p)}<span class="bl-row__b"><b>{p["t"]}</b><span>{p["d"]}</span><em>Read article {ARROW}</em></span></a>'

def shell(title,desc,cls):
    doc=BS(open(ROOT+'/src/wf-base/workflows.html').read(),'html.parser')
    main=doc.find('main');main['id']='p-blog';main['class']=['pg','ax','ps5','bl']+cls
    for l in doc.find_all('link',href='css/parts-workflows.css'): l.decompose()
    rv=doc.find('link',href='css/rv.css')
    if not doc.find('link',href='css/ps5.css'): rv.insert_after(doc.new_tag('link',rel='stylesheet',href='css/ps5.css'))
    doc.find('link',href='css/ps5.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/blog.css'))
    if doc.title: doc.title.string=title
    m=doc.find('meta',attrs={'name':'description'})
    if m: m['content']=desc
    for s in doc.find_all('script',type='application/ld+json'): s.decompose()
    return doc,main
def write(doc,main,body,name):
    main.clear();main.append(BS(body,'html.parser'))
    html=str(doc).replace('</body>','<script src="js/blog.js"></script>\n</body>')
    open(f'{ROOT}/{name}','w').write(html);print(name,'built')

CLOSE=f'''<section class="bl-close">
<i aria-hidden="true" class="bl-ph" style="background-image:url(assets/dw/wf-hero.jpg)"></i>
<div class="ps-w"><h2 class="bl-rv">Bring AI execution to your engineering team<span class="fs">.</span></h2>
<div class="bl-close__c bl-rv"><a class="bl-btn bl-btn--o" href="#">Book a Demo</a><a class="bl-btn bl-btn--k" href="#">Start Free {ARROW}</a></div></div>
</section>'''

TIC={'why-we-build-it-this-way':'<path d="M12 3 3 8l9 5 9-5-9-5Z"/><path d="m3 12 9 5 9-5"/><path d="m3 16 9 5 9-5"/>',
'governance-and-trust':'<path d="M12 3 5 6v5c0 4.5 3 8 7 10 4-2 7-5.500 7-10V6l-7-3Z"/><path d="m9 12 2 2 4-4"/>',
'agentic-sdlc':'<path d="M17 2l4 4-4 4"/><path d="M3 11V9a3 3 0 0 1 3-3h15"/><path d="M7 22l-4-4 4-4"/><path d="M21 13v2a3 3 0 0 1-3 3H3"/>',
'evidence-and-quality':'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5Z"/><path d="M14 3v5h5"/><path d="m9 15 2 2 4-4"/>',
'platform-and-context':'<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v6c0 1.700 3.600 3 8 3s8-1.300 8-3V6"/><path d="M4 12v6c0 1.700 3.600 3 8 3s8-1.300 8-3v-6"/>',
'leadership-and-operating-model':'<circle cx="12" cy="12" r="9"/><path d="m15.500 8.500-2 5-5 2 2-5 5-2Z"/>'}
# ---------- listing ----------
flag=[p for p in POSTS if p['cat']=='why-we-build-it-this-way'][:6]
feat=flag[0]
auds=sorted({p['aud'] for p in POSTS if p['aud']})
pills='<button aria-selected="true" data-c="" role="tab" type="button">All</button>'+''.join(f'<button aria-selected="false" data-c="{c["slug"]}" role="tab" type="button">{c["n"]}</button>' for c in CATS)
themes=''.join(f'<a class="bl-th bl-rv" data-c="{c["slug"]}" href="#all" style="--d:{i%3}"><span class="bl-th__i"><svg aria-hidden="true" class="bl-ic" viewBox="0 0 24 24">{TIC[c["slug"]]}</svg></span><span><b>{c["n"]}</b><span>{c["d"]}</span></span>{ARROW}</a>' for i,c in enumerate(CATS))
doc,main=shell('Blog | Revolte',"Point-of-view writing on why Revolte's golden workflows are designed the way they are, plus essays on governance, evidence and the operating model.",[])
body=f'''<section class="bl-hero">
<div class="ps-w">
<div class="bl-hero__t"><h1 class="bl-h1">Blog</h1><p class="bl-lede">Point-of-view writing on why Revolte's golden workflows are designed the way they are, plus essays on governance, evidence and the operating model.</p></div>
<a class="bl-feat bl-rv" href="{PAGE}">{cover(feat,'bl-cv--xl')}<span class="bl-feat__b"><b>{feat['t']}</b><span>{feat['d']}</span><i>Read article {ARROW}</i></span></a>
</div>
</section>
<section class="bl-sec bl-themes">
<div class="ps-w">
<div class="bl-head bl-rv"><span class="bl-eb">Categories</span><h2 class="bl-h2">Browse by theme</h2></div>
<div class="bl-thg">{themes}</div>
</div>
</section>
<section class="bl-sec bl-flag dark">
<div class="ps-w">
<div class="bl-head bl-head--split bl-rv"><div><span class="bl-eb">Flagship</span><h2 class="bl-h2">Why we build it this way</h2></div><p class="bl-sub">The reasoning behind the golden workflows: why each one is designed the way it is. Point of view, not how-to.</p></div>
<div class="bl-rows bl-rv">{''.join(row(p) for p in flag)}</div>
<a class="bl-more" data-c="why-we-build-it-this-way" href="#all">All articles in this category {ARROW}</a>
</div>
</section>
<section class="bl-sec bl-all" id="all">
<div class="ps-w">
<div class="bl-head bl-head--tools bl-rv"><h2 class="bl-h2">All articles</h2><div class="bl-tools"><label class="bl-q">{SEARCH}<span class="bl-sr">Search articles</span><input autocomplete="off" id="bq" placeholder="Search titles and descriptions" type="search"/></label>
<label class="bl-sel"><span class="bl-sr">Audience</span><select aria-label="Audience" id="ba"><option value="">All audiences</option>{''.join(f'<option>{a}</option>' for a in auds)}</select>{CHEV}</label></div></div>
<div class="bl-bar">
<div aria-label="Category" class="bl-pills" id="bp" role="tablist">{pills}</div>

</div>
<div class="bl-grid" id="bg">{''.join(card(p) for p in POSTS)}</div>
<p class="bl-empty" hidden id="be">No articles match. <button id="bx" type="button">Clear filters</button></p>
<div class="bl-pg"><button hidden id="bm" type="button">Show more articles</button></div>
</div>
</section>
{CLOSE}
'''
write(doc,main,body,'blog.html')

# ---------- article (template) ----------
P=next(p for p in POSTS if p['slug']==TEMPLATE)
OUT=['The common approach, and where it breaks','The design decision we made in this workflow','What it costs us, stated honestly','Where it applies, and where it does not','What to ask any vendor about it']
# SAMPLE body copy for the design. The content plan has no article text yet; replace when the article is written.
BODY=[
 ['Most test generation stops when the suite is green. A model reads the changed code, writes tests that describe what the code does today, runs them and reports a pass.',
  'The trouble is that a test written from the current code agrees with the current code by construction. It has never been wrong, so nobody knows whether it can be. A suite can grow by hundreds of tests and still let the next regression straight through.',
  'FIG'],
 ['In regression test automation, a test only counts if it has been seen to fail for the right reason. The workflow runs each new test against the code before the change and again after it.',
  'QUOTE',
  'For a fix, the test must be red before and green after. For a new behaviour, it must fail without the change and pass with it. A test that passes on both sides asserts nothing about the change, so it is discarded and the gap is listed.'],
 ['This is slower. Every test runs at least twice, and the sandbox has to hold two versions of the code. Some generated tests that look reasonable are thrown away.',
  'It also means the workflow sometimes hands back fewer tests than a reviewer expects. We think a short suite you can trust is worth more than a long one you cannot, but it is a real cost and we show it in the run record.'],
 ['The rule fits changes with a before and an after: defect fixes, behaviour changes and migrations with a parity target.',
  'LIST',
  'For those, the workflow says so and leaves the judgement to a person.'],
 ['If you are comparing tools that generate tests, three questions separate a real check from a green tick.',
  'ASK'],
]
FIG=f'''<figure class="bl-fig"><i aria-hidden="true" class="bl-ph" style="background-image:url(assets/dw/wf-soft.jpg)"></i>
<div class="bl-run"><div class="bl-run__h"><span class="bl-dots" aria-hidden="true"><i></i><i></i><i></i></span><span>test_partial_capture_refund_total</span></div>
<div class="bl-run__r"><span>Before the change</span><b class="is-red">Failed</b></div>
<div class="bl-run__r"><span>After the change</span><b class="is-green">Passed</b></div>
<div class="bl-run__r bl-run__r--k"><span>Result</span><b>Kept</b></div></div>
<div class="bl-run bl-run--b"><div class="bl-run__h"><span class="bl-dots" aria-hidden="true"><i></i><i></i><i></i></span><span>test_refund_total_is_number</span></div>
<div class="bl-run__r"><span>Before the change</span><b class="is-green">Passed</b></div>
<div class="bl-run__r"><span>After the change</span><b class="is-green">Passed</b></div>
<div class="bl-run__r bl-run__r--k"><span>Result</span><b>Discarded</b></div></div>
<figcaption>A test is kept only when it fails before the change and passes after it.</figcaption></figure>'''
QUOTE=f'<blockquote class="bl-quote"><p>{P["d"].split(". ")[0]}.</p></blockquote>'
LIST='<ul class="bl-ul"><li>It does not fit code with no earlier version to run against.</li><li>It does not fit tests of timing or load, where a single pass or fail says little.</li><li>It does not fit checks that need production data to mean anything.</li></ul>'
ASK='<ol class="bl-ol"><li>Was each generated test run against the code before the change?</li><li>What happens to a test that passes on both sides?</li><li>Where can a reviewer see the failing run and the passing run?</li></ol>'
SUB={'FIG':FIG,'QUOTE':QUOTE,'LIST':LIST,'ASK':ASK}
secs=''
for i,(t,ps) in enumerate(zip(OUT,BODY)):
    secs+=f'<section class="bl-s" id="s{i+1}"><h2>{t}</h2>'+''.join(SUB.get(x) or f'<p>{x}</p>' for x in ps)+'</section>'
toc=''.join(f'<a href="#s{i+1}"{" class=\'on\'" if i==0 else ""}>{t}</a>' for i,t in enumerate(OUT))
EXPL=[('Workflows','Regression test automation','Tests are generated or repaired for a changed component and kept aligned as the code moves beneath them.','workflows-regression-test-automation.html'),
      ('Workflows','Flaky test triage','Separates real failures from noise, repairs unstable tests or parks them with a named owner and an end date.','workflows-flaky-test-triage.html'),
      ('Solutions by job','Quality engineering','Test estates designed to be generated, migrated, repaired and pruned, with coverage mapped to risk rather than line counts.','solutions.html')]
expl=''.join(f'<a class="bl-ex bl-rv" href="{u}" style="--d:{i}"><em>{k}</em><b>{t}</b><span>{d}</span>{ARROW}</a>' for i,(k,t,d,u) in enumerate(EXPL))
REL=['why-every-workflow-gets-its-own-sandbox','why-the-reproduction-gate-cannot-be-configured-away','why-we-cap-retries-and-then-stop']
rel=''.join(card(next(p for p in POSTS if p['slug']==s)) for s in REL)
doc,main=shell(P['t']+' | Revolte Blog',P['d'],['bl-a'])
body=f'''<article class="bl-art">
<header class="bl-ah">
<div class="ps-w bl-ah__w">
<nav aria-label="Breadcrumb" class="bl-crumb"><a href="blog.html">Blog</a><span>/</span><a href="blog.html#all">{CN[P['cat']]}</a></nav>
<div class="bl-ah__g"><div><h1 class="bl-h1 bl-h1--a">{P['t']}</h1>
<p class="bl-lede">{P['d']}</p></div>
<dl class="bl-meta"><div class="bl-au"><dt>Author</dt><dd><span class="bl-au__av" aria-hidden="true"><svg viewBox="2 2 24.5 16.8"><path fill="currentColor" d="M21.69 14.86H16.61C16.44 14.86 16.35 15.07 16.48 15.19L20.16 18.43C20.21 18.49 20.29 18.52 20.38 18.53H26.28L22.38 15.12C22.18 14.95 21.95 14.87 21.68 14.86H21.69ZM22.55 7.64C22.52 7.45 22.42 7.27 22.28 7.14L17.16 2.69C16.89 2.45 16.54 2.31 16.18 2.31H2.24C2.18 2.31 2.16 2.40 2.20 2.44L7.43 7.08C7.84 7.44 8.37 7.64 8.92 7.64H16.18L4.96 18.13C4.92 18.16 4.90 18.20 4.89 18.25C4.88 18.29 4.89 18.34 4.91 18.38C4.92 18.42 4.95 18.46 4.99 18.49C5.03 18.51 5.08 18.53 5.12 18.53H12.08L22.33 8.28C22.50 8.11 22.57 7.87 22.55 7.64Z"/></svg></span>Revolte Team</dd></div><div class="bl-pub"><dt>Published</dt><dd><time datetime="2026-12-17T10:00+05:30">Dec 17, 2026<span>10:00 AM IST</span></time></dd></div><div><dt>Category</dt><dd>{CN[P['cat']]}</dd></div><div><dt>Format</dt><dd>Point-of-view essay</dd></div></dl></div>
</div>
<div class="ps-w">{cover(P,'bl-cv--hero')}</div>
</header>
<div class="ps-w bl-ag">
<aside class="bl-toc"><nav aria-label="In this article"><i aria-hidden="true" class="bl-toc__r">{"<b></b>"*48}</i><i aria-hidden="true" class="bl-toc__m"></i>{toc}</nav></aside>
<div class="bl-body">{secs}
<a class="bl-tail" href="workflows-regression-test-automation.html"><span class="bl-tail__t"><span class="bl-eb">Next step</span><b>See the workflow this explains</b><span>Regression test automation</span></span><span class="bl-btn bl-btn--k">Open the workflow {ARROW}</span></a>
</div>
</div>
</article>
<section class="bl-sec bl-expl">
<div class="ps-w">
<div class="bl-head bl-rv"><span class="bl-eb">Explains</span><h2 class="bl-h2">The workflow this explains</h2></div>
<div class="bl-exg">{expl}</div>
</div>
</section>
<section class="bl-sec bl-rel">
<div class="ps-w">
<div class="bl-head bl-head--split bl-rv"><div><span class="bl-eb">Related</span><h2 class="bl-h2">More in {CN[P['cat']]}</h2></div><a class="bl-more bl-more--k" href="blog.html#all">All articles {ARROW}</a></div>
<div class="bl-grid bl-rv">{rel}</div>
</div>
</section>
{CLOSE}
'''
write(doc,main,body,PAGE)
