#!/usr/bin/env python3
"""Navbar and footer links (Dec 12, Partha: every built page must be reachable from the navbar and footer).
The nav and footer are copied into every html file, so this patches all of them in place (root, src/, src/ps5-base/).
Safe to re-run: each replacement only applies when its old text is still present."""
import glob,os
ROOT=__file__.rsplit('/tools/',1)[0]
CH='<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="m6 9 6 6 6-6"></path></svg>'
AR='<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M5 12h14"></path> <path d="m12 5 7 7-7 7"></path></svg>'
def ic(p): return f'<span class="mic"><svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24">{p}</svg></span>'
def row(h,p,b,s): return f'<a href="{h}">{ic(p)}<b>{b}</b><span>{s}</span></a>'
WHY=[('why-revolte-startups.html','<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>','Startups','Ship product faster with the team you have.'),
     ('why-revolte-developers.html','<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>','Developers','Delegate maintenance work and review every change.'),
     ('why-revolte-security.html','<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>','Security leaders','Governance, isolation and audit for AI agents.')]
ROLES=[('roles-architects.html','<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 12 10 5 10-5"/><path d="m2 17 10 5 10-5"/>','Architects','Decisions and standards applied by every agent.'),
       ('roles-platform-engineers.html','<rect x="2" y="3" width="20" height="7" rx="2"/><rect x="2" y="14" width="20" height="7" rx="2"/><path d="M6 6.5h.01M6 17.5h.01"/>','Platform engineers','Fleet-wide upgrades, patches and CI improvements.'),
       ('roles-qa.html','<circle cx="12" cy="12" r="9"/><path d="m8.5 12 2.5 2.5 4.5-5"/>','QA and test leads','Tests proven to catch real failures.'),
       ('roles-sre.html','<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>','SREs','Incidents, support and runbooks, with people in command.'),
       ('roles-data-engineers.html','<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14c0 1.7 4 3 9 3s9-1.3 9-3V5"/><path d="M3 12c0 1.7 4 3 9 3s9-1.3 9-3"/>','Data engineers','Model changes that account for every consumer.')]
MENU=('<li class="mi"><button aria-expanded="false" aria-haspopup="true" class="top" type="button">Why Revolte'+CH+'</button><div class="mega m1 m5"><div class="mg mx">'
      '<a class="mfeat mfx" href="why-revolte.html"><div class="mfp plate p-steel"><div class="mquote">Your people decide. Revolte does the work. Your people sign off.</div></div>'
      '<div class="mft"><b>For enterprises</b><em class="mfd">Scale AI across engineering. Keep control.</em><span>Explore '+AR+'</span></div></a>'
      '<div class="mcols"><div class="mcol"><p class="ph">Why Revolte</p>'+''.join(row(*r) for r in WHY)+'</div><div class="mcol"><p class="ph">By role</p>'+''.join(row(*r) for r in ROLES)+'</div></div></div></div></li>')
MAIL='<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><rect height="16" rx="2" width="20" x="2" y="4"></rect> <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg>'
FOOT_OLD_A='<a href="#">Careers</a><a href="#">Contact</a></nav><div class="fgrp"><span class="mono">By role</span><a href="why-revolte-developers.html">Developers</a><a href="why-revolte.html">Engineering leaders</a><a href="why-revolte-security.html">Security and compliance</a><a href="why-revolte.html">Enterprise</a></div>'
FOOT_NEW_A='<a href="#">Careers</a><a href="contact.html">Contact</a></nav><div class="fgrp"><span class="mono">Why Revolte</span><a href="why-revolte.html">Enterprises</a><a href="why-revolte-startups.html">Startups</a><a href="why-revolte-developers.html">Developers</a><a href="why-revolte-security.html">Security leaders</a></div>'
FOOT_OLD_B='<a href="workflows.html">Workflow library</a><a href="#">Manifesto</a>'
FOOT_NEW_B='<a href="workflows.html">Workflow library</a><a href="glossary.html">Glossary</a><a href="compare.html">Compare</a><a href="blog.html">Blog</a><a href="changelog.html">Changelog</a><a href="#">Manifesto</a>'
FOOT_OLD_C='<a href="solutions-one-off-assessments.html">One-off assessments</a></div></div></div>'
FOOT_NEW_C='<a href="solutions-one-off-assessments.html">One-off assessments</a></div><div class="fgrp"><span class="mono">By role</span>'+''.join(f'<a href="{h}">{b}</a>' for h,_,b,_ in ROLES)+'</div></div></div>'
REPL=[('<li><a href="why-revolte.html">Enterprise</a></li>',MENU),
      ('<a class="mr" href="#"><svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M12 5v16"></path>','<a class="mr" href="glossary.html#ggb"><svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M12 5v16"></path>'),
      ('<b>Trust Center</b></a></div></div></div></div></li>','<b>Trust Center</b></a><a class="mr" href="contact.html">'+MAIL+'<b>Contact</b></a></div></div></div></div></li>'),
      (FOOT_OLD_A,FOOT_NEW_A),(FOOT_OLD_B,FOOT_NEW_B),(FOOT_OLD_C,FOOT_NEW_C)]
n=[0]*len(REPL);files=0
for f in sorted(glob.glob(ROOT+'/*.html')+glob.glob(ROOT+'/src/**/*.html',recursive=True)):
    s=open(f).read();o=s
    for i,(a,b) in enumerate(REPL):
        if a in s: s=s.replace(a,b);n[i]+=1
    if s!=o: open(f,'w').write(s);files+=1
print('files changed',files,'per rule',n)
