#!/usr/bin/env python3
"""v628 (Partha: v625 trajectory 'childish'): Startups card = the frosted-glass Revolte mark with a long-exposure
motion echo behind it (soft blurred ghosts of the tile trailing to the left). No lines, ticks or chart marks.
Idempotent; after build_nav18.py."""
import glob,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
E='<span class="mwc__echo" aria-hidden="true"><i></i><i></i><i></i><b></b></span>'
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read();o=s
    s=re.sub(r'<svg class="mwc__lt".*?</svg>(?=<span class="mwc__glass">)',E,s,count=1,flags=re.S)
    if s!=o: open(f,'w').write(s);n+=1
print('patched',n)
