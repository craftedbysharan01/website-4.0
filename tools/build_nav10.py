#!/usr/bin/env python3
"""v602 (Partha): Resources = Learn, Company, Get in touch (Contact) as three columns with Recognition as a plain
text strip along the bottom (credibility only, not links); "Latest posts" label removed; the Security leaders card in
Why Revolte shows the Security hero card (light + shield, no chips). Idempotent; run after build_nav9.py."""
import glob,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
t=open('why-revolte-security.html').read()
a=t.index('<svg aria-hidden="true" class="sc-shd"');d=0
for m in re.finditer(r'<svg\b|</svg>',t[a:]):
    d+=1 if m.group(0)=='<svg' else -1
    if d==0: b=a+m.end();break
sv=t[a:b]
for i in ('sc-rim','sc-grv','sc-pl','sc-hi','sc-hex','sc-dot','sc-clip'): sv=sv.replace(i,'n'+i)
sv=re.sub(r' style="[^"]*"','',sv,count=1).replace('class="sc-shd"','class="mwc__sh"',1)
sv=re.sub(r'<g class="sc-shd__sg".*?</g>','',sv,flags=re.S)
SH=f'<span class="mwc__v mwc__v--shd">{sv}</span>'
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read();o=s
    s=s.replace('<div class="mcol mcol--blog"><p class="ph">Latest posts</p>','<div class="mcol mcol--blog">')
    if 'mwc__v--shd' not in s and 'mwc__v--sc' in s:
        s=re.sub(r'<span class="mwc__v mwc__v--sc">.*?</span></span>',lambda m:SH,s,count=1,flags=re.S)
    if 'mcol--touch' not in s and '<div class="mrec">' in s:
        m=re.search(r'<a class="mr" href="contact\.html">.*?</a>',s,flags=re.S)
        a=s.index('<div class="mrec">')
        if m and m.start()<a:
            c=m.group(0);s=s[:m.start()]+s[m.end():]
            a=s.index('<div class="mrec">')
            s=s[:a]+f'<div class="mcol mcol--touch"><p class="ph">Get in touch</p>{c}</div>'+s[a:]
            s=s.replace('<div class="mrec"><p class="ph">Recognition</p>','<div class="mrec" aria-label="Recognition">')
            s=s.replace('<b>TiE50</b><span>Global Finalist 2026</span>','<b>TiE50 Global Finalist</b>')
            s=s.replace('<b>#4</b><span>Product of the Day, Product Hunt</span>','<b>#4 Product of the Day</b>')
            s=s.replace('<b>2 patents</b><span>filed in the US and UK</span>','<b>2 patents filed</b>')
    if s!=o: open(f,'w').write(s);n+=1
print('patched',n)
