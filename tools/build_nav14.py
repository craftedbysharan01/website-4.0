#!/usr/bin/env python3
"""v619 (Partha): Startups card must say SPEED, Developers card must say SCALE and ORDER.
Startups: speed streaks rush into the Revolte tile, four finished jobs (tests, security, upgrades, release) come out.
Developers: the Revolte tile on an orderly bus between two neat grids of repositories, fixed ones lit.
Idempotent; run after build_nav13.py."""
import glob,re,os,random
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
random.seed(7)
P={'refresh':'<path d="M3 12a9 9 0 0 1 15.5-6.3L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.5 6.3L3 16M3 21v-5h5"/>',
'shield':'<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
'layers':'<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 12 10 5 10-5M2 17l10 5 10-5"/>',
'rocket':'<path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/>'}
NM={'refresh':'Flaky tests','shield':'Security','layers':'Upgrades','rocket':'Release'}
CK='<svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg>'
def node(k,c):
    return (f'<span class="mwc__nd mwc__nd--{c}" title="{NM[k]}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{P[k]}</svg><i>{CK}</i></span>')
# --- Startups: 480x120 box, tile centre at (240,60)
st=[]
for k in range(13):
    y=10+k*100/12+random.uniform(-2,2); x0=random.uniform(0,90); x1=200+random.uniform(-6,4)
    if abs(y-60)>36: x1-=random.uniform(10,40)
    d=random.uniform(0,1.4); w=random.choice([1,1,1.4])
    st.append(f'<line x1="{x0:.0f}" y1="{y:.1f}" x2="{x1:.0f}" y2="{y:.1f}" style="--d:-{d:.2f}s;stroke-width:{w}"/>')
SP=('<svg class="mwc__sp" viewBox="0 0 480 120" aria-hidden="true"><defs><linearGradient id="mwc-spg" gradientUnits="userSpaceOnUse" x1="100" y1="0" x2="192" y2="0">'
    '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".9"/></linearGradient></defs>'
    '<g class="b">'+''.join(st)+'</g><g class="o"><path d="M278 60H300M300 60C312 60 312 38 324 38M300 60C312 60 312 82 324 82"/></g></svg>')
# --- Developers: 480x120, tile centre (240,60). Grids of 4 cols x 4 rows, cell 11, pitch 19
def grid(x0,lit):
    o=''
    for r in range(4):
        for c in range(4):
            i=r*4+c; x=x0+c*19; y=60-1.5*19+r*19-5.5
            o+=f'<rect class="{"on" if i in lit else ""}" x="{x:.1f}" y="{y:.1f}" width="11" height="11" rx="2.5"/>'
    return o
L=grid(70,{1,4,6,11,13,14}); R=grid(345,{0,3,5,9,10,15})
BUS=('<path class="bus" d="M146 60H196"/><path class="bus" d="M284 60H334"/>'
     '<path class="sp" d="M146 30.5V89.5M334 30.5V89.5"/>'
     '<path class="run" d="M146 60H196"/><path class="run r2" d="M284 60H334"/>')
DV=f'<svg class="mwc__gr" viewBox="0 0 480 120" aria-hidden="true">{BUS}<g>{L}{R}</g></svg>'
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read();o=s
    m=re.search(r'<span class="mwc__core">(<svg.*?</svg>)</span>',s,re.S)
    if not m: continue
    core=f'<span class="mwc__core">{m.group(1)}</span>'
    if 'mwc__v--sto' in s and 'mwc__v--spd' not in s:
        new='<span class="mwc__v mwc__v--spd">'+SP+node('refresh','a')+node('shield','b')+node('layers','c')+node('rocket','d')+core+'</span>'
        s=re.sub(r'<span class="mwc__v mwc__v--sto">.*?</span></span>(?=<span class="mwc__x">)',lambda _:new,s,count=1,flags=re.S)
    if 'mwc__v mwc__v--tm' in s and 'mwc__v--org' not in s:
        new='<span class="mwc__v mwc__v--org">'+DV+core+'</span>'
        s=re.sub(r'<span class="mwc__v mwc__v--tm">.*?</span>(?=<span class="mwc__x">)',lambda _:new,s,count=1,flags=re.S)
    if s!=o: open(f,'w').write(s);n+=1
print('patched',n)
