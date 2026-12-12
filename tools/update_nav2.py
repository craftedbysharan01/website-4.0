#!/usr/bin/env python3
"""Navbar clean-up (Dec 12, Partha): top level = Platform, Solutions, Why Revolte, Integrations, Workflows, Pricing, Resources.
Roles live only under Why Revolte (the old 'By role' column in Solutions is removed). Links to pages that are not built
(Manifesto, Docs, Customers, Trust Center, Careers, Flagship series, About) are removed from the navbar and footer.
Patches every html file (root, src/, src/ps5-base/). Safe to re-run."""
import glob,re
ROOT=__file__.rsplit('/tools/',1)[0]
AR='<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M5 12h14"></path> <path d="m12 5 7 7-7 7"></path></svg>'
def fix(s):
    n=0
    # 1 Solutions: drop the By role column
    s,k=re.subn(r'<div class="mcol"><p class="ph">By role</p><a href="why-revolte\.html">.*?</div>(?=</div><a class="mfeat mfx" href=")','',s,flags=re.S);n+=k
    # Solutions feature card -> solutions hub
    s,k=re.subn(r'<a class="mfeat mfx" href="platform\.html">(<div class="mfp plate p-steel"><div class="mstack">)','<a class="mfeat mfx" href="solutions.html">\\1',s);n+=k
    s,k=re.subn(r'<span>Browse all use cases <svg.*?</svg></span>','<span>All solutions '+AR+'</span>',s,flags=re.S);n+=k
    # 2 Resources: feature card Manifesto -> Blog (latest article), drop rows for pages not built
    s,k=re.subn(r'<a class="mfeat mfx" href="platform\.html"><div class="mfp plate p-amber"><div class="mquote">.*?</div></div><div class="mft"><em>Manifesto</em><b>Why we built an AI software factory</b><span>Read the manifesto <svg.*?</svg></span></div></a>',
        '<a class="mfeat mfx" href="blog-why-a-test-that-passes-twice-is-discarded.html"><div class="mfp plate p-amber"><div class="mquote">A test that passes twice is discarded.</div></div><div class="mft"><em>Blog</em><b>Latest from the blog</b><span>Read the article '+AR+'</span></div></a>',s,flags=re.S);n+=k
    for lab in ('Docs','Customers','Trust Center'):
        s,k=re.subn(r'<a class="mr" href="#"><svg(?:(?!<a ).)*?<b>'+lab+r'</b></a>','',s,flags=re.S);n+=k
    # 3 order: move Why Revolte after Solutions
    m=re.search(r'<li class="mi"><button[^>]*>Why Revolte.*?</div></div></div></div></li>',s,flags=re.S)
    if m and s.find('Why Revolte<svg')>s.find('>Integrations<svg'):
        why=m.group(0);s=s[:m.start()]+s[m.end():]
        i=s.find('<li class="mi"><button aria-expanded="false" aria-haspopup="true" class="top" type="button">Integrations')
        if i>0: s=s[:i]+why+s[i:];n+=1
    # 4 footer
    for a,b in (('<a href="#">Docs</a><a href="#">Customer stories</a><a href="#">Careers</a>',''),
                ('<a href="#">Manifesto</a><a href="#">Flagship series</a><a href="#">About</a>',''),
                ('<nav aria-label="Legal" class="lglinks"><a href="#">Trust Center</a>','<nav aria-label="Legal" class="lglinks">')):
        if a in s: s=s.replace(a,b);n+=1
    return s,n
tot=0;files=0
for f in sorted(glob.glob(ROOT+'/*.html')+glob.glob(ROOT+'/src/**/*.html',recursive=True)):
    o=open(f).read();s,n=fix(o)
    if s!=o: open(f,'w').write(s);files+=1;tot+=n
print('files',files,'changes',tot)
