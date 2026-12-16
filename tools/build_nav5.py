#!/usr/bin/env python3
"""v590 (Partha, Dec 15): the Why Revolte menu card shows the real trust badges used on the
Enterprise page (SOC 2 Type 2 and GDPR seals, TiE50, Product Hunt #4, 2 patents) instead of
an illustrative run window. Idempotent; run after build_nav4.py."""
import re,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
src=open('why-revolte.html').read()
i=src.index('aria-label="SOC 2 Type 2" class="seal bl-seal"')
a=src.rfind('<ul',0,i);blk=src[a:src.index('</ul>',i)+5]
lis=re.findall(r'<li>(.*?)</li>',blk,re.S)
def part(t,cls):
    return re.search(r'(<(?:svg|img)[^>]*class="'+cls+r'.*?(?:</svg>|/>))',t,re.S).group(1)
soc=[l for l in lis if 'SOC 2 Type 2' in l][0];gd=[l for l in lis if 'GDPR compliant' in l][0]
tie=[l for l in lis if 'bl-tie' in l][0];ph=[l for l in lis if 'bl-ph' in l][0];pt=[l for l in lis if 'bl-pat' in l][0]
soc_s=part(soc,'seal bl-seal').replace('sr0-b20','nvseal-p');gd_s=part(gd,'seal bl-seal')
def row(t,cls,b,sp): return f'<li>{part(t,cls)}<b>{b}</b><span>{sp}</span></li>'
body=('<div class="mfp mbdg"><div class="mbdg__s">'+soc_s+gd_s+'</div><ul class="mbdg__l">'
 +row(tie,'bl-tie','TiE50','Global Finalist 2026')
 +row(ph,'bl-ph','#4','Product of the Day, Product Hunt')
 +row(pt,'bl-pat','2 patents','filed in the US and UK')+'</ul></div>')
files=glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html')
n=0
for f in files:
    s=open(f).read()
    j=s.find('<a class="mfeat mfx" href="why-revolte.html">')
    if j<0: continue
    k=s.index('<div class="mft">',j)
    t=s[:j]+'<a class="mfeat mfx mfwhy" href="why-revolte.html">'+body+s[k:]
    if t!=s: open(f,'w').write(t);n+=1
print('patched',n)
