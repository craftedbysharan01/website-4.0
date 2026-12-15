#!/usr/bin/env python3
"""v625 (Partha: reimagine the Startups card, free hand): one launch trajectory. A tapered comet of light climbs from
the lower left, flat then steep (acceleration), into the frosted-glass Revolte mark and carries on out of the card.
Faint baseline rules read as time; a pulse runs up the trail, speeding up as it climbs. Idempotent; after build_nav17.py."""
import glob,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
P='M-30 118C70 118 140 108 190 62'
Q='M190 62C204 40 216 22 236 -14'
rules=''.join(f'<path d="M-10 {y}H340"/>' for y in (28,62,96))
ticks=''.join(f'<path d="M{x} 112V118"/>' for x in range(12,330,26))
trail=''.join(f'<path class="w{i}" d="{P}"/>' for i in range(4))
SV=(f'<svg class="mwc__lt" viewBox="0 0 330 150" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
    '<defs><linearGradient id="mlt-g" gradientUnits="userSpaceOnUse" x1="-30" y1="118" x2="190" y2="62">'
    '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".55" stop-color="#e6ffe9" stop-opacity=".35"/>'
    '<stop offset="1" stop-color="#fff"/></linearGradient>'
    '<linearGradient id="mlt-q" gradientUnits="userSpaceOnUse" x1="190" y1="62" x2="236" y2="-14">'
    '<stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
    f'<g class="rl">{rules}</g><g class="tk">{ticks}</g><g class="tr">{trail}</g>'
    f'<path class="lq" d="{Q}"/><path class="pl" d="{P}" pathLength="100"/></svg>')
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read();o=s
    m=re.search(r'<span class="mwc__v mwc__v--(?:in|lt)">(.*?)</span></span>(?=<span class="mwc__x">)',s,re.S)
    if m and 'mwc--startups' in s[max(0,m.start()-200):m.start()]:
        mk=re.search(r'<span class="mwc__glass">(<svg.*?</svg>)</span>',m.group(0),re.S).group(1)
        new='<span class="mwc__v mwc__v--lt">'+SV+f'<span class="mwc__glass">{mk}</span></span>'
        s=s[:m.start()]+new+s[m.end():]
    if s!=o: open(f,'w').write(s);n+=1
print('patched',n)
