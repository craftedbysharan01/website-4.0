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
    OK=' class="ok"'
    rows=''.join(f'<div class="ig-win__r" style="--i:{i}"><span>{a}</span><b{OK if ok else ""}>{b}</b></div>' for i,(a,b,ok) in enumerate(p['card']['rows']))
    c=p['card']
    return f'''<section class="ig-hero">
<div class="ps-w">
<nav aria-label="Breadcrumb" class="ig-crumb"><a href="index.html">Home</a><span>/</span><a href="integrations.html">Integrations</a><span>/</span><span>{p['name']}</span></nav>
<div class="ig-hero__g">
<h1 class="ig-h1">{p['h1']}<span class="fs">.</span></h1>
<div class="ig-hero__r"><p class="ig-lede">{p['lede']}</p>
<div class="ig-ctas"><a class="ig-btn ig-btn--k" href="#">Start free {ARROW}</a><a class="ig-btn ig-btn--o" href="integrations.html">Back to all integrations</a></div></div>
</div>
<div class="ig-stage ig-rv">
<i aria-hidden="true" class="ig-ph" style="background-image:url(assets/dw/g7.jpg)"></i>
<div class="ig-tool"><span class="ig-tile">{lg(p['logo'])}</span><span><b>{p['name']}</b><em>{p['tool']}</em></span></div>
<i aria-hidden="true" class="ig-stage__ln"></i>
<div aria-hidden="true" class="ig-win ig-win--card">
<div class="ig-win__h"><span class="ig-dots"><i></i><i></i><i></i></span><span class="ig-win__t"><i>{lg(p['logo'])}</i>{c['title']}</span><span class="ig-win__s">{c['status']}</span></div>
<div class="ig-win__hd"><b>{c['big']}</b><code>{c['sub']}</code></div>
{rows}
</div>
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

PAGES=[GITHUB,JIRA]
def build(p):
    global MARK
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
