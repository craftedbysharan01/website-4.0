#!/usr/bin/env python3
"""v616 (Partha): the Startups card drops its UI window for a centrepiece like Security and Enterprises:
the Revolte tile with the four kinds of recurring work from the Startups hero (flaky tests, security, upgrades,
release) around it, each marked done. Background stays. Idempotent; run after build_nav12.py."""
import glob,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
P={'refresh':'<path d="M3 12a9 9 0 0 1 15.5-6.3L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.5 6.3L3 16M3 21v-5h5"/>',
'shield':'<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
'layers':'<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 12 10 5 10-5M2 17l10 5 10-5"/>',
'rocket':'<path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/>'}
NAMES={'refresh':'Flaky tests','shield':'Security','layers':'Upgrades','rocket':'Release'}
CK='<svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg>'
def node(k,c):
    return (f'<span class="mwc__nd mwc__nd--{c}" title="{NAMES[k]}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{P[k]}</svg><i>{CK}</i></span>')
# connector curves in a 300x120 box, tile centre (150,60); nodes at (52,30),(52,90),(248,30),(248,90)
LN=('<svg class="mwc__sl" viewBox="0 0 300 120" preserveAspectRatio="none" aria-hidden="true">'
    '<path d="M70 30C92 30 92 60 112 60"/><path d="M70 90C92 90 92 60 112 60"/>'
    '<path d="M230 30C208 30 208 60 188 60"/><path d="M230 90C208 90 208 60 188 60"/></svg>')
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read();o=s
    if 'mwc__v--sto' not in s and 'mwc__v mwc__v--wk' in s and 'mwc__core' in s:
        mk=re.search(r'<span class="mwc__core">(<svg.*?</svg>)</span>',s,re.S).group(1)
        new=('<span class="mwc__v mwc__v--sto">'+LN+node('refresh','a')+node('shield','b')+node('layers','c')+node('rocket','d')
             +f'<span class="mwc__core">{mk}</span></span>')
        s=re.sub(r'<span class="mwc__v mwc__v--wk">.*?</span></span>(?=<span class="mwc__x">)',lambda m:new,s,count=1,flags=re.S)
    if s!=o: open(f,'w').write(s);n+=1
print('patched',n)
