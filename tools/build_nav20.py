#!/usr/bin/env python3
"""v630 (Partha): Startups card = the Revolte logo alone (no tile, stroke, fill or container) with thin speed streaks
running in from the left edge and into the logo at lower opacity, so the logo reads as moving at speed.
Idempotent; after build_nav19.py."""
import glob,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
E='<span class="mwc__sp" aria-hidden="true">'+'<i></i>'*9+'</span>'
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read();o=s
    s=re.sub(r'<span class="mwc__echo" aria-hidden="true">.*?</span>(?=<span class="mwc__glass">)',E,s,count=1,flags=re.S)
    if s!=o: open(f,'w').write(s);n+=1
print('patched',n)
