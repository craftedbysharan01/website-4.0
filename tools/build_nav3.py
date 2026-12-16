#!/usr/bin/env python3
"""Navbar v586 (Dec 15, Partha): roles won't go live, so "By role" leaves the Why Revolte panel and the footer;
Guides (no page yet) leaves Resources; Solutions jobs get a description each (the matching problem line from the
Solutions hub hero), shown like the Platform items. Runs after build_nav.py and build_nav2.py. Safe to re-run."""
import glob,re
ROOT=__file__.rsplit('/tools/',1)[0]
DESC={'solutions-plan-and-specify.html':"Refinement takes our best engineers' time",
 'solutions-forward-engineering.html':'Stories wait too long to become pull requests',
 'solutions-quality-engineering.html':'Our test suite is flaky, slow or out of date',
 'solutions-non-functional-assurance.html':'Audits and security findings pile up',
 'solutions-modernisation-and-migration.html':"We're stuck on legacy code or old frameworks",
 'solutions-fleet-operations.html':'The vulnerability backlog keeps growing',
 'solutions-run-and-operate.html':'Incidents and support tickets eat our week',
 'solutions-one-off-assessments.html':'We need a fast read on code or cloud we inherited'}
def fix(s):
    if '<header class="nav"' not in s: return s,0
    t=s
    t=re.sub(r'<div class="mcol"><p class="ph">By role</p>.*?</div>(?=</div></div></div></li>)','',t,count=1,flags=re.S)
    t=re.sub(r'<div class="fgrp"><span class="mono">By role</span>.*?</div>','',t,count=1,flags=re.S)
    t=re.sub(r'<a class="mr" href="glossary\.html#ggb">.*?</a>','',t,count=1,flags=re.S)
    def job(m):
        h,ic,b=m.group(1),m.group(2),m.group(3)
        return f'<a href="{h}"><span class="mic">{ic}</span><b>{b}</b><span>{DESC[h]}.</span></a>'
    t=re.sub(r'<a class="mr" href="(solutions-[a-z-]+\.html)">(<svg.*?</svg>)<b>(.*?)</b></a>',lambda m:job(m) if m.group(1) in DESC else m.group(0),t,flags=re.S)
    return t,int(t!=s)
tot=0
for f in sorted(glob.glob(ROOT+'/*.html')+glob.glob(ROOT+'/src/*.html')+glob.glob(ROOT+'/src/ps5-base/*.html')):
    s=open(f).read();t,k=fix(s)
    if k: open(f,'w').write(t);tot+=1
print('patched',tot)
