#!/usr/bin/env python3
"""v620 (Partha): shorter lines in the Why Revolte trust strip (separators are CSS). Idempotent; run after build_nav14.py."""
import glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
R=[('<span>DPA in every Enterprise agreement</span>','<span>DPA for Enterprise</span>'),
   ('<span>Your code is not stored after a run</span>','<span>Not stored after a run</span>'),
   ('<b>No training on customer code</b><span>Never used to train models</span>','<b>No training on your code</b><span>Never used for models</span>')]
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read();o=s
    if '<div class="mtrust">' in s:
        a=s.index('<div class="mtrust">');b=s.index('</div></div>',a)
        seg=s[a:b]
        for x,y in R: seg=seg.replace(x,y)
        s=s[:a]+seg+s[b:]
    if s!=o: open(f,'w').write(s);n+=1
print('patched',n)
