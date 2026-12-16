#!/usr/bin/env python3
"""v592 (Partha): Resources panel = usual pages on the left, blog (latest posts + featured post)
grouped on the right in .mrblog. Idempotent; run after build_nav4.py and build_nav5.py."""
import glob,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
def close(s,a):
    d=0
    for m in re.finditer(r'<div\b|</div>',s[a:]):
        d+=1 if m.group(0)=='<div' else -1
        if d==0: return a+m.end()
n=0
for f in glob.glob('*.html')+glob.glob('src/*.html')+glob.glob('src/ps5-base/*.html'):
    s=open(f).read()
    if 'mrblog' in s or 'mcol mcol--blog' not in s: continue
    p=s.index('class="mega m3"')
    a=s.index('<div class="mcol mcol--blog">',p);b=close(s,a);col=s[a:b];s=s[:a]+s[b:]
    j=s.index('<a class="mfeat mfx mfblog"',p);k=s.index('</a>',j)+4;card=s[j:k];s=s[:j]+s[k:]
    c=s.index('<div class="mcols"',p);e=close(s,c)
    s=s[:e]+'<div class="mrblog">'+col+card+'</div>'+s[e:]
    open(f,'w').write(s);n+=1
print('patched',n)
