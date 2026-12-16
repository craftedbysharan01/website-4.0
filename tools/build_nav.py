#!/usr/bin/env python3
"""Navbar v584 (Dec 15, Partha): full-width bar, full-width hover panels, simpler top level.
Integrations is folded into the Platform panel as its own column (real logos) with an "All integrations" link, so the
top level is Platform, Solutions, Why Revolte, Workflows, Pricing, Resources. Patches every html file (root, src/,
src/ps5-base/). Safe to re-run. Styles: the v584 block at the end of css/home.css."""
import glob,re,sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
from brands import logo
ROOT=__file__.rsplit('/tools/',1)[0]
AR='<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M5 12h14"></path> <path d="m12 5 7 7-7 7"></path></svg>'
ITEMS=[('integrations-github.html','GitHub','Pull requests your team reviews.'),('integrations-jira.html','Jira','Tickets that start workflows.'),
       ('integrations-figma.html','Figma','Designs as context, read only.'),('integrations-aws.html','AWS','Run inside your own account.'),
       ('integrations-google-cloud.html','Google Cloud','Sandboxes in your project.'),('integrations-mcp.html','MCP','Any other tool, governed.')]
def col():
    a=''.join(f'<a class="mlg" href="{h}"><span class="mic">{logo(n)}</span><b>{n}</b><span>{d}</span></a>' for h,n,d in ITEMS)
    return (f'<div class="mcol mcol--int"><p class="ph">Integrations</p>{a}'
            f'<a class="mall" href="integrations.html"><b>All integrations</b>{AR}</a></div>')
def fix(s):
    if 'mcol--int' in s or '<header class="nav"' not in s: return s,0
    n=0
    # remove the Integrations top-level item
    s,k=re.subn(r'<li class="mi"><button[^>]*>Integrations<svg.*?</svg></button><div class="mega m1 m4">.*?</div></div></div></div></li>','',s,count=1,flags=re.S);n+=k
    # add the Integrations column to the Platform panel (after Govern and measure)
    m=re.search(r'(<p class="ph">Govern and measure</p>.*?</div>)(</div></div></div></li>)',s,flags=re.S)
    if m: s=s[:m.end(1)]+col()+s[m.end(1):];n+=1
    return s,n
tot=0
for f in sorted(glob.glob(ROOT+'/*.html')+glob.glob(ROOT+'/src/*.html')+glob.glob(ROOT+'/src/ps5-base/*.html')):
    s=open(f).read();t,k=fix(s)
    if k: open(f,'w').write(t);tot+=1
print('patched',tot)
