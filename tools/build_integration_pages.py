#!/usr/bin/env python3
"""Build the individual integration pages (GitHub, Jira) on the all-integrations template.
Copy comes from the Integrations requirements artifact (kept in src/ps5-base/integrations-*.html, which also
supplies head, nav, footer and the FAQ). Components and styles are the hub's: css/intg.css, js/intg.js.
Run after tools/build_solutions_ps5.py, which skips the pages listed in PAGES here."""
import re,json
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
ps=BS(open(ROOT+'/solutions-plan-and-specify.html').read(),'html.parser')
ARROW=str(ps.select_one('.ps-hero .ps-btn--w svg'))
FAQJS=[str(s) for s in ps.find_all('script') if s.string and "pg-faq .q button" in s.string]
LOGOS=json.load(open(ROOT+'/src/integration-logos.json'))
sym=''
for k,v in LOGOS.items():
    inner=re.sub(r'^<svg[^>]*>|</svg>$','',v)
    if k in('github','mcp'): inner=re.sub(r'fill="(#161614|black)"','fill="currentColor"',inner)
    if k=='aws': inner=inner.replace('fill="#252F3E"','fill="currentColor"')
    sym+=f'<symbol id="lg-{k}" viewBox="0 0 18 18">{inner}</symbol>'
SPRITE=f'<svg aria-hidden="true" class="rv-sprite" height="0" style="position:absolute" width="0">{sym}</svg>'

IC={
'branch':'<circle cx="6" cy="5" r="2.2"/><circle cx="6" cy="19" r="2.2"/><circle cx="18" cy="8" r="2.2"/><path d="M6 7.2v9.6M18 10.2V11a4 4 0 0 1-4 4H6"/>',
'check':'<circle cx="12" cy="12" r="8.5"/><path d="m8.5 12.2 2.4 2.4 4.6-4.800"/>',
'doc':'<path d="M7 3.500h7l4 4v13H7Z"/><path d="M14 3.500v4h4M9.800 12.500h5.400M9.800 16h5.400"/>',
'chat':'<path d="M4.500 5.500h15V16h-8L7 19.500V16H4.500Z"/>',
'lock':'<rect x="5" y="11" width="14" height="9.5" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
'users':'<circle cx="9" cy="9" r="3"/><path d="M3.500 19c.6-3 2.800-4.500 5.500-4.500s4.900 1.500 5.500 4.500M16 6.200a3 3 0 0 1 0 5.600M17.500 14.800c1.700.6 2.700 2 3 4.200"/>',
'folder':'<path d="M3.500 6.500h6l2 2.500h9v10.500h-17Z"/>',
'tag':'<path d="M4 12.500V5h7.500L20 13.500 12.500 21Z"/><circle cx="8.500" cy="9.500" r="1.300"/>',
'list':'<path d="M9 6.5h11M9 12h11M9 17.5h11"/><path d="M4 6.5h.01M4 12h.01M4 17.5h.01"/>',
'link':'<path d="M10 14a4 4 0 0 0 5.700 0l3-3A4 4 0 0 0 13 5.300l-1 1M14 10a4 4 0 0 0-5.700 0l-3 3a4 4 0 0 0 5.700 5.700l1-1"/>',
'swap':'<path d="M4 8h13m-3.500-3.500L17 8l-3.500 3.500M20 16H7m3.500-3.500L7 16l3.500 3.500"/>',
'ask':'<circle cx="12" cy="12" r="8.500"/><path d="M9.700 9.700a2.400 2.400 0 1 1 3.500 2.100c-.8.500-1.200 1-1.200 1.900M12 16.800h.01"/>',
'eye':'<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="2.8"/>',
'pen':'<path d="M4.500 19.500l1-4L16 5l3 3L8.500 18.500Z"/>',
'play':'<path d="M8 5.500v13l10.500-6.500Z"/>',
}
def ic(k): return f'<svg aria-hidden="true" viewBox="0 0 24 24">{IC[k]}</svg>'
def lg(k): return f'<svg aria-hidden="true" class="ig-lg" viewBox="0 0 18 18"><use href="#lg-{k}"></use></svg>'

def hero(p):
    c2=p.get('cta2',('integrations.html','Back to all integrations'))
    return f'''<section class="ig-hero">
<div class="ps-w">
<nav aria-label="Breadcrumb" class="ig-crumb"><a href="index.html">Home</a><span>/</span><a href="integrations.html">Integrations</a><span>/</span><span>{p['name']}</span></nav>
<div class="ig-hero__g">
<h1 class="ig-h1">{p['h1']}<span class="fs">.</span></h1>
<div class="ig-hero__r"><p class="ig-lede">{p['lede']}</p>
<div class="ig-ctas"><a class="ig-btn ig-btn--k" href="#">Start free {ARROW}</a><a class="ig-btn ig-btn--o" href="{c2[0]}">{c2[1]}</a></div></div>
</div>
<div class="ig-pair" role="img" aria-label="{p['name']} connected to Revolte">
<i aria-hidden="true" class="ig-ph" style="background-image:url(assets/dw/ig-{p['logo']}.jpg)"></i>
<span aria-hidden="true" class="ig-lt ig-lt--{p['logo']}">{lg(p['logo'])}</span>
<i aria-hidden="true" class="ig-pair__ln"></i>
<span aria-hidden="true" class="ig-lt ig-lt--rv">{MARK}</span>
</div>
</div>
</section>
'''
def definition(p):
    return f'''<section class="ig-def">
<div class="ps-w">
<h2 class="ig-eb">{p['q']}</h2>
<p class="ig-def__p">{p['a']}</p>
</div>
</section>
'''
def head(h2,intro=None,eb=None):
    e=f'<span class="ig-eb">{eb}</span>' if eb else ''
    i=f'<p class="ig-intro">{intro}</p>' if intro else ''
    return f'<div class="ig-head ig-rv"><div>{e}<h2 class="ig-h2">{h2}</h2></div>{i}</div>'
def story(s,logo,dark=False):
    pts=''.join(f'<li><button aria-pressed="{"true" if i==0 else "false"}" data-p="{i+1}" type="button"><i>{ic(k)}</i><b>{t}</b><span>{d}</span></button></li>' for i,(k,t,d) in enumerate(s['points']))
    rows=''
    for t,txt,dp,tagt in s['log']:
        tg=f'<em>{tagt}</em>' if tagt else ''
        at=f' data-p="{dp}"' if dp else ''
        rows+=f'<div class="ig-win__r{"" if dp else " keep"}"{at}><time>{t}</time><span>{txt}</span>{tg}</div>\n'
    return f'''<section class="ig-sec ig-acc ig-story">
<div class="ps-w">
{head(s['h2'],s['intro'])}
<div class="ig-acc__g">
<ol class="ig-pr ig-rv">
{pts}
</ol>
<div class="ig-pol ig-rv" style="--d:1">
<i aria-hidden="true" class="ig-ph" style="background-image:url(assets/dw/{s['photo']}.jpg)"></i>
<div aria-hidden="true" class="ig-win ig-win--tl">
<div class="ig-win__h"><span class="ig-dots"><i></i><i></i><i></i></span><span class="ig-win__t"><i>{lg(logo)}</i>{s['win']}</span><span class="ig-win__s mut">Today</span></div>
{rows}</div>
</div>
</div>
</div>
</section>
'''
def guards(s):
    cards=''.join(f'<article class="ig-g ig-rv" style="--d:{i%3}"><i>{ic(k)}</i><b>{t}</b><span>{d}</span></article>' for i,(k,t,d) in enumerate(s['cards']))
    return f'''<section class="ig-sec ig-guard dark">
<div class="ps-w">
{head(s['h2'],None,s['eb'])}
<div class="ig-grd">{cards}</div>
</div>
</section>
'''
def table(s):
    hd=''.join(f'<span role="columnheader">{h}</span>' for h in s['cols'])
    rows=''.join(f'<div class="ig-fr ig-rv" role="row" style="--d:{i}">'+''.join(f'<span data-l="{s["cols"][j]}" role="cell">{c}</span>' for j,c in enumerate(r))+'</div>\n' for i,r in enumerate(s['rows']))
    return f'''<section class="ig-sec ig-run dark">
<div class="ps-w">
{head(s['h2'],s['intro'])}
<div class="ig-flow ig-flow--3" role="table">
<div class="ig-flow__h" role="row">{hd}</div>
{rows}</div>
</div>
</section>
'''
def access(s):
    cols=''.join(f'<div><h3>{ic(k)}{t}</h3><ul>'+''.join(f'<li>{x}</li>' for x in items)+'</ul></div>' for k,t,items in s['cols'])
    sol=''
    if s.get('sol'):
        links=''.join(f'<a class="ig-sl" href="{h}"><b>{t}</b><span>{d}</span>{ARROW}</a>' for h,t,d in s['sol'][1])
        sol=f'<div class="ig-sol ig-rv"><span class="ig-eb">{s["sol"][0]}</span>{links}</div>'
    return f'''<section class="ig-sec ig-access">
<div class="ps-w">
{head(s['h2'],None,s['eb'])}
<div class="ig-axs ig-rv">{cols}<p class="ig-axs__f"><span>{s['by'][0]}</span><b>{s['by'][1]}</b></p></div>
{sol}
</div>
</section>
'''
def close(p):
    c=p['close'];L=c['labels']
    return f'''<section class="ig-close dark">
<i aria-hidden="true" class="ig-close__grid"></i>
<div class="ps-w">
<h2 class="ig-rv">{c['h2']}<span class="fs">.</span></h2>
<div aria-hidden="true" class="ig-cd ig-rv" style="--d:1">
<svg viewBox="0 0 1000 470"><defs><linearGradient gradientUnits="userSpaceOnUse" id="ig-gc" x1="0" x2="0" y1="112" y2="190"><stop offset="0" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#fff" stop-opacity=".5"/></linearGradient></defs>
<g class="ig-tr"><path d="M500 112V190" stroke="url(#ig-gc)"/><path d="M400 290H312"/><path d="M312 290Q300 290 300 278V122Q300 110 288 110H218"/><path d="M312 290Q300 290 300 302V388Q300 400 288 400H218"/><path d="M600 290H688"/><path d="M688 290Q700 290 700 278V122Q700 110 712 110H782"/><path d="M688 290Q700 290 700 302V388Q700 400 712 400H782"/></g>
<g class="ig-slow"><path d="M400 290H312Q300 290 300 278V122Q300 110 288 110H218" pathLength="100"/><path d="M400 290H312Q300 290 300 302V388Q300 400 288 400H218" pathLength="100" style="--pd:4.5s"/><path d="M600 290H688Q700 290 700 278V122Q700 110 712 110H782" pathLength="100" style="--pd:2.2s"/><path d="M600 290H688Q700 290 700 302V388Q700 400 712 400H782" pathLength="100" style="--pd:6.7s"/></g>
<path class="ig-in" d="M500 112V190" pathLength="100"/>
<g class="ig-orb"><rect height="200" pathLength="100" rx="54" width="200" x="400" y="190"/><rect class="g" height="200" pathLength="100" rx="54" width="200" x="400" y="190"/></g>
<g class="ig-pt"><circle cx="500" cy="116" r="4"/></g></svg>
<span class="ig-chip ig-chip--gh" style="left:50%;top:12.8%;--s:10cqw">{lg(p['logo'])}</span>
<span class="ig-chip" style="left:50%;top:61.7%;--s:20cqw">{MARK}</span>
<span class="ig-lab ig-lab--l" style="left:21.8%;top:23.4%">{L[0]}</span><span class="ig-lab ig-lab--l" style="left:21.8%;top:85.1%">{L[1]}</span><span class="ig-lab ig-lab--r" style="left:78.2%;top:23.4%">{L[2]}</span><span class="ig-lab ig-lab--r" style="left:78.2%;top:85.1%">{L[3]}</span>
</div>
<div class="ig-close__c ig-rv" style="--d:2"><a class="ig-btn ig-btn--w" href="#">Start free {ARROW}</a><a class="ig-btn ig-btn--od" href="{c['next'][0]}">{c['next'][1]}</a></div>
</div>
</section>
'''

GITHUB=dict(file='integrations-github',name='GitHub',logo='github',tool='Branches, draft pull requests, comments',
 h1='Your next reviewer is already in your pull requests',
 lede='Revolte reads your repositories, works in its own sandbox, and delivers every change as a GitHub pull request with tests, checks and reasoning attached. It never merges on its own, and your branch protections apply as usual.',
 card=dict(title='payments-api',status='Draft pull request',big='#1182',sub='revolte/pay-412-split-capture',rows=[
  ('Commits','Change, tests, contract updates',False),('Your CI','All checks pass',True),('Attached','Reasoning, test results, open questions',False),('Review','Requested from code owners',False),('Merge','By a person',False)]),
 q='How does Revolte work with GitHub?',
 a='Revolte connects to your GitHub organisation, reads the repositories you choose, and delivers every code change as a branch and a pull request for your normal review. It never merges on its own, respects your branch protections, and attaches tests, checks and reasoning to every pull request it opens.',
 close=dict(h2='Connect a repository. <br/>Get your first pull request',labels=['Branches','Checks','Pull requests','Comments'],next=('integrations-jira.html','See Jira')))
GITHUB['body']=lambda p:(story(dict(h2='A run, seen from GitHub.',intro='What shows up in your repository, step by step.',photo='g2',win='payments-api · activity',
  points=[('branch','Its own branch, every time','Revolte never commits to main or to anyone else\'s branch.'),
          ('check','Your CI decides','Your existing checks run on Revolte\'s branches like any other.'),
          ('doc','Drafts with context','Every pull request explains the why, shows the evidence and flags open questions.'),
          ('chat','Responds to review','Comments on the pull request can be addressed with follow-up commits.')],
  log=[('09:14','Branch <b>revolte/pay-412-split-capture</b> created from main','1',None),
       ('11:02','4 commits pushed: change, tests, contract updates','1',None),
       ('11:05','Your CI runs on the branch: all checks pass','2',None),
       ('11:06','Draft pull request <b>#1182</b> opened, with reasoning, test results and open questions','3',None),
       ('11:06','Review requested from code owners','3',None),
       ('14:20','Reviewer asks for a change. Revolte pushes a follow-up commit','4',None),
       ('15:02','Approved and merged by a person',None,'Human merge')]),p['logo'])
 +guards(dict(eb='Guardrails',h2='Your GitHub rules still apply. <br class="ig-br"/>All of them.',cards=[
  ('lock','Branch protection','Protected branches stay protected. Revolte works on its own branches only.'),
  ('users','Required reviews','Pull requests need the same approvals as anyone else\'s.'),
  ('check','Required checks','Merges wait for your CI and status checks.'),
  ('folder','Repository scope','Revolte sees only the repositories you select.'),
  ('tag','Attributed writes','Every commit and comment is clearly attributed to Revolte.'),
  ('list','On the record','Each run\'s GitHub actions are logged in its audit trail.')]))
 +access(dict(eb='Access',h2='What Revolte reads <br class="ig-br"/>and writes in GitHub.',cols=[
  ('eye','Reads',['Repositories you select','Branches, pull requests and review comments','Check and CI results','Dependency manifests, for SBOMs']),
  ('pen','Writes',['Branches named revolte/…','Commits to its own branches','Draft pull requests and comments']),
  ('play','Can start a workflow',['Scheduled runs on chosen repositories','On-demand runs from the console or CLI'])],
  by=('Writes made by','A bot identity scoped to the run'),
  sol=('Solutions that use GitHub most',[('solutions-forward-engineering.html','Forward engineering','Features, fixes, API and pipeline changes'),
       ('solutions-quality-engineering.html','Quality engineering','Tests committed to pull requests'),
       ('solutions-fleet-operations.html','Fleet operations','One pull request per repository, estate-wide')]))))

JIRA=dict(file='integrations-jira',name='Jira',logo='jira',tool='Comments, status updates, new stories',
 h1='Move a ticket. <br class="ig-br"/>Start the work',
 lede='With Revolte connected, a Jira status change can start a workflow: refine an epic, build a story, fix a defect. Progress and results come back to the same issue, with links to the evidence, so nobody has to leave Jira to follow the work.',
 card=dict(title='Jira issue',status='In review',big='PAY-412',sub='Story',rows=[
  ('Status change','Ready for development',False),('Revolte starts','Story to PR',False),('Plan','Approved by tech lead',True),('Written back','PR #1182 opened, evidence linked',False),('Open questions','1, for the ticket owner',False)]),
 q='How does Revolte work with Jira?',
 a='Revolte connects to Jira so that ticket changes can start AI workflows, such as a story moving to Ready or a defect being assigned. It reads the ticket and its context, then writes progress, results and evidence links back to the same issue, so the team follows the work where it already lives.',
 close=dict(h2='Move your first ticket. <br/>Watch it get built',labels=['Issues','Status','Comments','Evidence links'],next=('integrations-figma.html','See Figma')))
JIRA['body']=lambda p:(table(dict(h2='Status changes that start work.',intro='Your workflow already has the triggers.',cols=['When a ticket…','Revolte starts','And writes back'],rows=[
  ('Epic reaches Ready for refinement','Requirement grooming','Stories with acceptance criteria and linked components, after approval'),
  ('Story reaches Ready for development','Full stack feature development','A pull request link, test results and open questions'),
  ('Defect is assigned','Triage and defect resolution','Reproduction result, root cause and the fix pull request'),
  ('Support ticket is assigned','Production support','A resolution record, or an escalation with context'),
  ('Ticket on an API or data component','API or data pipeline development','Consumer impact and verification results')]))
 +story(dict(h2='Written back to the issue.',intro='Follow the work without leaving Jira.',photo='g2',win='PAY-412 · activity',
  points=[('chat','Progress comments','When a run starts, waits for approval and finishes.'),
          ('swap','Status updates','The ticket moves as the work moves, as you configure.'),
          ('link','Evidence links','Pull requests, test results and run records, one click away.'),
          ('ask','Questions, not guesses','Anything unclear comes back as a comment for the ticket owner.')],
  log=[('09:12','Status → <b>Ready for development</b>','2',None),
       ('09:13','Revolte: Story to PR started. Plan ready for approval','1',None),
       ('09:31','Plan approved by tech lead',None,'Approved'),
       ('13:40','Revolte: PR <b>#1182</b> opened · evidence linked · 1 open question','1 3 4',None),
       ('13:41','Status → <b>In review</b>','2',None)]),p['logo'])
 +access(dict(eb='Access',h2='What Revolte reads <br class="ig-br"/>and writes in Jira.',cols=[
  ('eye','Reads',['Issues, epics and their fields','Status and components','Linked designs and pull requests']),
  ('pen','Writes',['Comments with evidence links','Status updates you configure','New stories, after approval']),
  ('play','Can start a workflow',['Status changes you choose, per project'])],
  by=('Writes made by','A bot identity scoped to the run'))))


# ---- v236: components shared by all six pages ----
def access(s,p=None):
    """Access on the Solutions 'Under the hood' layout: photo background and large rows."""
    logo=CUR['logo']
    rows=''.join(f'<div class="ig-ar ig-rv" style="--d:{i}"><b>{t}</b><ul>'+''.join(f'<li>{x}</li>' for x in items)+'</ul></div>' for i,(k,t,items) in enumerate(s['cols']))
    rows+=f'<div class="ig-ar ig-ar--by ig-rv" style="--d:{len(s["cols"])}"><b>{s["by"][0]}</b><ul><li>{s["by"][1]}</li></ul></div>'
    rel=''
    if s.get('sol'):
        rel='<div class="ps-rel"><span class="ps-mono">'+s['sol'][0]+'</span>'+''.join(f'<a href="{h}"><b>{t} →</b><span>{d}</span></a>' for h,t,d in s['sol'][1])+'</div>'
    return f"""<section class="ps-under x-dark dark ig-access">
<div aria-hidden="true" class="x-ph" style="background-image:url(assets/dw/ig-{logo}-d.jpg)"></div>
<div class="ps-w">
<span class="ps-mono ps-eb">{s['eb']}</span><h2 class="ps-h2">{s['h2']}</h2>
<div class="ps-rows ig-arows">{rows}</div>
{rel}
</div>
</section>
"""
def table(s):
    n=len(s['cols'])
    hd=''.join(f'<span role="columnheader">{h}</span>' for h in s['cols'])
    rows=''.join(f'<div class="ig-fr ig-rv" role="row" style="--d:{i}">'+''.join(f'<span data-l="{s["cols"][j]}" role="cell">{c}</span>' for j,c in enumerate(r))+'</div>\n' for i,r in enumerate(s['rows']))
    return f"""<section class="ig-sec ig-run dark">
<div class="ps-w">
{head(s['h2'],s.get('intro'),s.get('eb'))}
<div class="ig-flow ig-flow--{n}" role="table">
<div class="ig-flow__h" role="row">{hd}</div>
{rows}</div>
</div>
</section>
"""
def guards(s):
    lt=s.get('light')
    cards=''.join(f'<article class="ig-g ig-rv" style="--d:{i%3}"><i>{ic(k)}</i><b>{t}</b><span>{d}</span></article>' for i,(k,t,d) in enumerate(s['cards']))
    return f"""<section class="ig-sec ig-guard {'ig-guard--lt' if lt else 'dark'}">
<div class="ps-w">
{head(s['h2'],s.get('intro'),s.get('eb'))}
<div class="ig-grd">{cards}</div>
</div>
</section>
"""
OKI='<svg aria-hidden="true" viewBox="0 0 16 16"><path d="m4 8.3 2.6 2.6L12 5.400"/></svg>'
NOI='<svg aria-hidden="true" viewBox="0 0 16 16"><path d="m5 5 6 6M11 5l-6 6"/></svg>'
WIRE='<span class="igv-wf"><i class="t"></i><i class="f"></i><i class="f"></i><i class="b"></i></span>'
SV={
'figma':[
 f'<div class="igv-c igv-ref"><div class="igv-hd">{lg("figma")}Checkout · frame</div><div class="igv-ref__g">{WIRE}<ul class="igv-ck"><li>{OKI}Empty state</li><li>{OKI}Error state</li><li>{OKI}Success state</li><li>{OKI}Pay disabled until valid</li></ul></div></div>',
 '<div class="igv-c igv-code"><div class="igv-hd"><i class="igv-dot"></i>Checkout.tsx</div><pre><span class="ln"><em>&lt;Checkout&gt;</em></span><span class="ln">  <em>&lt;CardInput</em> <u>state</u>=<s>{state}</s><em>/&gt;</em></span><span class="ln">  <em>&lt;ErrorText</em> <u>when</u>=<s>"invalid"</s><em>/&gt;</em></span><span class="ln">  <em>&lt;PayButton</em> <u>disabled</u>=<s>{!valid}</s><em>/&gt;</em></span><span class="ln"><em>&lt;/Checkout&gt;</em></span></pre></div>',
 f'<div class="igv-c igv-pr"><div class="igv-hd">{lg("github")}#1182 · Draft pull request</div><div class="igv-pr__lk">{lg("figma")}<span>Linked frame<b>Checkout</b></span></div><div class="igv-pr__cmp"><span><em>Design</em>{WIRE}</span><span><em>Built</em>{WIRE}</span></div><div class="igv-ok">{OKI}Matches the frame</div></div>',
 f'<div class="igv-c igv-a11"><div class="igv-hd"><i class="igv-dot"></i>Accessibility checks</div><ul class="igv-ck igv-ck--r"><li>{OKI}Colour contrast<b>Pass</b></li><li>{OKI}Labels on inputs<b>Pass</b></li><li>{OKI}Focus order<b>Pass</b></li><li>{OKI}Screen reader names<b>Pass</b></li></ul><div class="igv-bar"><i></i></div></div>'],
'mcp':[
 f'<div class="igv-c igv-al"><div class="igv-hd"><i class="igv-dot"></i>incident-management · allowlist</div><ul class="igv-ck igv-ck--r"><li>{OKI}datadog<b>read</b></li><li>{OKI}slack<b>post</b></li><li>{OKI}deploy-api<b>rollback</b></li><li class="no">{NOI}anything else<b>not reachable</b></li></ul></div>',
 '<div class="igv-c igv-tok"><div class="igv-hd"><i class="igv-dot"></i>Credential · run-2041</div><code>scope: datadog.read, slack.post</code><div class="igv-tok__t"><span>Issued at run start</span><span>Expires with the run</span></div><div class="igv-bar igv-bar--dn"><i></i></div></div>',
 '<div class="igv-c igv-gate"><div class="igv-hd"><i class="igv-dot igv-dot--w"></i>Approval needed</div><b class="igv-gate__a">deploy-api · rollback</b><span class="igv-gate__w">Write action. Waiting for the incident commander.</span><div class="igv-gate__b"><i>Approve</i><i>Decline</i></div></div>',
 '<div class="igv-c igv-log"><div class="igv-hd"><i class="igv-dot"></i>Run audit trail</div><ol><li><time>11:02</time>datadog.read<b>200</b></li><li><time>11:03</time>slack.post<b>200</b></li><li><time>11:05</time>rollback approved<b>ok</b></li><li><time>11:06</time>deploy-api.rollback<b>200</b></li></ol></div>']}
def steps(s):
    it='';v=SV.get(CUR['logo'])
    n=len(s['steps'])
    for i,(lab,t,d,tag) in enumerate(s['steps']):
        l=f'<span class="ig-st__l">{lab}</span>' if lab else ''
        g=f'<em>{tag}</em>' if tag else ''
        arr=f'<i aria-hidden="true" class="ig-fs__ar">{ARROW}</i>' if i<n-1 else ''
        vis=f'<div aria-hidden="true" class="ig-fs__v"><i class="ig-ph" style="background-image:url(assets/dw/ig-{CUR["logo"]}.jpg)"></i>{v[i]}</div>' if v else ''
        it+=f'<li class="ig-fs ig-rv" style="--d:{i}">{vis}{arr}<div class="ig-fs__t">{l}<b>{t}</b><span>{d}</span>{g}</div></li>'
    return f"""<section class="ig-sec ig-steps ig-steps--v">
<div class="ps-w">
{head(s['h2'],s.get('intro'),s.get('eb'))}
<ol class="ig-fsg" style="--n:{n}">{it}</ol>
</div>
</section>
"""
WV={
'aws':[
 '<div class="w-acct"><span class="w-cap">Your AWS account</span><div class="w-vpc"><span class="w-cap">Your VPC · your IAM policies · your region</span><div class="w-sbx"><span><i></i>run-2042<em>running</em></span><span><i></i>run-2043<em>running</em></span><span class="gone"><i></i>run-2041<em>destroyed at run end</em></span></div></div><div class="w-gov"><span>Approvals</span><span>Audit trail</span><span>Same as Revolte Cloud</span></div></div>',
 '<div class="w-wa"><div class="w-hd"><span>Pillar scorecard</span><em>Example</em></div>'+''.join(f'<div class="w-p"><span>{n}</span><i style="--v:{v}%"></i><b>{t}</b></div>' for n,v,t in [('Security',72,'8 findings'),('Reliability',64,'11 findings'),('Cost',58,'14 findings'),('Performance',81,'5 findings'),('Operations',69,'9 findings')])+'<div class="w-p w-p--x"><span>Sustainability</span><i></i><b>Evidence thin · flagged</b></div></div>',
 '<div class="w-cost"><div class="w-hd"><span>Spend on a right-sized service</span><em>Example</em></div><div class="w-ch">'+''.join(f'<i style="--h:{h}%"{" class=a" if k>5 else ""}></i>' for k,h in enumerate([92,95,90,94,93,91,64,61,63,60,62,61]))+'<span class="w-mk">Change applied</span><span class="w-win">Full window measured</span></div><div class="w-flow"><span>Change as code</span><span>Approved</span><span>Applied by your pipeline</span><span class="ok">Saving reported</span></div></div>']}
def journey(s):
    v=SV[CUR['logo']];n=len(s['steps'])
    st='';seg='';vw=''
    for i,(lab,t,d,tag) in enumerate(s['steps']):
        num,word=lab.split(' · ')
        on=' on' if i==0 else ''
        st+=f'<li class="ig-js{on}" data-j="{i}"><span class="ig-js__l"><i>{int(num):02d}</i>{word}</span><h3>{t}</h3><p>{d}</p></li>'
        seg+=f'<li class="{"on" if i==0 else ""}" data-j="{i}"><b>{int(num):02d}</b>{word}</li>'
        vw+=f'<div class="ig-jv ig-fs in seen{on}" data-j="{i}">{v[i]}</div>'
    w=s['win']
    return f"""<section class="ig-sec ig-jrs">
<div class="ps-w">
{head(s['h2'],s.get('intro'),s.get('eb'))}
<div class="ig-jr">
<ol class="ig-jss">{st}</ol>
<div class="ig-jp"><i aria-hidden="true" class="ig-ph" style="background-image:url(assets/dw/ig-{CUR['logo']}.jpg)"></i>
<div aria-hidden="true" class="ig-jw"><div class="ig-jw__h"><span class="ig-dots"><i></i><i></i><i></i></span><span class="ig-jw__t"><b>{w[0]}</b><small>{w[1]}</small></span></div>
<ol class="ig-jg">{seg}</ol><div class="ig-jvs">{vw}</div></div>
</div>
</div>
</div>
</section>
"""
def ways(s):
    tabs='';pans=''
    v=WV.get(CUR['logo'],[])
    for i,(lab,t,d,(href,lt),pts) in enumerate(s['ways']):
        li=''.join(f'<li>{OKI}<span><b>{a}</b> {b}</span></li>' for a,b in pts)
        on='true' if i==0 else 'false'
        tabs+=f'<button aria-selected="{on}" class="ig-tb" data-t="{i}" role="tab" type="button"><span class="ig-tb__l">{lab}</span><i class="ig-tb__p"></i></button>'
        vis=f'<div aria-hidden="true" class="ig-tp__v"><i class="ig-ph" style="background-image:url(assets/dw/ig-{CUR["logo"]}-d.jpg)"></i>{v[i]}</div>' if i<len(v) else ''
        pans+=f'<div class="ig-tp{" on" if i==0 else ""}" data-t="{i}" role="tabpanel"><div class="ig-tp__c"><h3>{t}</h3><p>{d}</p><ul>{li}</ul><a href="{href}">{lt} {ARROW}</a></div>{vis}</div>'
    return f"""<section class="ig-sec ig-wys dark">
<div class="ps-w">
{head(s['h2'],s.get('intro'),s.get('eb'))}
<div class="ig-wt ig-rv" style="--d:1"><div class="ig-tbr" role="tablist">{tabs}</div><div class="ig-tps">{pans}</div></div>
</div>
</section>
"""
def panel(s):
    rows=''.join(f'<div class="ig-win__r" style="--i:{i}"><span>{a}</span><b>{b}</b></div>' for i,(a,b) in enumerate(s['rows']))
    return f"""<section class="ig-sec ig-panel">
<div class="ps-w">
<div class="ig-panel__g">
<div class="ig-rv"><span class="ig-eb">{s['eb']}</span><h2 class="ig-h2">{s['h2']}</h2><p class="ig-intro">{s['p']}</p></div>
<div class="ig-pol ig-stage2 ig-rv" style="--d:1">
<i aria-hidden="true" class="ig-ph" style="background-image:url(assets/dw/ig-{CUR['logo']}-d.jpg)"></i>
<div aria-hidden="true" class="ig-win ig-win--card">
<div class="ig-win__h"><span class="ig-dots"><i></i><i></i><i></i></span><span class="ig-win__t"><i>{lg(CUR['logo'])}</i>{s['win']}</span><span class="ig-win__s">{s['status']}</span></div>
{rows}
</div>
</div>
</div>
</div>
</section>
"""
BY_IAC=('Writes made by','Changes go through your infrastructure-as-code pipeline')
FIGMA=dict(file='integrations-figma',name='Figma',logo='figma',tool='Linked frames and specs, read-only',
 h1='What was designed <br class="ig-br"/>is what gets built',
 lede='Link a Figma frame to a story and Revolte reads it as context, so acceptance criteria describe the real design and interface code follows it. The connection is read-only: Revolte never edits your files.',
 card=dict(title='Figma frame',status='Read-only',big='Linked frame',sub='context for the run',rows=[
  ('Refine','Acceptance criteria describe the frame',False),('Build','Interface code follows the design',False),('Review','Pull request links the frame',False),('Check','Accessibility checks before release',False),('Writes','None. Figma is never changed',True)]),
 q='How does Revolte use Figma?',
 a='Revolte connects to Figma in read-only mode. When a story links to a Figma frame, the design becomes part of the context for planning and implementation, so acceptance criteria and interface code reflect what was designed. Revolte never edits your Figma files.',
 close=dict(h2='Link a frame. <br/>Ship the design as drawn',labels=['Frames','Specs','Acceptance criteria','Interface code'],next=('integrations-aws.html','See AWS')))
FIGMA['body']=lambda p:(steps(dict(h2='From frame to pull request.',intro='The design shapes every step after it.',steps=[
  (None,'Refine','Acceptance criteria describe the states and flows shown in the frame, not someone\'s memory of it.','Requirement grooming'),
  (None,'Build','Interface code follows the layout and components in the design.','Full stack · Mobile'),
  (None,'Review','The pull request links the frame it was built from, so reviewers can compare.','Every interface change'),
  (None,'Check','Accessibility checks run on the built interface before release.','Accessibility testing')]))
 +guards(dict(eb='Read-only, always',h2='Your design files stay yours.',intro='Revolte reads the frames linked to the work it\'s doing. It never edits, comments on or reorganises your Figma files.',cards=[
  ('link','Only linked frames','Designs attached to a ticket or story, not your whole workspace.'),
  ('lock','No writes','Figma is never changed by a run.'),
  ('check','Used for the run','Design context is used during the run it was linked to.')]))
 +access(dict(eb='Access',h2='What Revolte reads in Figma.',cols=[
  ('eye','Reads',['Frames linked to a ticket or story','Specs and annotations on those frames']),
  ('pen','Writes',['Nothing. Figma is never changed']),
  ('play','Can start a workflow',['None. Design is context, not a trigger'])],by=('Writes made by','No writes'))))

AWS=dict(file='integrations-aws',name='AWS',logo='aws',tool='Run in your account, review, find savings',cta2=('#','Book a demo'),
 h1='Run in your AWS account. <br class="ig-br"/>Improve it too',
 lede='Revolte can run its agent sandboxes inside your own AWS account, so code and execution stay under your controls. It can also review your AWS estate against the Well-Architected pillars, find and prove cost savings, and test resilience in windows you approve.',
 card=dict(title='AWS account',status='Read-only by default',big='Your account',sub='bring your own cloud',rows=[
  ('Sandboxes','One per run, destroyed when the run ends',False),('Network and identity','Your VPC and IAM rules',False),('Review','Well-Architected pillar scorecard',False),('Savings','Measured after a full window',True),('Changes','As code, applied after approval',False)]),
 q='How does Revolte work with AWS?',
 a='Revolte works with AWS in three ways. You can run Revolte\'s agent sandboxes in your own AWS account (bring your own cloud). Revolte can review your AWS estate against the Well-Architected pillars and find cost savings. And it can run resilience tests in approved windows. Access is read-only by default.',
 close=dict(h2='Get a Well-Architected baseline <br/>for your estate',labels=['Inventory','Cost and usage','Findings','Changes as code'],next=('integrations-google-cloud.html','See Google Cloud')))
AWS['body']=lambda p:(ways(dict(h2='Three ways Revolte uses AWS.',intro='Where it runs, what it reviews, what it saves.',ways=[
  ('Run Revolte in your account','Bring your own cloud','On Enterprise, Revolte Harness runs agent sandboxes inside your AWS account, under your VPC, IAM and data residency rules. Each run gets its own sandbox, which is destroyed when the run ends.',('harness.html','Deployment options'),
   [('Your network','Sandboxes run inside your controls.'),('Your identity rules','Access follows your IAM policies.'),('Same governance','Approvals and audit work exactly as in Revolte Cloud.')]),
  ('Well-Architected review','AWS Well-Architected review','Revolte inventories your accounts, evaluates them against each pillar\'s questions and maps every finding to the workload that carries it. You get a ranked remediation backlog, not a generic checklist.',('solutions-one-off-assessments.html','One-off assessments'),
   [('Pillar scorecard','Security, reliability, cost, performance, operations, sustainability.'),('Findings tied to workloads','So every item has an owner.'),('Gaps stated honestly','Where evidence is thin, the pillar is flagged rather than given a score.')]),
  ('Cost and resilience','Cost and resilience','FinOps workflows find right-sizing and waste, raise the change as infrastructure code for approval, and measure the real saving after a full window. Resilience workflows inject failure only inside windows you\'ve signed off.',('solutions-fleet-operations.html','Fleet operations'),
   [('Savings measured','Reported after the window, not estimated.'),('Changes as code','Applied through your infrastructure pipeline after approval.'),('Approved windows only','For any failure testing.')])]))
 +access(dict(eb='Access',h2='Read-only by default. <br class="ig-br"/>Changes only on approval.',cols=[
  ('eye','Reads',['Account and workload inventory','Configuration and utilisation','Cost and usage data']),
  ('pen','Writes',['Infrastructure changes as code, opened for review','Applied through your pipeline after approval']),
  ('play','Can start a workflow',['Cost anomaly alerts','Scheduled reviews'])],by=BY_IAC)))

GCP=dict(file='integrations-google-cloud',name='Google Cloud',logo='google-cloud',tool='Run in your project, verify savings',cta2=('#','Book a demo'),
 h1='Your Google Cloud project, <br class="ig-br"/>your rules',
 lede='Run Revolte\'s agent sandboxes inside your own Google Cloud project for full control over where code is processed. Then let Revolte find and prove cost savings and test resilience, all with read-only access unless you approve a change.',
 card=dict(title='Google Cloud project',status='Read-only by default',big='Your project',sub='bring your own cloud',rows=[
  ('Agent sandboxes','One sandbox per run',False),('Code checkout and tests','Inside the sandbox',False),('Network access','Your VPC and firewall rules',False),('Identity','Your IAM policies and service accounts',False),('Approvals and audit trail','The same as Revolte Cloud',True)]),
 q='How does Revolte work with Google Cloud?',
 a='Revolte works with Google Cloud in two main ways. You can run Revolte\'s agent sandboxes in your own Google Cloud project (bring your own cloud), and Revolte can find and verify cost savings and run resilience tests in approved windows. Nothing changes in your project without approval.',
 close=dict(h2='Keep the work <br/>in your project',labels=['Inventory','Billing and usage','Savings','Changes as code'],next=('integrations-mcp.html','See MCP connections')))
GCP['body']=lambda p:(table(dict(h2='What runs where.',intro='With BYOC, the work happens in your project.',cols=['Part of a run','Where it happens with BYOC on Google Cloud'],rows=[
  ('Agent sandboxes','Your Google Cloud project, one sandbox per run'),('Code checkout and tests','Inside the sandbox, in your project'),('Network access','Governed by your VPC and firewall rules'),('Identity','Your IAM policies and service accounts'),('Approvals and audit trail','The same as Revolte Cloud')]))
 +guards(dict(light=True,eb='Optimise and test',h2='Lower costs you can prove. <br class="ig-br"/>Recovery you\'ve tested.',cards=[
  ('check','Cost optimisation','Right-sizing and waste found from utilisation, changes raised as infrastructure code, and savings measured after a full window.'),
  ('swap','Resilience testing','Failure injected against your recovery objectives, during agreed test windows only.'),
  ('lock','Read-only by default','Nothing changes without a named person\'s approval.')]))
 +access(dict(eb='Access',h2='What Revolte reads and <br class="ig-br"/>changes in Google Cloud.',cols=[
  ('eye','Reads',['Project inventory','Configuration and utilisation','Billing and usage data']),
  ('pen','Writes',['Proposed infrastructure changes, as reviewable code','Nothing applied without approval']),
  ('play','Can start a workflow',['Cost anomaly alerts','Scheduled reviews'])],by=BY_IAC)))

MCP=dict(file='integrations-mcp',name='MCP connections',logo='mcp',tool='Observability, chat, ITSM, internal tools',
 h1='Connect any tool. <br class="ig-br"/>Keep every call on record',
 lede='Beyond its native integrations, Revolte connects to observability, chat, ticketing, ITSM and your own internal systems through MCP, the open Model Context Protocol. You decide which tools each workflow can use and what it may do with them, and every call is logged.',
 card=dict(title='MCP connection',status='On the allowlist',big='Any tool',sub='Model Context Protocol',rows=[
  ('Declare','Allowlist per workflow',False),('Scope','Credentials per run',False),('Gate','Approval for risky actions',False),('Record','Every call logged',True)]),
 q='What is MCP, and how does Revolte use it?',
 a='MCP, the Model Context Protocol, is an open standard for connecting AI agents to tools and data. Revolte uses MCP to connect workflows to tools beyond its native integrations, such as observability, chat, ticketing, ITSM and your internal systems, with per-workflow allowlists, scoped credentials and every call recorded.',
 close=dict(h2='Connect the rest <br/>of your stack',labels=['Observability','Chat','Trackers','Internal systems'],next=('integrations.html','Back to all integrations')))
MCP['body']=lambda p:(journey(dict(win=('MCP call · deploy-api','incident-management · run 2041'),h2='How an MCP call is governed.',intro='Open to any tool. Never open-ended.',steps=[
  ('1 · Declare','Allowlist per workflow','Each workflow lists the tools and actions it may use. Nothing else is reachable.',None),
  ('2 · Scope','Credentials per run','Access is issued for the run and expires with it.',None),
  ('3 · Gate','Approval for risky actions','Write actions can require a named approver before they run.',None),
  ('4 · Record','Every call logged','Each request and response is part of the run\'s audit trail.',None)]))
 +table(dict(eb='What teams connect',h2='Common MCP connections, by job.',cols=['Category','Examples','What workflows do with them','Used in'],rows=[
  ('Observability','Datadog, Grafana, New Relic','Read alerts, traces, logs and deployments','Incidents, defect triage, performance'),
  ('Chat','Slack, Microsoft Teams','Post run updates and approval requests to invited channels','Any workflow'),
  ('Trackers','Linear, Azure Boards','Read issues, post progress and evidence','Planning, features, defects'),
  ('ITSM and incidents','ServiceNow, PagerDuty','Read incidents, write notes and change records','Incidents, support, release records'),
  ('Security scanners','Your SAST, DAST and dependency tools','Read findings, re-scan to verify fixes','Security remediation'),
  ('Internal systems','Deploy APIs, feature flags, service catalogues','Whatever you expose, within the allowlist','Workflows you build')]))
 +panel(dict(eb='Your own tools',h2='Make internal systems <br class="ig-br"/>available to workflows.',p='Wrap an internal API in an MCP server, register it once, and it becomes available to the workflows you allow, with the same allowlists, approvals and audit trail as everything else.',
  win='deploy-api',status='MCP server',rows=[('tool','deploy-api'),('actions','status (read), rollback (write)'),('allowed in','incident-management'),('approval','rollback → incident commander'),('audit','every call recorded')])))

CUR=None
PAGES=[GITHUB,JIRA,FIGMA,AWS,GCP,MCP]
def build(p):
    global MARK,CUR
    CUR=p
    doc=BS(open(f"{ROOT}/src/ps5-base/{p['file']}.html").read(),'html.parser')
    main=doc.find('main');main['id']='p-integrations'
    main['class']=[c for c in main.get('class',[]) if c not in('ps5','ig','ig-sub')]+['ps5','ig','ig-sub','ig-'+p['logo']]
    for href,after in(('css/ps5.css','css/rv.css'),('css/intg.css','css/ps5.css')):
        if not doc.find('link',href=href): doc.find('link',href=after).insert_after(doc.new_tag('link',rel='stylesheet',href=href))
    path=str(doc.select_one('#nav .logo svg').find('path'))
    MARK=f'<svg aria-hidden="true" viewBox="1.4 2 27.4 17" fill="none">{path}</svg>'
    faq=str(main.select_one('section.pg-faq'))
    body=hero(p)+definition(p)+p['body'](p)+faq+'\n'+close(p)
    main.clear();main.append(BS(SPRITE+'\n'+body,'html.parser'))
    html=str(doc)
    if 'pg-faq .q button' not in html: html=html.replace('</body>','\n'.join(FAQJS)+'\n</body>')
    if 'js/intg.js' not in html: html=html.replace('</body>','<script src="js/intg.js"></script>\n</body>')
    open(f"{ROOT}/{p['file']}.html",'w').write(html);print(p['file']+'.html built')
if __name__=='__main__':
    for p in PAGES: build(p)
