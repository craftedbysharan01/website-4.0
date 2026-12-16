#!/usr/bin/env python3
"""v614 (Partha): the Why Revolte Enterprises card shows the Enterprise hero picture (why-revolte.html):
the connecting lines and the Revolte centrepiece only, no team or tool chips. Idempotent; run after build_nav11.py."""
import glob,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
t=open('why-revolte.html').read()
i=t.index('viewbox="0 0 1200 372"');a=t.rfind('<svg',0,i);b=t.index('</svg>',i)+6
ln=t[a:b].replace('<svg aria-hidden="true"','<svg aria-hidden="true" class="mwc__ln"',1)
NEW=None
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read();o=s
    if 'mwc__v--eln' not in s and 'mwc__v mwc__v--en' in s:
        m=re.search(r'<span class="mwc__v mwc__v--en">.*?<span class="mwc__m">(<svg.*?</svg>)</span>.*?</span></span>(?=</span>|<span class="mwc__x|<b)',s,flags=re.S)
        if m:
            mk=m.group(1)
            s=s[:m.start()]+f'<span class="mwc__v mwc__v--eln">{ln}<span class="mwc__core">{mk}</span></span>'+s[m.end():]
            s=s.replace("<span class=\"mwc__core\">"+mk+"</span></span></span>","<span class=\"mwc__core\">"+mk+"</span></span>",1)
    if s!=o: open(f,'w').write(s);n+=1
print('patched',n)
