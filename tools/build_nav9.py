#!/usr/bin/env python3
"""v600 (Partha): the four Why Revolte audiences become full cards on gradient backgrounds, each with a small
infographic taken from its own page hero (Startups weekly report, Developers terminal run, Security controls,
Enterprise teams around the Revolte mark). Copy comes from those heroes. Idempotent; run after build_nav8.py."""
import glob,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
CK='<svg aria-hidden="true" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 8.5l3 3 6-7"/></svg>'
def mark(s):
    a=s.index('class="logo"');b=s.index('</svg>',a)
    d=re.search(r'\sd="([^"]+)"',s[a:b]).group(1)  # one path holds mark + wordmark; the viewBox crops to the mark
    return f'<svg aria-hidden="true" viewBox="1.4 2 27.4 17" overflow="hidden"><path fill="currentColor" d="{d}"/></svg>'
def vis(slug,s):
    if slug=='startups':
        rows=[('Flaky tests','7 fixed'),('Security','CVE patched in 4 repositories'),('Upgrades','Node 20 → 22')]
        return ('<span class="mwc__v mwc__v--wk"><span class="mwc__h">This week · Revolte</span>'+
          ''.join(f'<span class="mwc__r"><i>{a}</i><em>{b}</em><u>Done</u></span>' for a,b in rows)+'</span>')
    if slug=='developers':
        return ('<span class="mwc__v mwc__v--tm"><span class="mwc__h"><i></i><i></i><i></i>payments-api</span>'
          '<code><b>$</b> revolte run flaky-test-triage</code><code class="d">› 9 unstable tests found</code>'
          f'<code class="ok">✓ 6 fixed</code><code class="ok">✓ 3 quarantined</code></span>')
    if slug=='security':
        c=['Isolated sandbox','Scoped access','Approval gates','Complete audit trail']
        return ('<span class="mwc__v mwc__v--sc">'+''.join(f'<span class="mwc__c">{CK}{x}</span>' for x in c)+'</span>')
    if slug=='enterprise':
        t=['Payments','Platform','Mobile','Data']
        return ('<span class="mwc__v mwc__v--en"><span class="mwc__t">'+''.join(f'<span>{x}</span>' for x in t[:2])+'</span>'
          f'<span class="mwc__m">{mark(s)}</span><span class="mwc__t">'+''.join(f'<span>{x}</span>' for x in t[2:])+'</span></span>')
SL={'why-revolte-startups.html':'startups','why-revolte-developers.html':'developers','why-revolte-security.html':'security','why-revolte.html':'enterprise'}
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read()
    if '<div class="mwy">' not in s or 'mwc__v' in s: continue
    a=s.index('<div class="mwy">');b=s.index('</div>',a)
    seg=s[a:b]
    def rep(m):
        h=m.group(1);slug=SL.get(h)
        if not slug: return m.group(0)
        inner=re.sub(r'<span class="mic">.*?</span>','',m.group(2),count=1,flags=re.S)
        return f'<a class="mwc mwc--{slug}" href="{h}">{vis(slug,s)}<span class="mwc__x">{inner}</span></a>'
    seg=re.sub(r'<a href="([^"]+)">(.*?)</a>',rep,seg,flags=re.S)
    s=s[:a]+seg+s[b:];open(f,'w').write(s);n+=1
print('patched',n)
