#!/usr/bin/env python3
"""v607 (Partha): Resources link descriptions fit on one line each (shortened). Idempotent; run after build_nav10.py."""
import glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
R=[('<span>Terms for AI-native engineering, explained.</span>','<span>AI engineering terms, explained.</span>'),
   ('<span>How Revolte compares with other tools.</span>','<span>Revolte next to other tools.</span>'),
   ('<span>Ideas and lessons from the team.</span>','<span>Ideas from the team.</span>')]
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read();o=s
    for a,b in R: s=s.replace(a,b)
    if s!=o: open(f,'w').write(s);n+=1
print('patched',n)
