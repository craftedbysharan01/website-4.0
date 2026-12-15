#!/usr/bin/env python3
"""v621 (Partha): Startups card = calm, premium speed: thin light lines glide across the FULL width of the card,
the Revolte tile in the centre, no job icons. Idempotent; run after build_nav15.py."""
import glob,re,os,random
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
random.seed(11)
ln=''
for k in range(15):
    y=8+k*104/14+random.uniform(-1.5,1.5)
    dur=random.uniform(4.2,7.5); d=random.uniform(0,dur); dash=random.choice([70,90,120]); op=random.choice([.6,.75,.9,1])
    ln+=f'<line x1="0" y1="{y:.1f}" x2="400" y2="{y:.1f}" style="--t:{dur:.1f}s;--d:-{d:.1f}s;--a:{dash};opacity:{op}"/>'
SV=('<svg class="mwc__fl" viewBox="0 0 400 120" preserveAspectRatio="none" aria-hidden="true"><g class="r">'
    +''.join(f'<line x1="0" y1="{8+k*104/14:.1f}" x2="400" y2="{8+k*104/14:.1f}"/>' for k in range(15))+'</g><g class="m">'+ln+'</g></svg>')
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read();o=s
    if 'mwc__v--spd' in s:
        m=re.search(r'<span class="mwc__core">(<svg.*?</svg>)</span>',s,re.S)
        new='<span class="mwc__v mwc__v--fl">'+SV+f'<span class="mwc__core">{m.group(1)}</span></span>'
        s=re.sub(r'<span class="mwc__v mwc__v--spd">.*?</span></span>(?=<span class="mwc__x">)',lambda _:new,s,count=1,flags=re.S)
    if s!=o: open(f,'w').write(s);n+=1
print('patched',n)
