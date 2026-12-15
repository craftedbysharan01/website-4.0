#!/usr/bin/env python3
"""Navbar v589 (Dec 15, Partha): the Resources panel shows the actual blog. The feature card is the featured post with
its real cover (assets/blog), and a "Latest posts" column lists the next three posts with their cover thumbnails.
Titles and covers come from blog.html. Runs after build_nav.py..build_nav3.py. Safe to re-run."""
import glob,re,html
ROOT=__file__.rsplit('/tools/',1)[0]
AR='<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M5 12h14"></path> <path d="m12 5 7 7-7 7"></path></svg>'
from bs4 import BeautifulSoup as BS
d=BS(open(ROOT+'/blog.html').read(),'html.parser')
P=[]
for a in d.select('main a.bl-row')[:4]:
    st=a.select_one('.bl-cv i[style]')['style'];img=re.search(r'url\(([^)]+)\)',st).group(1);pos=re.search(r'background-position:([^;]+)',st).group(1)
    t=a.select_one('.bl-row__b b').get_text(' ',strip=True);P.append((a['href'],img,pos,html.escape(t)))
h,img,pos,t=P[0]
CARD=(f'<a class="mfeat mfx mfblog" href="{h}"><div class="mfp mbl" style="background-image:url({img});background-position:{pos}">'
      f'<b class="mbl__t">{t}</b></div><div class="mft"><em>Blog</em><b>{t}</b><span>Read article {AR}</span></div></a>')
LATEST=('<div class="mcol mcol--blog"><p class="ph">Latest posts</p>'+''.join(
      f'<a class="mpost" href="{h}"><span class="mpost__i" style="background-image:url({img});background-position:{pos}"></span><b>{t}</b></a>' for h,img,pos,t in P[1:])+
      f'<a class="mall" href="blog.html"><b>All posts</b>{AR}</a></div>')
def fix(s):
    if 'mcol--blog' in s or '<header class="nav"' not in s: return s,0
    t=re.sub(r'<a class="mfeat mfx" href="blog-[^"]*"><div class="mfp mwn mwn--blog">.*?</a>',CARD,s,count=1,flags=re.S)
    m=re.search(r'(<p class="ph">Company</p>.*?</div>)(</div></div></div></li>)',t,flags=re.S)
    if m: t=t[:m.end(1)]+LATEST+t[m.end(1):]
    return t,int(t!=s)
tot=0
for f in sorted(glob.glob(ROOT+'/*.html')+glob.glob(ROOT+'/src/*.html')+glob.glob(ROOT+'/src/ps5-base/*.html')):
    s=open(f).read();t,k=fix(s)
    if k: open(f,'w').write(t);tot+=1
print('patched',tot,P)
