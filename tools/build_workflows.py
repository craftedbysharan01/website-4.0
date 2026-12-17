#!/usr/bin/env python3
"""Build workflows.html (the workflow library, a marketplace page).
Copy and catalogue follow the Workflows artifact (RUy3jyC33FH6HmazdkP33i); the catalogue lives in
src/workflow-library.json. Head, nav, footer, FAQ and JSON-LD come from src/wf-base/workflows.html.
Styles: css/wf.css. Script: js/wf.js. Do not hand-edit workflows.html."""
import re,json
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
ps=BS(open(ROOT+'/solutions-plan-and-specify.html').read(),'html.parser')
FAQJS=[str(s) for s in ps.find_all('script') if s.string and "pg-faq .q button" in s.string]
ARROW='<svg aria-hidden="true" class="wf-ar" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
LOGOS=json.load(open(ROOT+'/src/integration-logos.json'))
sym=''
for k,v in LOGOS.items():
    inner=re.sub(r'^<svg[^>]*>|</svg>$','',v)
    if k in('github','mcp'): inner=re.sub(r'fill="(#161614|black)"','fill="currentColor"',inner)
    if k=='aws': inner=inner.replace('fill="#252F3E"','fill="currentColor"')
    sym+=f'<symbol id="lg-{k}" viewBox="0 0 18 18">{inner}</symbol>'
SPRITE=f'<svg aria-hidden="true" class="rv-sprite" height="0" style="position:absolute" width="0">{sym}</svg>'
def lg(k): return f'<svg aria-hidden="true" class="wf-lg" viewBox="0 0 18 18"><use href="#lg-{k}"></use></svg>'
TOOL={'Jira':'jira','GitHub':'github','Figma':'figma','AWS':'aws','Google Cloud':'google-cloud','MCP tools':'mcp'}
IC={
'ps':'<path d="M8 4.500h8M8 4.500a1.500 1.500 0 0 0-1.500 1.500H5v14h14V6h-1.500A1.500 1.500 0 0 0 16 4.500M9 11h6M9 15h4"/>',
'fe':'<path d="m9 8-4 4 4 4M15 8l4 4-4 4"/>',
'qe':'<circle cx="12" cy="12" r="8.500"/><path d="m8.500 12.200 2.400 2.400 4.600-4.800"/>',
'nf':'<path d="M12 3.500 5 6.200v5.300c0 4.200 2.900 7.600 7 9 4.100-1.400 7-4.800 7-9V6.200Z"/><path d="m9.200 12 2 2 3.600-3.800"/>',
'mg':'<path d="M4 8h13M14 4.500 17.500 8 14 11.500M20 16H7M10 12.500 6.500 16l3.500 3.500"/>',
'fo':'<rect x="4" y="4" width="6.500" height="6.500" rx="1.200"/><rect x="13.500" y="4" width="6.500" height="6.500" rx="1.200"/><rect x="4" y="13.500" width="6.500" height="6.500" rx="1.200"/><rect x="13.500" y="13.500" width="6.500" height="6.500" rx="1.200"/>',
'ro':'<path d="M3.500 12h4l2.500-6 4 12 2.500-6h4"/>',
'oo':'<circle cx="11" cy="11" r="6.500"/><path d="m16 16 4 4M8.500 11h5M11 8.500v5"/>',
'ticket':'<path d="M4 8a1.500 1.500 0 0 1 1.500-1.500h13A1.500 1.500 0 0 1 20 8v2a2 2 0 0 0 0 4v2a1.500 1.500 0 0 1-1.500 1.500h-13A1.500 1.500 0 0 1 4 16v-2a2 2 0 0 0 0-4Z"/>',
'event':'<path d="M13 3.500 5.500 13.500H12l-1 7 7.500-10H12Z"/>',
'schedule':'<circle cx="12" cy="12" r="8.500"/><path d="M12 7.500V12l3 2"/>',
'manual':'<circle cx="12" cy="8.500" r="3.500"/><path d="M5 19.500c.8-3.200 3.600-5 7-5s6.200 1.800 7 5"/>',
'search':'<circle cx="11" cy="11" r="6.500"/><path d="m16 16 4.500 4.500"/>',
'ok':'<path d="m5 12.500 4.500 4.500L19 7.500"/>',
'ne':'<path d="M7 7h10v10"/><path d="M7 17 17 7"/>','chev':'<path d="m6 9 6 6 6-6"/>',
}
def ic(k,c='wf-ic'): return f'<svg aria-hidden="true" class="{c}" viewBox="0 0 24 24">{IC[k]}</svg>'
SOL=[('ps','Plan and specify'),('fe','Forward engineering'),('qe','Quality engineering'),('nf','Non-functional assurance'),('mg','Modernisation and migration'),('fo','Fleet operations'),('ro','Run and operate'),('oo','One-off assessments')]
ROLE=[('dev','Developers'),('qe','QA and test'),('sre','SRE and support'),('plat','Platform and DevOps'),('sec','Security and compliance'),('arch','Architects'),('data','Data engineers'),('lead','Engineering leaders'),('pm','Product owners')]
START=[('ticket','A ticket'),('event','A pipeline or system event'),('schedule','A schedule'),('manual','Started by a person')]
WITH=[('GitHub','GitHub'),('Jira','Jira'),('Figma','Figma'),('AWS','AWS'),('Google Cloud','Google Cloud'),('MCP','Other tools via MCP')]
W=json.load(open(ROOT+'/src/workflow-library.json'))
# every workflow with content in src/workflows/content.json has its own page (tools/build_wf_pages.py)
_sl=lambda t: re.sub(r'[^a-z0-9]+','-',t.lower().replace('optimization','optimisation').replace('rationalization','rationalisation')).strip('-')
# Partha (Dec 16): the library shows ONLY the templates in content.json, under their names there
_CN={_c['slug']:_c['name'] for _c in json.load(open(ROOT+'/src/workflows/content.json'))}
W=[dict(_w,t=_CN[_sl(_w['t'])]) for _w in W if _sl(_w['t']) in _CN]
DETAIL={_w['t']:'workflows-'+_sl(_w['t'])+'.html' for _w in W}

def esc(s): return s.replace('&','&amp;').replace('"','&quot;')
def tile(w):
    href=DETAIL.get(w['t'])
    a=f'href="{href}"' if href else f'href="#lib" data-pick="{esc(w["t"])}"'
    return f'<a class="wf-tile" {a} tabindex="-1"><i class="wf-tile__i">{ic(w["sol"])}</i><span><b>{w["t"]}</b><em>{w["solname"]}</em></span></a>'
def shelf():
    rows=[W[0::3],W[1::3],W[2::3]]
    out=''
    for i,r in enumerate(rows):
        t=''.join(tile(w) for w in r)
        out+=f'<div class="wf-shelf__r" style="--k:{i}"><div class="wf-shelf__t">{t}{t}</div></div>'
    return out
def card(w):
    # homepage "Start from a workflow template" card (.tcard.tpx): icon tile, title, description, round tool logos
    tools=''.join(f'<b title="{c}">{lg(TOOL[c])}<span class="wf-sr">{c}</span></b>' for c in w['chips'])
    href=DETAIL.get(w["t"])  # every card opens the workflow template page until each workflow has its own
    data=f'data-sol="{w["sol"]}" data-role="{w["role"]}" data-start="{w["start"]}" data-tools="{w["tools"]}" data-q="{esc(w["q"])}"'
    go=f'<span class="wf-tc__go" aria-hidden="true">{ic("ne")}</span>' if href else ''
    inner=(f'<div class="wf-tc__h"><span class="wf-tc__i" title="{w["solname"]}">{ic(w["sol"])}</span>{go}</div>'
           f'<div class="wf-tc__b"><h3>{w["t"]}</h3><p>{w["d"]}</p></div>'
           f'<span class="wf-tc__t">{tools}</span>')
    if href:
        return f'<a class="wf-card wf-tc wf-tc--open" {data} href="{href}">{inner}</a>'
    return f'<article class="wf-card wf-tc" {data}>{inner}</article>'
def groups():
    out=''
    for k,n in SOL:
        cs=''.join(card(w) for w in W if w['sol']==k)
        out+=cs
    return f'<div class="wf-grid">{out}</div>'
def opts(o,a): return f'<option value="">{a}</option>'+''.join(f'<option value="{v}">{t}</option>' for v,t in o)
def sel(i,label,o,a): return f'<label class="wf-sel"><span class="wf-sr">{label}</span><select aria-label="{label}" id="{i}">{opts(o,a)}</select>{ic("chev","wf-sel__c")}</label>'

doc=BS(open(ROOT+'/src/wf-base/workflows.html').read(),'html.parser')
for _sc in doc.find_all('script',type='application/ld+json'):
    _j=json.loads(_sc.string)
    for _g in _j.get('@graph',[]):
        if _g.get('@type')=='ItemList':
            _g['itemListElement']=[{'@type':'ListItem','position':i+1,'name':w['t'],'url':'https://revolte.ai/workflows/'+_sl(w['t'])} for i,w in enumerate(W)]
    _sc.string=json.dumps(_j,ensure_ascii=False)
main=doc.find('main');main['id']='p-workflows';main['class']=['pg','ax','ps5','wf']
for l in doc.find_all('link',href='css/parts-workflows.css'): l.decompose()
rv=doc.find('link',href='css/rv.css')
if not doc.find('link',href='css/ps5.css'): rv.insert_after(doc.new_tag('link',rel='stylesheet',href='css/ps5.css'))
if not doc.find('link',href='css/wf.css'): doc.find('link',href='css/ps5.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/wf.css'))
faq=str(main.select_one('section.pg-faq'))
tabs='<button aria-selected="true" data-s="" role="tab" type="button">All</button>'+''.join(f'<button aria-selected="false" data-s="{k}" role="tab" type="button">{n}</button>' for k,n in SOL)
chips=''.join(f'<button data-s="{k}" type="button">{ic(k)}{n}</button>' for k,n in SOL)

body=f'''{SPRITE}
<section class="wf-hero">
<i aria-hidden="true" class="wf-hero__bg" style="background-image:url(assets/dw/wf-hero.jpg)"></i>
<div class="ps-w wf-hero__in">
<h1 class="wf-h1">Start from a workflow <br class="wf-br"/>that already works<span class="fs">.</span></h1>
<p class="wf-lede">Pick a workflow for the job in front of you. Each comes with its triggers, approvals and exit paths already designed.</p>
<form class="wf-find" id="wf-find" role="search">
<div class="wf-find__bar"><label class="wf-find__f">{ic('search')}<span class="wf-sr">Search</span><input autocomplete="off" id="wf-hq" placeholder="Search" type="search"/></label>
<span class="wf-find__a"><button class="wf-btn wf-btn--k" type="submit">Browse the library {ARROW}</button><a class="wf-btn wf-btn--o" href="#wl-own">Build your own</a></span></div>
</form>
<div class="wf-chips" id="wf-chips">{chips}</div>
</div>
<div aria-hidden="true" class="wf-shelf wf-shelf--empty"></div>
</section>
<section class="wf-def">
<div class="ps-w wf-def__g">
<h2 class="wf-eb">What is an AI engineering workflow?</h2>
<p class="wf-def__p wf-rv">An AI engineering workflow is a defined sequence of agent steps, checks and human approvals that carries one engineering job from a trigger, such as a ticket or a schedule, to a reviewed result, such as a pull request or an evidence pack. In Revolte, each workflow declares what starts it, what it can touch, who approves it and how every run can end.</p>
</div>
</section>
<section class="wf-sec wf-lib dark" id="lib">
<div class="ps-w">
<div class="wf-head wf-rv"><div><span class="wf-eb">The library</span><h2 class="wf-h2">Find the workflow for your job.</h2></div></div>
<div class="wf-bar" id="wf-bar">
<div class="wf-tools">
<label class="wf-q">{ic('search')}<span class="wf-sr">Search</span><input autocomplete="off" id="lq" placeholder="Search" type="search"/></label>
{sel('lr','Role',ROLE,'Any role')}{sel('lt','Starts from',START,'Any trigger')}{sel('lw','Works with',WITH,'Any tool')}
</div>
<div aria-label="Solution" class="wf-tabs" id="ls" role="tablist">{tabs}</div>
</div>
<div class="wf-stat"><span id="lm">Showing all workflows</span><button hidden id="lx" type="button">Clear filters</button></div>
<div class="wf-groups" id="lg">{groups()}</div>
<p class="wf-empty" hidden id="le">No workflow matches yet. You can build it in Workflow Studio, or <a href="#">tell us what you need</a>.</p>
</div>
</section>
<section class="wf-sec wf-path">
<div class="ps-w">
<div class="wf-head wf-rv"><div><span class="wf-eb">From template to your workflow</span><h2 class="wf-h2">Run it as designed, <br class="wf-br"/>or make it yours.</h2></div></div>
<ol class="wf-steps">
<li class="wf-step wf-rv" style="--d:0"><div aria-hidden="true" class="wf-step__v"><i class="wf-ph" style="background-image:url(assets/dw/wf-soft.jpg)"></i>
<div class="wf-m wf-m--tpl"><div class="wf-m__h"><i class="wf-m__i">{ic('fe')}</i><span>Triage and defect resolution<em>Template</em></span></div><ul><li>{ic('ok')}Trigger</li><li>{ic('ok')}Steps</li><li>{ic('ok')}Approval points</li><li>{ic('ok')}Exit paths</li></ul><div class="wf-m__n"><span>Needs connected</span><i>{lg('jira')}</i><i>{lg('github')}</i></div></div></div>
<div class="wf-step__t"><h3>Pick a template</h3><p>Every template arrives with its trigger, steps, approval points and exit paths in place, and a list of what it needs connected.</p></div></li>
<li class="wf-step wf-rv" style="--d:1"><div aria-hidden="true" class="wf-step__v"><i class="wf-ph" style="background-image:url(assets/dw/wf-soft.jpg)"></i>
<div class="wf-m wf-m--stu"><div class="wf-m__h"><span>Workflow Studio<em>Step settings</em></span></div><div class="wf-m__r"><span>Model</span><b class="wf-m__s">Per step{ic('chev')}</b></div><div class="wf-m__r"><span>Retry limit</span><b class="wf-m__c"><i>−</i>3<i>+</i></b></div><div class="wf-m__r"><span>Approval</span><b class="wf-m__tg"><i></i></b></div><div class="wf-m__r"><span>Tools</span><b class="wf-m__mcp">{lg('mcp')}MCP</b></div></div></div>
<div class="wf-step__t"><h3>Shape it in Workflow Studio</h3><p>Choose the model for each step, set retry limits, add an approval where your risk demands one, or give it tools through MCP.</p></div></li>
<li class="wf-step wf-rv" style="--d:2"><div aria-hidden="true" class="wf-step__v"><i class="wf-ph" style="background-image:url(assets/dw/wf-soft.jpg)"></i>
<div class="wf-m wf-m--run"><div class="wf-m__h"><i class="wf-m__dot"></i><span>Run record<em>Delivery Intelligence</em></span></div><ol><li><i></i><span>Governance policies</span><b>Followed</b></li><li><i></i><span>Approvals</span><b>Recorded</b></li><li><i></i><span>Outcome</span><b>Reviewable</b></li></ol><div class="wf-m__bar"><i></i></div></div></div>
<div class="wf-step__t"><h3>Run it under your rules</h3><p>Runs follow your governance policies, and every one leaves a record you can review in Delivery Intelligence.</p></div></li>
</ol>
</div>
</section>
<section class="wf-sec wf-own dark" id="wl-own">
<i aria-hidden="true" class="wf-ph" style="background-image:url(assets/dw/wf-hero-d.jpg)"></i>
<div class="ps-w wf-own__g">
<div class="wf-rv"><span class="wf-eb">Not in the library?</span><h2 class="wf-h2">Build the workflow your team actually needs.</h2></div>
<div class="wf-own__r wf-rv" style="--d:1"><p class="wf-own__p">Compose agents, checks and approvals into your own workflow in Workflow Studio.</p>
<div class="wf-own__c"><a class="wf-btn wf-btn--w" href="workflows-and-agents.html">See Workflow Studio {ARROW}</a><a class="wf-btn wf-btn--od" href="#">Request a workflow</a></div></div>
<ol class="xw wf-xw">
<li class="xw-c"><span class="xw-n">01</span><svg aria-hidden="true" class="xw-a" viewBox="0 0 140 120"><rect x="30" y="74" width="80" height="22" rx="4"/><rect x="40" y="48" width="60" height="22" rx="4"/><rect x="50" y="22" width="40" height="22" rx="4"/><circle cx="70" cy="33" r="3"/><circle cx="58" cy="59" r="3"/><circle cx="82" cy="59" r="3"/><circle cx="46" cy="85" r="3"/><circle cx="70" cy="85" r="3"/><circle cx="94" cy="85" r="3"/></svg><h3>Same building blocks</h3><p>Your workflows use the same steps, approvals and audit trail as the library.</p></li>
<li class="xw-c"><span class="xw-n">02</span><svg aria-hidden="true" class="xw-a" viewBox="0 0 140 120"><circle cx="70" cy="62" r="12"/><circle cx="28" cy="32" r="6"/><circle cx="112" cy="32" r="6"/><circle cx="28" cy="94" r="6"/><circle cx="112" cy="94" r="6"/><circle cx="70" cy="18" r="5"/><path d="M33 36l27 18M107 36l-27 18M33 90l27-19M107 90l-27-19M70 23v27"/></svg><h3>Your context</h3><p>They draw on the context you manage in Context Studio.</p></li>
<li class="xw-c"><span class="xw-n">03</span><svg aria-hidden="true" class="xw-a" viewBox="0 0 140 120"><rect x="16" y="46" width="28" height="28" rx="5"/><rect x="56" y="46" width="28" height="28" rx="5"/><rect x="96" y="46" width="28" height="28" rx="5"/><path d="M44 60h12M84 60h12"/><path d="M30 46V28h80v18"/><circle cx="70" cy="28" r="4"/><circle cx="30" cy="60" r="3"/><circle cx="70" cy="60" r="3"/><circle cx="110" cy="60" r="3"/><path d="M22 94h96" stroke-dasharray="2 4"/></svg><h3>Your models</h3><p>Pick a model per step, matched to the work.</p></li>
</ol>
</div>
</section>
{faq}
<section class="wf-close">
<i aria-hidden="true" class="wf-ph" style="background-image:url(assets/dw/wf-hero.jpg)"></i>
<div class="ps-w">
<h2 class="wf-rv">Run your first workflow this week<span class="fs">.</span></h2>
<div class="wf-close__c wf-rv" style="--d:1"><a class="wf-btn wf-btn--k" href="#">Start free {ARROW}</a><a class="wf-btn wf-btn--o" href="workflows-flaky-test-triage.html">Open flaky test triage</a></div>
</div>
</section>
'''
main.clear();main.append(BS(body,'html.parser'))
html=str(doc)
if 'pg-faq .q button' not in html: html=html.replace('</body>','\n'.join(FAQJS)+'\n</body>')
if 'js/wf.js' not in html: html=html.replace('</body>','<script src="js/wf.js"></script>\n</body>')
open(ROOT+'/workflows.html','w').write(html);print('workflows.html built')

# ---------- detail page: Triage and defect resolution ----------
IC.update({
'trigger':IC['event'],'agent':'<rect x="5" y="7.500" width="14" height="11" rx="2"/><path d="M12 4v3.500M9.500 12.500v1.500M14.500 12.500v1.500"/>',
'cond':'<path d="M12 3.500 20.500 12 12 20.500 3.500 12Z"/>','loop':'<path d="M19.500 12a7.500 7.500 0 1 1-2.200-5.300"/><path d="M19.500 4.500v3.500H16"/>',
'action':'<circle cx="7" cy="6.500" r="2"/><circle cx="7" cy="17.500" r="2"/><circle cx="17" cy="15" r="2"/><path d="M7 8.500v7M17 13c0-3-2-4.500-5-4.500H9"/>',
'approval':'<path d="M12 3.500 5 6.200v5.300c0 4.200 2.900 7.600 7 9 4.100-1.400 7-4.800 7-9V6.200Z"/><path d="m9.200 12 2 2 3.600-3.800"/>',
'filter':'<path d="M4 6h16M7 12h10M10 18h4"/>','eye':'<path d="M2.500 12S6 5.500 12 5.500 21.500 12 21.500 12 18 18.500 12 18.500 2.500 12 2.500 12Z"/><circle cx="12" cy="12" r="2.800"/>',
'cpu':'<rect x="6.500" y="6.500" width="11" height="11" rx="1.500"/><path d="M10 3.500v3M14 3.500v3M10 17.500v3M14 17.500v3M3.500 10h3M3.500 14h3M17.500 10h3M17.500 14h3"/>',
'clock':IC['schedule'],'person':IC['manual'],'x':'<path d="m7 7 10 10M17 7 7 17"/>','exit':'<path d="M14 4.500h4.500v15H14M4 12h10M10.500 8.500 14 12l-3.500 3.500"/>',
})
STEPS=[
('trigger','Trigger','A defect is assigned','A bug assigned in the Jira projects you choose starts a run. You can narrow it by priority, label or component.','The ticket, its priority, component and any linked logs or screenshots.','A run record tied to the ticket.',None),
('agent','Agent','Triage the report',"The triage agent reads the report alongside recent deploys, logs and traces, and the component's history in Context Studio. It classifies the defect, drafts reproduction steps and checks the queue for duplicates.",'The ticket, recent changes in GitHub, logs and traces through MCP tools such as your observability platform, and component context.','A triage summary and draft reproduction steps.',None),
('cond','Condition','Is it actionable?','The run only continues if the defect is new and has enough detail to reproduce.','The triage summary.','A decision, recorded on the run.','Two exits: a duplicate is linked to the original ticket, and a report that lacks detail goes back to the reporter with specific questions.'),
('agent','Agent','Reproduce it','In an isolated sandbox at the reported commit, the agent recreates the failure and captures it as a failing test.','The code at the reported commit, and the draft reproduction steps.','A failing test and reproduction evidence.',None),
('cond','Condition','Did it reproduce?','No reproduction, no fix. This stops speculative changes reaching review.','The reproduction attempt.','A decision, recorded on the run.','One exit: the ticket gets a record of every reproduction attempt, so the next person starts ahead.'),
('loop','Loop','Find the fault and fix it','The agent locates the fault using the component graph, writes the fix and a regression test, and runs your suite. If the test does not go from red to green, it tries again, up to three times.','The failing test, the component graph and your test suite.','A fix, a regression test and a root-cause record.','One exit: if the retries run out, the run hands back its findings and the narrowed fault location for an engineer.'),
('action','Action','Raise the pull request','A draft pull request opens with the root cause, the reproduction, the regression test and the test results. The Jira ticket is updated with the link.','The fix and its evidence.','A pull request in GitHub and a comment on the ticket.',None),
('approval','Approval','Your team reviews and merges','An engineer reviews the pull request through your normal process. Revolte responds to review comments, but never merges.','The pull request.','A merged fix, attributed to the person who approved it.',None),
]
ENDS=[('Fixed','The bug reproduced and the regression test went red to green','A draft pull request with root cause, reproduction and test results, linked on the ticket'),
('Duplicate','The same defect is already open or recently fixed','The ticket linked to the original, with the reason'),
('Needs information','The report is too thin to reproduce','Specific questions posted to the reporter, not a generic request'),
('Cannot reproduce','The failure did not appear at the reported commit','Every attempt recorded on the ticket, so no one repeats them'),
('Retries used up','Three fix attempts did not turn the test green','The narrowed fault location and findings, handed to an engineer')]
TUNE=[('filter','Which bugs it takes','Limit runs to chosen projects, priorities, labels or components.'),('loop','How hard it tries','Change the retry limit for the fix loop.'),('person','Where people step in','Add an approval before the fix on critical services, on top of the pull request review.'),('eye','What it can see','Connect logs and traces through MCP, and add runbooks and known issues in Context Studio.'),('cpu','Which model does what','Choose the model for triage, reproduction and fixing separately.')]
SCOPE=[('Works on','ok',['Defects that can be reproduced in a sandbox at the reported commit','Services registered in Context Studio','Code your existing test suite can verify']),
('Stays with your people','person',['Merging: a person always approves','Failures that need production traffic or real customer data to appear','Live incidents, which go to <a href="workflows.html#lib">incident management</a>']),
('Ready to start when you have','event',['A Jira project and GitHub repositories connected','Tests that can run in an isolated sandbox','Logs or traces reachable through MCP (recommended)'])]
MEAS=[('clock','Time to fix','From assignment to a reviewable pull request.'),('qe','Reproduction rate','How many reported bugs were confirmed before anyone worked on them.'),('loop','Reopen rate','Whether fixes stay fixed once regression tests guard them.'),('person','Engineer hours returned','Investigation time the team no longer spends.')]
REL=[('ro','Incident management','When the bug is live and customers feel it now'),('ro','Automated production support','L2 and L3 tickets that may not be code defects'),('qe','Regression test automation','Keeps tests aligned as fixes change the code'),('qe','Flaky test triage','When the failing test is the problem, not the code')]
RUN=[('Triage','New defect · not a duplicate · P2'),('Reproduced','At commit 8f3c21a, first attempt'),('Root cause','Rounding applied before currency conversion'),('Regression test','Red before the fix · green after'),('Pull request','#1209 · awaiting review')]

nodes=''.join(f'<button aria-selected="{"true" if i==0 else "false"}" class="wf-node" data-i="{i}" role="tab" type="button"><i>{ic(k)}</i><span><em>{ty}</em><b>{t}</b></span></button>' for i,(k,ty,t,_,_,_,_) in enumerate(STEPS))
pans=''
for i,(k,ty,t,d,rd,pr,ex) in enumerate(STEPS):
    exh=f'<div class="wf-pan__x">{ic("exit")}<p><b>Exit path.</b> {ex}</p></div>' if ex else ''
    pans+=(f'<div class="wf-pan{" on" if i==0 else ""}" data-i="{i}" role="tabpanel"><div class="wf-pan__m"><h3>{t}</h3><p>{d}</p></div>'
           f'<dl class="wf-pan__io"><div><dt>Reads</dt><dd>{rd}</dd></div><div><dt>Produces</dt><dd>{pr}</dd></div></dl>{exh}</div>')
ends=''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in ENDS)
def tunehtml():
    tg=lambda on=True:f'<span class="wf-tg{" on" if on else ""}"><i></i></span>'
    lp='<i class="on"></i>'*3+'<i></i>'*2
    row=lambda a,b:f'<div class="wf-st__r"><span>{a}</span>{b}</div>'
    pill=lambda t:f'<b class="wf-st__pl">{t}{ic("chev")}</b>'
    panes=[
      row('Projects',pill('PAY'))+row('Priorities',pill('P1 · P2'))+row('Labels',pill('bug'))+row('Components',pill('refunds')),
      f'<div class="wf-st__big"><span>Retry limit</span><b class="wf-st__step"><i>−</i><em>3</em><i>+</i></b></div><div class="wf-st__lp">{lp}</div>',
      f'<div class="wf-st__fl"><span>{ic("loop")}Fix</span><s></s><span class="is-new">{ic("approval")}Approval</span><s></s><span>{ic("action")}Pull request review</span></div>'+row('Critical services only',tg()),
      row(f'{lg("mcp")}Logs',tg())+row(f'{lg("mcp")}Traces',tg())+row(f'{ic("ps")}Runbooks',tg())+row(f'{ic("ps")}Known issues',tg(False)),
      row('Triage',pill('Model'))+row('Reproduction',pill('Model'))+row('Fixing',pill('Model')),
    ]
    tabs=''.join(f'<button aria-selected="{"true" if i==0 else "false"}" class="wf-tn" data-i="{i}" role="tab" type="button"><i>{ic(k)}</i><span><b>{t}</b><em><span>{d}</span></em></span></button>' for i,(k,t,d) in enumerate(TUNE))
    ps=''.join(f'<div class="wf-st__p{" on" if i==0 else ""}" data-i="{i}" role="tabpanel"><div class="wf-st__k">{ic(TUNE[i][0])}{TUNE[i][1]}</div>{x}</div>' for i,x in enumerate(panes))
    return (f'<div class="wf-tn__l" role="tablist" aria-label="Settings">{tabs}</div>'
            f'<div class="wf-st"><div class="wf-st__h"><span class="wf-dots" aria-hidden="true"><i></i><i></i><i></i></span><span>Workflow Studio</span></div><div class="wf-st__b">{ps}</div></div>')

def scopehtml():
    # three stroked cards, each with a small visual on the soft workflow image, then the list
    sk=lambda w:f'<span class="wf-sv__ln" style="--w:{w}"></span>'
    vis=[
      f'<div class="wf-sv wf-sv--box"><div class="wf-sv__p"><div class="wf-sv__ph"><i>{ic("fe")}</i>{sk(46)}</div>'+''.join(f'<div class="wf-sv__r"><b>{ic("ok")}</b>{sk(w)}</div>' for w in (78,62,70))+'</div></div>',
      f'<div class="wf-sv wf-sv--hand"><span class="wf-sv__t wf-sv__t--k">{MARK}</span><span class="wf-sv__d"></span><span class="wf-sv__t">{ic("person")}<b>{ic("ok")}</b></span></div>',
      f'<div class="wf-sv wf-sv--con"><div class="wf-sv__st">'+''.join(f'<span class="wf-sv__t">{lg(k)}</span>' for k in ('jira','github','mcp'))+f'</div><span class="wf-sv__d"></span><span class="wf-sv__t wf-sv__t--k">{MARK}</span></div>']
    mk=['ok','person','ok']
    return ''.join(f'<div class="wf-sc wf-sc--{i} wf-rv" style="--d:{i}"><div class="wf-sc__v"><i aria-hidden="true" class="wf-ph" style="background-image:url(assets/dw/wf-soft.jpg)"></i>{vis[i]}</div><div class="wf-sc__b"><h3>{t}</h3><ul>'+''.join(f'<li><i>{ic(mk[i])}</i><span>{x}</span></li>' for x in L)+'</ul></div></div>' for i,(t,k,L) in enumerate(SCOPE))
meas=''.join(f'<div class="wf-me wf-rv" style="--d:{i}"><i>{ic(k)}</i><h3>{t}</h3><p>{d}</p></div>' for i,(k,t,d) in enumerate(MEAS))
rel=''.join(card(next(w for w in W if w['t']==t)) for _,t,_ in REL)
runrows=''.join(f'<li style="--i:{i}"><i>{ic("ok")}</i><span><b>{a}</b><em>{b}</em></span></li>' for i,(a,b) in enumerate(RUN))
facts=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in [('Solution','Forward engineering'),('Starts when','A defect is assigned in Jira'),('Hands back','A tested pull request and a root-cause record'),('People decide','The engineer who reviews and merges'),('Works with','Jira, GitHub, observability tools via MCP')])

doc=BS(open(ROOT+'/src/wf-base/workflows-triage-and-defect-resolution.html').read(),'html.parser')
main=doc.find('main');main['id']='p-workflows';main['class']=['pg','ax','ps5','wf','wf-d']
for l in doc.find_all('link',href='css/parts-workflows.css'): l.decompose()
rv=doc.find('link',href='css/rv.css')
if not doc.find('link',href='css/ps5.css'): rv.insert_after(doc.new_tag('link',rel='stylesheet',href='css/ps5.css'))
if not doc.find('link',href='css/wf.css'): doc.find('link',href='css/ps5.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/wf.css'))
faq=str(main.select_one('section.pg-faq'))
MARK='<svg aria-hidden="true" viewBox="1.4 2 27.4 17" fill="none">'+str(doc.select_one('#nav .logo svg').find('path'))+'</svg>'
body=f'''{SPRITE}
<section class="wf-dh">
<i aria-hidden="true" class="wf-dh__bg" style="background-image:url(assets/dw/wf-hero.jpg)"></i>
<div class="ps-w wf-dh__g">
<div class="wf-dh__t">
<nav aria-label="Breadcrumb" class="wf-crumb"><a href="workflows.html">Workflows</a><span>/</span><span>Triage and defect resolution</span></nav>
<h1 class="wf-h1">Bugs come back fixed, with the proof attached<span class="fs">.</span></h1>
<p class="wf-lede">Assign a defect in Jira and Revolte takes it from there. It checks the bug is new, reproduces it in a sandbox, fixes the fault and proves the fix with a regression test. Your engineer reviews one pull request instead of starting an investigation.</p>
<div class="wf-dh__c"><a class="wf-btn wf-btn--k" href="#">Start free {ARROW}</a><a class="wf-btn wf-btn--o" href="#run">Walk through a run</a></div>
</div>
<figure class="wf-runc">
<div class="wf-runc__h"><span class="wf-dots" aria-hidden="true"><i></i><i></i><i></i></span><span>{lg('jira')}Run · PAY-1047 · Refund total wrong on partial capture</span><b>Fixed</b></div>
<ol>{runrows}</ol>
</figure>
</div>
</section>
<section class="wf-def">
<div class="ps-w wf-def__g">
<h2 class="wf-eb">What is AI defect triage and resolution?</h2>
<div><p class="wf-def__p wf-rv">AI defect triage and resolution is a workflow in which AI agents take an assigned bug, check whether it is new and actionable, reproduce it in an isolated sandbox, find and fix the fault, and prove the fix with a regression test that fails before the change and passes after it. In Revolte, the result arrives as a pull request for your team to review and merge.</p>
<dl class="wf-facts wf-rv">{facts}</dl></div>
</div>
</section>
<section class="wf-sec wf-run dark" id="run">
<div class="ps-w">
<div class="wf-head wf-rv"><div><span class="wf-eb">Walk through a run</span><h2 class="wf-h2">Eight steps from assigned bug <br class="wf-br"/>to merged fix.</h2></div><p class="wf-hint">Click a step to see what happens inside it.</p></div>
<div class="wf-graph wf-rv">
<div aria-label="Run steps" class="wf-track" role="tablist">{nodes}</div>
<div class="wf-pans">{pans}</div>
</div>
</div>
</section>
<section class="wf-sec wf-ends">
<div class="ps-w">
<div class="wf-head wf-rv"><div><span class="wf-eb">Every way a run can end</span><h2 class="wf-h2">Fixed, or handed back <br class="wf-br"/>with what it learned.</h2></div></div>
<div class="wf-tw wf-rv"><table><thead><tr><th>Ending</th><th>When it happens</th><th>What your team gets</th></tr></thead><tbody>{ends}</tbody></table></div>
</div>
</section>
<section class="wf-sec wf-outs">
<div class="ps-w">
<div class="wf-head wf-rv"><div><span class="wf-eb">What lands in your tools</span><h2 class="wf-h2">Evidence your reviewer <br class="wf-br"/>can check in minutes.</h2></div></div>
<div class="wf-stage wf-rv"><i aria-hidden="true" class="wf-ph" style="background-image:url(assets/dw/wf-soft.jpg)"></i>
<div class="wf-o wf-o--pr"><div class="wf-o__h"><span>{lg('github')}Fix refund rounding on partial capture · #1209</span><b>{ic('ok')}Checks passing</b></div>
<dl><div><dt>Root cause</dt><dd>Rounding ran before currency conversion, losing up to 1 minor unit per line</dd></div><div><dt>Reproduction</dt><dd>Failing test <code>test_partial_capture_refund_total</code> at 8f3c21a</dd></div><div><dt>Regression test</dt><dd>Red before · green after</dd></div><div><dt>Suite</dt><dd>1,284 passed · 0 failed</dd></div></dl></div>
<div class="wf-o wf-o--ji"><div class="wf-o__h"><span>{lg('jira')}PAY-1047 · Jira</span></div>
<div class="wf-o__c"><i>{MARK}</i><div><em>Comment from Revolte</em><p>Reproduced at 8f3c21a and fixed. Root cause: rounding before conversion in <code>refunds/calc.py</code>. Regression test added. Pull request #1209 is ready for review.</p><a href="delivery-intelligence.html">Run record {ARROW}</a></div></div></div>
</div>
</div>
</section>
<section class="wf-sec wf-tune dark">
<div class="ps-w">
<div class="wf-tune__hd wf-rv"><div><span class="wf-eb">Make it yours</span><h2 class="wf-h2">Tune it in Workflow Studio.</h2></div><p class="wf-own__p">Start with the template as designed, then adjust it to your projects, your risk and your stack.</p></div>
<div class="wf-tune__x wf-rv" style="--d:1">{tunehtml()}</div>
</div>
</section>
<section class="wf-sec wf-scope">
<div class="ps-w">
<div class="wf-head wf-rv"><div><span class="wf-eb">Scope</span><h2 class="wf-h2">Where it works, <br class="wf-br"/>and where it hands over.</h2></div></div>
<div class="wf-scg">{scopehtml()}</div>
</div>
</section>
<section class="wf-sec wf-meas">
<div class="ps-w">
<div class="wf-head wf-rv"><div><span class="wf-eb">Measure it</span><h2 class="wf-h2">See what it does <br class="wf-br"/>to your bug backlog.</h2></div></div>
<div class="wf-meg">{meas}</div>
</div>
</section>
<section class="wf-sec wf-rel dark">
<div class="ps-w">
<div class="wf-head wf-rv"><div><span class="wf-eb">Related workflows</span><h2 class="wf-h2">Often run alongside this one.</h2></div></div>
<div class="wf-grid wf-grid--4 wf-rv">{rel}</div>
</div>
</section>
{faq}
<section class="wf-close">
<i aria-hidden="true" class="wf-ph" style="background-image:url(assets/dw/wf-hero.jpg)"></i>
<div class="ps-w">
<h2 class="wf-rv">Hand Revolte your next bug<span class="fs">.</span></h2>
<div class="wf-close__c wf-rv" style="--d:1"><a class="wf-btn wf-btn--k" href="#">Start free {ARROW}</a><a class="wf-btn wf-btn--o" href="workflows.html">Back to the library</a></div>
</div>
</section>
'''
main.clear();main.append(BS(body,'html.parser'))
html=str(doc)
if 'pg-faq .q button' not in html: html=html.replace('</body>','\n'.join(FAQJS)+'\n</body>')
if 'js/wf.js' not in html: html=html.replace('</body>','<script src="js/wf.js"></script>\n</body>')
print('triage detail page retired (not in the 32 templates)')
