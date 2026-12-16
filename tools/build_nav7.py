#!/usr/bin/env python3
"""v594 (Partha): Why Revolte panel = heading on the left, the four audiences (Startups, Developers,
Security leaders, Enterprises) in one row, and the trust badges in a strip along the bottom.
No feature card. Idempotent; run after build_nav5.py."""
import glob,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
ENT_IC='<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M3 21h18M5 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16M15 9h2a2 2 0 0 1 2 2v10M9 7h2M9 11h2M9 15h2"/></svg>'
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read()
    if 'mega m1 m5' not in s or 'class="mtrust"' in s: continue
    i=s.index('<div class="mg mx">',s.index('mega m1 m5'))
    card_a=s.index('<a class="mfeat mfx mfwhy"',i);card_b=s.index('</a>',s.index('<div class="mft">',card_a))+4
    card=s[card_a:card_b]
    seals=re.findall(r'<svg aria-label="[^"]*" class="seal bl-seal".*?</svg>',card,re.S)
    lis=re.findall(r'<li>(.*?)</li>',card,re.S)
    links_a=s.index('<p class="ph">Why Revolte</p>',card_b)+len('<p class="ph">Why Revolte</p>')
    links_b=s.index('</div></div></div></div>',links_a)
    links=s[links_a:links_b]
    links+=f'<a href="why-revolte.html"><span class="mic">{ENT_IC}</span><b>Enterprises</b><span>Scale AI across engineering. Keep control.</span></a>'
    labels=[('SOC 2 Type 2','Independently audited'),('GDPR','DPA in every Enterprise agreement')]
    tr=''.join(f'<div class="mtr">{sv}<b>{b}</b><span>{sp}</span></div>' for sv,(b,sp) in zip(seals,labels))
    tr+=''.join(f'<div class="mtr">{li}</div>' for li in lis)
    new=('<div class="mg mx mwhy"><div class="mcols"><div class="mcol mcol--why"><p class="ph">Why Revolte</p><div class="mwy">'
         +links+'</div></div></div><div class="mtrust">'+tr+'</div></div></div>')
    end=links_b+len('</div></div></div></div>')
    s=s[:i]+new+s[end:]
    open(f,'w').write(s);n+=1
print('patched',n)
