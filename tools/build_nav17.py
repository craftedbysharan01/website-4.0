#!/usr/bin/env python3
"""v622 (Partha): Startups card: lines come in from the left and END inside the Revolte mark (work goes in, it is done);
the mark is frosted glass, not the black tile used on Developers and Enterprises. Idempotent; run after build_nav16.py."""
import glob,re,os,random
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
random.seed(5)
ys=[12,26,40,54,66,84,96,110,124,138]
g='';m=''
for y in ys:
    d=f'M-10 {y}C80 {y} 110 75 165 75'
    g+=f'<path d="{d}"/>'
    t=random.uniform(3.6,6.2); dl=random.uniform(0,t)
    m+=f'<path d="{d}" pathLength="100" style="--t:{t:.1f}s;--d:-{dl:.1f}s"/>'
SV=f'<svg class="mwc__in" viewBox="0 0 330 150" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g class="r">{g}</g><g class="m">{m}</g></svg>'
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read();o=s
    if 'mwc__v--fl' in s:
        mk=re.search(r'<span class="mwc__core">(<svg.*?</svg>)</span>',s,re.S).group(1)
        new='<span class="mwc__v mwc__v--in">'+SV+f'<span class="mwc__glass">{mk}</span></span>'
        s=re.sub(r'<span class="mwc__v mwc__v--fl">.*?</span></span>(?=<span class="mwc__x">)',lambda _:new,s,count=1,flags=re.S)
    if s!=o: open(f,'w').write(s);n+=1
print('patched',n)
