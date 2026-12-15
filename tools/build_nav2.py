#!/usr/bin/env python3
"""Navbar v585 (Dec 15, Partha, after v584): Platform panel = ONE list (Platform overview first, then the six components),
no boxed icons; Solutions, Why Revolte and Resources feature cards redrawn in the Platform-card style (landscape photo +
dark product window). Runs after tools/build_nav.py. Patches every html file (root, src/, src/ps5-base/). Safe to re-run.
Styles: the v585 block at the end of css/home.css."""
import glob,re
ROOT=__file__.rsplit('/tools/',1)[0]
IC='<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24">{}</svg>'
OVERVIEW=IC.format('<rect height="7" rx="1.5" width="7" x="3" y="3"></rect><rect height="7" rx="1.5" width="7" x="14" y="3"></rect><rect height="7" rx="1.5" width="7" x="3" y="14"></rect><rect height="7" rx="1.5" width="7" x="14" y="14"></rect>')
USER=IC.format('<circle cx="12" cy="8" r="4"></circle><path d="M4 21a8 8 0 0 1 16 0"></path>')
CHECK=IC.format('<circle cx="12" cy="12" r="9"></circle><path d="m8.5 12.5 2.5 2.5 4.5-5"></path>')
JOBS=['Plan &amp; specify','Forward engineering','Quality engineering','Security &amp; compliance','Modernisation &amp; migration','Fleet operations','Run &amp; operate','Architecture &amp; code reviews']
STAGES=['Plan','Build','Assure','Secure','Modernise','Scale','Run','Assess']
def win(title,body,cls=''):
    return (f'<div class="mfp mwn{cls}"><div class="mwn__bar"><i></i><i></i><i></i>'+(f'<span>{title}</span>' if title else '')+'</div>'
            f'<div class="mwn__b">{body}</div></div>')
def fix(s):
    if 'mcol--pf' in s or '<header class="nav"' not in s: return s,0
    n=0
    mark_path=re.search(r'class="logo"[^>]*><svg[^>]*>\s*(<path[^>]*>(?:</path>)?)',s)
    MARK=f'<svg aria-hidden="true" class="ic mk" viewBox="1.4 2 27.4 17" fill="none">{mark_path.group(1) if mark_path else ""}</svg>'
    # 1. Platform: one list
    m=re.search(r'<div class="mcols"><div class="mcol"><p class="ph">Build and run</p>(.*?)</div><div class="mcol"><p class="ph">Govern and measure</p>(.*?)</div>(?=<div class="mcol mcol--int">)',s,flags=re.S)
    if m:
        items=(f'<a href="platform.html"><span class="mic">{OVERVIEW}</span><b>Platform overview</b><span>Everything it takes to run engineering on AI.</span></a>'
               +m.group(1)+m.group(2))
        s=s[:m.start()]+f'<div class="mcols"><div class="mcol mcol--pf"><p class="ph">Platform</p><div class="mpf">{items}</div></div>'+s[m.end():];n+=1
    # 2. Solutions card: stage window (icons from the old stage chips)
    m=re.search(r'<div class="mfp plate p-steel"><div class="mstack">(.*?)</div></div>',s,flags=re.S)
    if m:
        icons=re.findall(r'<svg.*?</svg>',m.group(1),flags=re.S)
        rows=''.join(f'<p>{icons[i] if i<len(icons) else ""}<em>{STAGES[i]}</em><b>{JOBS[i]}</b></p>' for i in range(8))
        body=f'<div class="mwn__l">{rows}{rows}</div>'
        s=s[:m.start()]+win('',body,' mwn--sol')+s[m.end():];n+=1
    # 3. Why Revolte card: the three-step promise as a run
    m=re.search(r'<div class="mfp plate p-steel"><div class="mquote">Your people decide\. Revolte does the work\. Your people sign off\.</div></div>',s)
    if m:
        body=(f'<ol class="mwn__run"><li>{USER}<b>Your people decide.</b></li><li class="is-rv">{MARK}<b>Revolte does the work.</b></li>'
              f'<li>{CHECK}<b>Your people sign off.</b></li></ol>')
        s=s[:m.start()]+win('Every run',body,' mwn--why')+s[m.end():];n+=1
    # 4. Resources card: the article as a page
    m=re.search(r'<div class="mfp plate p-amber"><div class="mquote">A test that passes twice is discarded\.</div></div>',s)
    if m:
        body='<b class="mwn__t">A test that passes twice is discarded.</b><i class="mwn__ln"></i><i class="mwn__ln"></i><i class="mwn__ln s"></i>'
        s=s[:m.start()]+win('revolte.ai/blog',body,' mwn--blog')+s[m.end():];n+=1
    return s,n
tot=0
for f in sorted(glob.glob(ROOT+'/*.html')+glob.glob(ROOT+'/src/*.html')+glob.glob(ROOT+'/src/ps5-base/*.html')):
    s=open(f).read();t,k=fix(s)
    if k: open(f,'w').write(t);tot+=1
print('patched',tot)
