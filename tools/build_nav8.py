#!/usr/bin/env python3
"""v597 (Partha): Resources links get descriptions and a Recognition row (TiE50, Product Hunt, patents moved
from Why Revolte); the Why Revolte strip keeps compliance only (SOC 2, GDPR) plus the Security page trust items.
Idempotent; run after build_nav7.py."""
import glob,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
DESC={'glossary.html':'Terms for AI-native engineering, explained.','compare.html':'How Revolte compares with other tools.',
 'blog.html':'Ideas and lessons from the team.','changelog.html':'What is new in Revolte.','contact.html':'Talk to our team.'}
def ic(d): return f'<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewBox="0 0 24 24">{d}</svg>'
TRUST=[(ic('<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>'),'Zero code retention','Your code is not stored after a run'),
 (ic('<path d="M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z"/><path d="M5.6 5.6l12.8 12.8"/>'),'No training on customer code','Never used to train models'),
 (ic('<path d="M7 18a4.5 4.5 0 0 1-.5-9 6 6 0 0 1 11.5 1.5A3.75 3.75 0 0 1 17.5 18z"/>'),'BYOC','On AWS and Google Cloud')]
def close(s,a):
    d=0
    for m in re.finditer(r'<div\b|</div>',s[a:]):
        d+=1 if m.group(0)=='<div' else -1
        if d==0: return a+m.end()
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read()
    if 'class="mtrust"' not in s or 'class="mrec"' in s: continue
    # 1) Why Revolte strip: pull TiE/PH/patent items out, add trust items
    a=s.index('<div class="mtrust">');b=close(s,a)-6
    strip=s[a:b]
    items=re.findall(r'<div class="mtr">.*?</div>',strip,re.S)
    keep=[x for x in items if 'bl-seal' in x];rec=[x for x in items if 'bl-seal' not in x]
    newstrip='<div class="mtrust">'+''.join(keep)+''.join(f'<div class="mtr mtr--i">{i}<b>{t}</b><span>{d}</span></div>' for i,t,d in TRUST)
    s=s[:a]+newstrip+s[b:]
    # 2) Resources: descriptions + Recognition row under the page columns
    p=s.index('class="mega m3"');q=s.index('<div class="mrblog">',p)
    seg=s[p:q]
    for h,d in DESC.items():
        seg=re.sub(r'(<a class="mr" href="'+re.escape(h)+r'">.*?<b>[^<]*</b>)(</a>)',lambda m:m.group(1)+f'<span>{d}</span>'+m.group(2),seg,count=1,flags=re.S)
    # the mcols div closes right before mrblog
    assert seg.endswith('</div>')
    seg=seg[:-6]+'<div class="mrec"><p class="ph">Recognition</p><div class="mrec__l">'+''.join(x.replace('class="mtr"','class="mtr"') for x in rec)+'</div></div></div>'
    s=s[:p]+seg+s[q:]
    open(f,'w').write(s);n+=1
print('patched',n)
