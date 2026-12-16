#!/usr/bin/env python3
"""Build integrations.html (the all-integrations hub) from src/integrations-hub.html.
Nav, footer, head and the FAQ come from src/ps5-base/integrations.html; the sections follow the
Website 4.0 Figma frame "Integrations · All integrations". Styles: css/intg.css. Script: js/intg.js."""
import re,json
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
ps=BS(open(ROOT+'/solutions-plan-and-specify.html').read(),'html.parser')
ARROW=str(ps.select_one('.ps-hero .ps-btn--w svg'))
FAQJS=[str(s) for s in ps.find_all('script') if s.string and "pg-faq .q button" in s.string]
doc=BS(open(ROOT+'/src/ps5-base/integrations.html').read(),'html.parser')
main=doc.find('main');main['class']=[c for c in main.get('class',[]) if c not in('ps5','ig')]+['ps5','ig']
if not doc.find('link',href='css/ps5.css'):
    doc.find('link',href='css/rv.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/ps5.css'))
if not doc.find('link',href='css/intg.css'):
    doc.find('link',href='css/ps5.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/intg.css'))
LOGOS=json.load(open(ROOT+'/src/integration-logos.json'))
sym=''
for k,v in LOGOS.items():
    inner=re.sub(r'^<svg[^>]*>|</svg>$','',v)
    if k in('github','mcp'): inner=re.sub(r'fill="(#161614|black)"','fill="currentColor"',inner)
    if k=='aws': inner=inner.replace('fill="#252F3E"','fill="currentColor"')
    sym+=f'<symbol id="lg-{k}" viewBox="0 0 18 18">{inner}</symbol>'
SPRITE=f'<svg aria-hidden="true" class="rv-sprite" height="0" style="position:absolute" width="0">{sym}</svg>'
logo=doc.select_one('#nav .logo svg')
path=str(logo.find('path'))
LOGO=f'<svg aria-label="Revolte" role="img" viewBox="0 0 103 21" fill="none">{path}</svg>'
MARK=f'<svg aria-hidden="true" viewBox="1.4 2 27.4 17" fill="none">{path}</svg>'
faq=str(main.select_one('section.pg-faq'))
body=open(ROOT+'/src/integrations-hub.html').read()
body=re.sub(r'\{LG:([a-z-]+)\}',lambda m:f'<svg aria-hidden="true" class="ig-lg" viewBox="0 0 18 18"><use href="#lg-{m.group(1)}"></use></svg>',body)
body=body.replace('{ARROW}',ARROW).replace('{LOGO}',LOGO).replace('{MARK}',MARK).replace('{FAQ}',faq)
main.clear();main.append(BS(SPRITE+'\n'+body,'html.parser'))
html=str(doc)
if 'pg-faq .q button' not in html: html=html.replace('</body>','\n'.join(FAQJS)+'\n</body>')
if 'js/intg.js' not in html: html=html.replace('</body>','<script src="js/intg.js"></script>\n</body>')
open(ROOT+'/integrations.html','w').write(html);print('integrations.html built')
