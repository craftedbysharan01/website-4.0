#!/usr/bin/env python3
"""Rebuild solutions.html (the Solutions hub) on the Plan and specify (ps5) design.
Reads the pre-template hub kept in src/ps5-base/solutions.html, keeps its copy and section order."""
import re
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
ps=BS(open(ROOT+'/solutions-plan-and-specify.html').read(),'html.parser')
ARROW=str(ps.select_one('.ps-hero .ps-btn--w svg'))
ROWARROW=str(ps.select_one('.ps-rows a svg'))
SPRITE=str(ps.select_one('svg.rv-sprite'))
FAQJS=[str(s) for s in ps.find_all('script') if s.string and "pg-faq .q button" in s.string]
doc=BS(open(ROOT+'/src/ps5-base/solutions.html').read(),'html.parser')
main=doc.find('main');main['class']=main.get('class',[])+['ps5']
if not doc.find('link',href='css/ps5.css'):
    doc.find('link',href='css/rv.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/ps5.css'))
S=main.find_all('section',recursive=False)
inner=lambda e:e.decode_contents().strip() if e else ''
G=['g1','g4','g6','g3','g2','g5','g1','g4']
ICON={'Plan':'i-list','Build':'i-code','Assure':'i-check','Secure':'i-shield','Modernise':'i-layers','Scale':'i-repeat','Run':'i-zap','Assess':'i-search'}
out=[SPRITE]
# 1 hero + problem picker (section 2 problems) as the band UI
h=S[0];sel=S[1]
PKI={'forward':'i-code','quality':'i-check','fleet':'i-shield','modernisation':'i-layers','run-and':'i-zap','plan':'i-list','non-functional':'i-lock','one-off':'i-search'}
pki=lambda u:next((v for k,v in PKI.items() if k in u),'i-box')
rows=''.join(f'<a href="{a["href"]}"><span class="sh-pk__ic"><svg class="i" aria-hidden="true"><use href="#{pki(a["href"])}"></use></svg></span><span class="sh-pk__q">{a.contents[0].strip()}</span><span class="sh-pk__s">{a.span.get_text().replace(" →","")}{ROWARROW}</span></a>' for a in sel.select('.a-uc-sel a'))
out.append(f'''<section class="ps-hero x-dark dark">
<div class="ps-w">
<div class="ps-hero__top"><nav aria-label="Breadcrumb" class="ps-crumb"><a href="index.html">Home</a><span>/</span><span>Solutions</span></nav><h1 class="ps-sr">{inner(h.select_one('.x-h1eb'))}</h1></div>
<div class="ps-hero__g">
<p class="ps-dh">The engineering work <br class="ps-br"/>Revolte runs for you<span class="fs">.</span></p>
<div class="ps-hero__r"><p class="ps-lede">From the first refinement to the last incident review, Revolte runs the work that fills your backlog as governed AI workflows.</p><div class="ps-ctas"><a class="ps-btn ps-btn--w" href="#">Start free {ARROW}</a><a class="ps-btn ps-btn--d" href="#sh-all">Explore solutions</a></div></div>
</div>
</div>
<div class="ps-band ps-band--ui">
<div aria-hidden="true" class="x-ph" style="background-image:url(assets/img/tx-solutions.jpg)"></div>
<div class="ps-band__ui sh-band"><div class="sh-pk"><div class="sh-pk__bar"><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="4.5"/><path d="m10.5 10.5 3 3"/></svg><span>Start from the problem you have today.</span></div><div class="sh-pk__l">{rows}</div></div></div>
</div>
</section>''')
# 2 definition
dq=sel.select_one('.a-defq')
out.append(f'<section class="ps-def x-dark dark"><div class="ps-w"><h2 class="ps-mono">{inner(dq.h2)}</h2><p>{inner(dq.p)}</p></div></section>')
# 3 explore by solution
s=S[2];cards=''
for i,a in enumerate(s.select('.a-ucgrid a')):
    lab=a.select_one('.a-lab').get_text(strip=True)
    wf=''.join(f'<li>{inner(li)}</li>' for li in a.select('li'))
    cards+=f'''<a class="sh-c" href="{a["href"]}"><div class="sh-c__v" style="background-image:url(assets/dw/{G[i]}.jpg)"><span class="sh-c__lab"><svg class="i" aria-hidden="true"><use href="#{ICON.get(lab,'i-box')}"></use></svg>{lab}</span><ul>{wf}</ul></div><div class="sh-c__t"><h3>{inner(a.h3)}</h3><p>{inner(a.p)}</p><span class="sh-c__go">Explore {ROWARROW}</span></div></a>'''
out.append(f'''<section class="ps-cx sh-all" id="sh-all"><div class="ps-w">
<div class="ps-cx__head"><span class="ps-mono ps-eb">{inner(s.select_one('.pg-eb'))}</span><h2 class="ps-h2">{inner(s.h2)}</h2></div>
<div class="sh-g">{cards}</div>
</div></section>''')
# 4 by role
s=S[3];th=[inner(x) for x in s.select('thead th')];rr=''
for tr in s.select('tbody tr'):
    td=tr.find_all('td');links=''.join(f'<a href="{a["href"]}">{inner(a)}{ROWARROW}</a>' for a in td[1].find_all('a'))
    rr+=f'<div class="sh-r__row"><b>{inner(td[0])}</b><div>{links}</div></div>'
out.append(f'''<section class="ps-cx sh-roles"><div class="ps-w">
<div class="ps-cx__head"><span class="ps-mono ps-eb">{inner(s.select_one('.pg-eb'))}</span><h2 class="ps-h2">{inner(s.h2)}</h2></div>
<div class="sh-r"><div class="sh-r__hd ps-mono"><span>{th[0]}</span><span>{th[1]}</span></div>{rr}</div>
</div></section>''')
# 5 your own solution
s=S[4];tiles=''
TI={'Adapt':'i-split','Build':'i-plusc','Share':'i-globe'}
for n,d in enumerate(s.select('.a-rules > div')):
    k=d.select_one('.a-lab').get_text(strip=True)
    tiles+=f'<div class="sh-o__t"><span class="sh-o__n ps-mono">{n+1:02d}</span><span class="sh-o__ic"><svg class="i" aria-hidden="true"><use href="#{TI.get(k,"i-box")}"></use></svg></span><h3>{k}</h3><p>{inner(d.p)}</p></div>'
out.append(f'''<section class="ps-under x-dark dark sh-own"><div aria-hidden="true" class="x-ph" style="background-image:url(assets/img/tx-integrations.jpg)"></div><div class="ps-w">
<span class="ps-mono ps-eb">{inner(s.select_one('.pg-eb'))}</span><h2 class="ps-h2">{inner(s.h2)}</h2><p class="sh-own__l">{inner(s.select_one('.pg-lede'))}</p>
<div class="sh-o">{tiles}</div>
</div></section>''')
# 6 FAQ unchanged, 7 close
out.append(str(S[5]))
c=S[6];a=c.select('.pg-ctas a');b=a[1];[x.decompose() for x in b.find_all('svg')]
out.append(f'''<section class="ps-close x-dark dark"><div aria-hidden="true" class="x-ph" style="background-image:url(assets/img/tx-solutions.jpg)"></div><div class="ps-w">
<span class="ps-mono">Next step</span>
<div class="ps-close__g"><h2>Pick a solution. <br class="ps-br"/>Run it on your repo<span class="fs">.</span></h2><div class="ps-ctas"><a class="ps-btn ps-btn--w" href="{a[0]['href']}">Start free {ARROW}</a><a class="ps-btn ps-btn--d" href="{b['href']}">{b.get_text(strip=True)}</a></div></div>
</div></section>''')
main.clear();main.append(BS('\n'.join(out),'html.parser'))
html=str(doc)
if 'pg-faq .q button' not in html: html=html.replace('</body>','\n'.join(FAQJS)+'\n</body>')
open(ROOT+'/solutions.html','w').write(html);print('solutions.html built')
