#!/usr/bin/env python3
"""Build pricing.html.
Flow and copy come from the pricing page Partha's other designer made (artifact SmCQr1vQdhs5qDp4Yu9saf, Dec 11 2026);
Partha said its flow and content are correct and asked for it to be rebuilt on the site's design rules. Copy below is
verbatim from that page. The look is ours: photo hero with plan cards (Growth card black), master-style comparison table,
dark AI credits section, stroked service cards, FAQ in the site's FAQ component, photo close.
Head, nav and footer come from src/wf-base/workflows.html. The page reuses the glossary base styles (main id p-gloss,
css/gloss.css) and adds css/pricing.css (pz- classes) and js/pricing.js. Do not hand-edit pricing.html."""
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
ARROW='<svg aria-hidden="true" class="gx-ar" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
CHECK='<svg aria-hidden="true" class="pz-ck" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
PLUS='<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14"></path> <path d="M12 5v14"></path></svg>'
def sw(a,m): return f'<span data-a="{a}" data-m="{m}">{a}</span>'

PLANS=[
 dict(n='Free',tag='For hobbyists &amp; solo builders exploring AI-native DevOps',price='<sup>$</sup>0',per='Free forever',sh='No credit card · Hard-capped',
      cta='Start Building',lim=[('Credits','20'),('Cloud','Free hosting'),('Projects','1'),('Apps','2'),('Preview','1')],inc_h='Product includes',
      inc=['Core agents - scaffold, build &amp; basic PR review','Platform - CI/CD, IaC basics, basic observability','DORA &amp; Flow dashboards (read-only)'],
      note='No overages. Usage pauses at your cap. Never billed without a card on file.',pz='$0 · Free forever'),
 dict(n='Starter',tag='For indie devs &amp; small teams shipping their first services to production.',price='<sup>$</sup>'+sw('20','25'),per='/ month',
      sh=sw('Base Free + · Billed annually','Base Free + · Cloud pay-as-you-go'),
      cta='Get Started',lim=[('Credits','50'),('Cloud','Pay-as-you-go'),('Projects','2'),('Apps','2'),('Preview','1')],inc_h='Product includes',
      inc=['Full agents &amp; automation workflows','Platform - full CI/CD, IaC &amp; observability','Delivery Intelligence - DORA, Flow &amp; Insights'],
      note='PAYG: cloud · credits $0.04 · CI $0.01/min · logs $0.50/GB. Free hosting · hard spend cap included.',pz=sw('$20 / month · billed annually','$25 / month')),
 dict(n='Growth',hl=1,tag='For scaling teams running many services across multiple environments.',price='<sup>$</sup>'+sw('199','249'),per='/ month',
      sh=sw('Base Starter + · Billed annually','Base Starter + · Volume rates'),
      cta='Get Started',lim=[('Credits','500'),('Cloud','Pay-as-you-go'),('Projects','5'),('Apps','5'),('Preview','3')],inc_h='Product includes',
      inc=['Custom agent config &amp; advanced workflows','Advanced pipelines, full IaC &amp; observability','AI Security &amp; Efficiency guardrails'],
      note='Extra credits $0.03 · cloud pay-as-you-go. 25% below Starter\'s rate. Hard spend cap included.',pz=sw('$199 / month · billed annually','$249 / month')),
 dict(n='Enterprise',tag='For larger orgs with custom infrastructure, compliance &amp; scale requirements.',price='Custom',per='',sh='Volume pricing · Annual contract',
      cta='Talk to Sales',lim=[('Credits','Committed'),('Cloud','Cloud / BYOC'),('Projects','Unlimited'),('Apps','Unlimited*'),('Preview','Custom')],inc_h='Capabilities',
      inc=['Revolte Cloud at volume rates, or BYOC / private / on-prem','Custom contracts, MSA &amp; data residency','SOC 2, GDPR &amp; custom compliance'],
      note='Custom caps &amp; committed-use discounts. <b>Talk to sales for a quote.</b>',pz='Custom'),
]
ENT='<ul>'+''.join(f'<li>{x}</li>' for x in PLANS[3]['inc'])+'</ul>'
ROWS=[('g','Usage'),
 ('Base','No credit card','Base Free +','Base Starter +','Volume pricing · Annual contract'),
 ('Credits','<b>20</b> · hard-capped','<b>50</b>','<b>500</b>','<b>Committed</b>'),
 ('Extra credits','No overages. Usage pauses at your cap','$0.04 each, pay-as-you-go','$0.03 each, 25% below Starter\'s rate','Committed-use discounts'),
 ('Spend cap','Hard-capped','Hard spend cap included','Hard spend cap included','Custom caps'),
 ('Cloud','Free hosting','Pay-as-you-go','Pay-as-you-go','Cloud / BYOC'),
 ('Projects','1','2','5','Unlimited'),('Apps','2','2','5','Unlimited*'),('Preview','1','1','3','Custom'),
 ('g','Product'),
 ('Agents','Core agents - scaffold, build &amp; basic PR review','Full agents &amp; automation workflows','Custom agent config &amp; advanced workflows',('span',ENT)),
 ('Platform','CI/CD, IaC basics, basic observability','Full CI/CD, IaC &amp; observability','Advanced pipelines, full IaC &amp; observability'),
 ('Insights and guardrails','DORA &amp; Flow dashboards (read-only)','Delivery Intelligence - DORA, Flow &amp; Insights','AI Security &amp; Efficiency guardrails'),
]
STEPS=[('01','Credits included','Each plan includes a monthly credit bucket that refreshes every cycle.',[('Free','20'),('Starter','50'),('Growth','500'),('Enterprise','Committed')],''),
 ('02','Extra credits','Beyond the bucket, credits are pay-as-you-go. Free pauses at its cap instead.',[('Free','None'),('Starter','$0.04'),('Growth','$0.03'),('Enterprise','Committed')],''),
 ('03','Cloud is separate','Cloud always bills separately on consumption, never bundled in, so the meters stay clean and predictable.',[],f'<a class="pz-lk" href="#cloud">See Revolte Cloud rates {ARROW}</a>')]
COSTS=[(50,'Sign up a new service'),(8,'Agent-reviewed pull request'),(150,'A day of active agent-assisted dev'),(15,'Generated test suite for a module')]
I=lambda p:f'<svg aria-hidden="true" viewBox="0 0 24 24">{p}</svg>'
SVC=[('Webapp','Host &amp; scale frontends and static sites on global edge.',I('<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.6 2.5 14.4 0 17M12 3.5c-2.5 2.6-2.5 14.4 0 17"/>'),
   [('Hosting','Free of cost',0),('Custom domain management','Included',1),('Automatic SSL / TLS','Included',1)]),
 ('Web Service','Serverless deployment for APIs, microservices &amp; compute.',I('<rect x="4" y="4.5" width="16" height="6" rx="1.5"/><rect x="4" y="13.5" width="16" height="6" rx="1.5"/><path d="M7.5 7.5h.01M7.5 16.5h.01"/>'),
   [('On-demand computer','Included',1),('Load balancer','$0.042/hr',0),('Storage','$0.08/GB-mo',0)]),
 ('Database','Managed backends without the infrastructure hassle.',I('<ellipse cx="12" cy="6" rx="7" ry="2.5"/><path d="M5 6v12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5V6M5 12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5"/>'),
   [('Connection pooling','Included',1),('Storage','$0.115/GB-mo',0),('Backup','$0.095/GB-mo',0)]),
 ('Secret Store','Store &amp; manage sensitive env vars and API keys.',I('<circle cx="8" cy="12" r="3.5"/><path d="M11.5 12H20M17 12v3M14 12v2"/>'),
   [('Encrypted at rest','Included',1),('Secrets','$0.40/secret-mo',0),('API','$0.05/10K',0)]),
 ('Object Storage','Durable, scalable storage for uploads &amp; media.',I('<path d="m12 3.5 7.5 4.2v8.6L12 20.5l-7.5-4.2V7.7z"/><path d="m4.5 7.7 7.5 4.3 7.5-4.3M12 12v8.5"/>'),
   [('Standard','$0.023/GB-mo',0),('GET','$0.0004/1K',0),('Egress','$0.09/GB',0)]),
 ('Cache','High-performance in-memory caching for faster apps.',I('<path d="M13 3.5 5.5 13.5h6l-.5 7 7.5-10h-6z"/>'),
   [('Low-latency access','Included',1),('Memory scaling','Included',1),('Storage','$0.085/GB-mo',0)])]
TIERS=[('Open','Free · Hosting only · No card'),('Starter','Pay-as-you-go · Free hosting + spend cap'),('Growth','Pay-as-you-go · Free hosting + spend cap'),('Enterprise','BYOC or committed rates')]
MX=[('Alarms &amp; metrics',[('Custom metrics','$0.30','per metric-month'),('Alarm metrics','$0.10','per alarm-month')]),
 ('Logs',[('Ingestion','$0.50','per GB'),('Storage','$0.03','per GB-month'),('Insights queries','$0.005','per GB scanned')]),
 ('Pipeline &amp; network',[('Linux medium build minutes','$0.01','per min'),('Internet egress (first 10TB)','$0.09','per GB'),('DNS hosted zone','$0.50','per month')])]
BEN=[('More you build, more you save',I('<path d="M4 18 10 12l3.5 3.5L20 7"/><path d="M15 7h5v5"/>')),
 ('Pay for what you actually use',I('<path d="M4 19V11M9.5 19V5M15 19v-6M20.5 19V9"/>')),
 ('Always capped, never overcharged',I('<path d="M12 3.5 5 6.5v5c0 4.3 2.9 7.6 7 9 4.1-1.400 7-4.700 7-9v-5z"/><path d="m9 12 2.200 2.200L15 10.200"/>'))]
FAQ=[('Why is pricing per service rather than per seat?','Most engineering tools penalize team growth – the more engineers you hire, the more you pay, even if your actual output stays the same. Revolte prices on what you deliver, not who delivers it. A service is a discrete unit of software (microservice, app, function) that maps directly to business value. As you grow your team\'s efficiency through AI, you shouldn\'t pay more. As you deploy more services, you\'re genuinely expanding scope.'),
 ('What counts as a "service" or "application"?','A service is any independently deployable unit – a microservice, a serverless function, a containerised app, or a standalone pipeline. Shared infrastructure components (databases, API gateways) count only if Revolte actively manages their delivery lifecycle.'),
 ('How does the pay-as-you-go overage work on Pro?','Once you exceed your plan limits, usage is billed at PAYG rates: $0.20 per 1K AI tokens, $0.01 per CI run, and $0.50 per GB of logs. Overages are calculated at the end of each billing cycle and charged to your card on file.'),
 ('Can I start on Free and upgrade later without losing data?','Yes. All your pipelines, configurations, and historical data carry over automatically when you upgrade. There is no migration step – the plan change takes effect immediately.'),
 ('Is there an annual discount on Pro?','Yes. Paying annually brings the Pro plan to $119 / mo (billed as $1,428 / year), saving roughly 20% compared to monthly billing.')]

def card(p,i):
    hl=' is-hl' if p.get('hl') else ''
    lim=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in p['lim'])
    inc=''.join(f'<li>{CHECK}<span>{x}</span></li>' for x in p['inc'])
    per=f'<small>{p["per"]}</small>' if p['per'] else ''
    return (f'<article class="pz-card{hl} gx-rv" style="--d:{i}"><h3>{p["n"]}</h3><p class="pz-tag">{p["tag"]}</p>'
            f'<div class="pz-price"><b>{p["price"]}</b>{per}</div><p class="pz-sh">{p["sh"]}</p>'
            f'<a class="pz-btn" href="#">{p["cta"]} {ARROW}</a><dl class="pz-lim">{lim}</dl>'
            f'<div class="pz-inc"><h4>{p["inc_h"]}</h4><ul>{inc}</ul></div><p class="pz-nt">{p["note"]}</p></article>')
def table():
    th=''.join(f'<th class="{"x-us" if p.get("hl") else ""}" data-c="{i}" scope="col"><span class="nm">{p["n"]}</span><span class="pz">{p["pz"]}</span><a class="pz-btn" href="#">{p["cta"]}</a></th>' for i,p in enumerate(PLANS))
    out=''
    for r in ROWS:
        if r[0]=='g': out+=f'<tr class="pz-gp"><th colspan="5" scope="colgroup">{r[1]}</th></tr>';continue
        tds=''
        for i,v in enumerate(r[1:]):
            if isinstance(v,tuple): tds+=f'<td data-c="{i}" rowspan="3">{v[1]}</td>'
            else: tds+=f'<td class="{"x-us" if i==2 else ""}" data-c="{i}">{v}</td>'
        out+=f'<tr><th scope="row">{r[0]}</th>{tds}</tr>'
    return (f'<table class="pz-tbl" data-show="2"><caption class="gx-sr">Plan comparison</caption><thead><tr><th scope="col"><span class="gx-eb">Plan</span></th>{th}</tr></thead><tbody>{out}</tbody></table>')
def step(s):
    n,h,p,bk,lk=s
    b='<div class="pz-bk">'+''.join(f'<span>{a}<b>{v}</b></span>' for a,v in bk)+'</div>' if bk else ''
    return f'<li class="gx-rv" style="--d:{int(n)-1}"><span class="pz-n">{n}</span><h3>{h}</h3><p>{p}</p>{b}{lk}</li>'
MAXC=max(c for c,_ in COSTS)
costs=''.join(f'<li><p>{t}</p><div class="pz-bar"><i style="--w:{c/MAXC*100:.1f}%"></i></div><b>~{c}<span>Credits</span></b></li>' for c,t in COSTS)
svc=''.join(f'<article class="gx-rv" style="--d:{i%2}"><span class="pz-ic">{ic}</span><h3>{h}</h3><p>{d}</p><ul>'+''.join(f'<li class="{"is-in" if inc else ""}"><span>{a}</span><b>{b}</b></li>' for a,b,inc in rows)+'</ul></article>' for i,(h,d,ic,rows) in enumerate(SVC))
mx=''.join(f'<tr class="pz-gp"><th colspan="3" scope="colgroup">{g}</th></tr>'+''.join(f'<tr><th scope="row">{a}</th><td><b>{b}</b></td><td>{c}</td></tr>' for a,b,c in rows) for g,rows in MX)
ben=''.join(f'<li class="gx-rv" style="--d:{i}"><span class="pz-ic">{ic}</span><b>0{i+1}</b><h3>{h}</h3></li>' for i,(h,ic) in enumerate(BEN))
faq=''.join(f'<div class="q"><button aria-expanded="false" type="button">{q}{PLUS}</button><div class="a" role="region"><p>{a}</p></div></div>' for q,a in FAQ)
pick=''.join(f'<button aria-pressed="{"true" if i==2 else "false"}" data-p="{i}" type="button">{p["n"]}</button>' for i,p in enumerate(PLANS))

body=f'''
<section class="pz-hero">
<div class="ps-w">
<div class="pz-hero__t"><span class="pz-pill">Outcome-based pricing</span>
<h1 class="gx-h1">Priced per service. <br/>Unlimited users<span class="fs">.</span></h1></div>
</div>
</section>
<section class="pz-plans">
<div class="ps-w">
<div class="pz-panel"><div class="pz-bill"><p>Prices in USD. Annual billing saves 20%.</p>
<div aria-label="Billing period" class="pz-tg" role="group"><button aria-pressed="false" data-bill="m" type="button">Monthly</button><button aria-pressed="true" data-bill="a" type="button">Annual <em>Save 20%</em></button></div></div>
<div class="pz-cards">{"".join(card(p,i) for i,p in enumerate(PLANS))}</div></div>
</div>
</section>
<section class="gx-sec pz-cmp">
<div class="ps-w">
<div class="pz-hd gx-rv"><div><span class="gx-eb">Compare plans</span><h2 class="gx-h2">Every plan, side by side.</h2></div><p class="gx-lede">Priced per service, with unlimited users on every plan.</p></div>
<div aria-label="Plan shown" class="pz-pick" role="group">{pick}</div>
<div class="pz-tw gx-rv">{table()}</div>
</div>
</section>
<section class="gx-sec pz-cr dark">
<div class="ps-w">
<div class="pz-hd gx-rv"><div><span class="gx-eb">AI credits</span><h2 class="gx-h2">How AI credits work</h2></div><p class="gx-lede">One simple unit powers every agent – no tokens, runs or GB to model in your head before you start.</p></div>
<div class="pz-def gx-rv"><div><h3>A credit is your AI usage, normalized</h3><p class="pz-tk">{CHECK}Credits never expire and roll over with your plan.</p></div>
<p class="pz-ex">One credit is Revolte's single unit of AI consumption, metered on the actual model usage an agent spends as it works. <span>You never do token math. Billing works in three parts:</span></p></div>
<ol class="pz-rail">{"".join(step(s) for s in STEPS)}</ol>
<div class="pz-costs gx-rv"><h3>What typical work costs</h3><ul>{costs}</ul></div>
</div>
</section>
<section class="gx-sec pz-dep" id="cloud">
<div class="ps-w pz-dep__g">
<div class="pz-dep__l gx-rv"><span class="gx-eb">Revolte Cloud</span><h2 class="gx-h2">Deploy on Revolte Cloud</h2>
<p class="gx-sub">One click to production – no cloud account, no DevOps. Frontend hosting is free; everything else is metered consumption, never bundled into your subscription, with a spend cap you control.</p>
<ul class="pz-pts"><li>{CHECK}Frontend hosting always free</li><li>{CHECK}Spend caps on every plan</li><li>{CHECK}Pay only for what runs</li><li>{CHECK}BYOC &amp; on-prem on Enterprise</li></ul>
<div class="pz-by"><span class="gx-eb">By plan</span><ul>{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a,b in TIERS)}</ul></div></div>
<div class="pz-svc">{svc}</div>
</div>
</section>
<section class="gx-sec pz-mx">
<div class="ps-w">
<div class="pz-hd gx-rv"><div><span class="gx-eb">Revolte Cloud rates</span><h2 class="gx-h2">Full service pricing matrix</h2></div><p class="gx-lede">Estimated using our highest-cost region. Actual cloud costs vary by deployment region.</p></div>
<div class="pz-tw gx-rv"><table class="pz-tbl pz-tbl--mx"><caption class="gx-sr">Revolte Cloud rates</caption><thead><tr><th scope="col">Service</th><th scope="col">Rate</th><th scope="col">Unit</th></tr></thead><tbody>{mx}</tbody></table></div>
</div>
</section>
<section class="gx-sec pz-ben dark">
<div class="ps-w">
<div class="pz-hd gx-rv"><div><span class="gx-eb">Why it's priced this way</span><h2 class="gx-h2">Pricing that rewards momentum</h2></div><p class="gx-lede">The more you scale, the higher your savings. Get better pricing as your usage and impact grow.</p></div>
<ol class="pz-bl">{ben}</ol>
</div>
</section>
<section class="faq pg-faq pz-faq" id="faq">
<div class="wrap g">
<div class="l rv"><span class="mono">FAQ</span><h2>Frequently asked questions</h2><p>Still have questions? Our team can help you!</p><a class="pz-btn" href="#">Contact us {ARROW}</a></div>
<div class="pg-qs rv">{faq}</div>
</div>
</section>
<section class="gx-sec gx-close pz-close dark">
<div class="ps-w">
<div class="gx-close__g"><div class="gx-rv"><h2 class="gx-h2">Bring AI Execution To Your <br/>Engineering Team</h2></div>
<div class="gx-close__c gx-rv" style="--d:1"><a class="gx-btn gx-btn--w" href="#">Book a Demo</a></div></div>
<form aria-labelledby="pz-news-h" class="pz-news gx-rv" novalidate onsubmit="return false">
<div><span class="gx-eb">Newsletter</span><h3 id="pz-news-h">Get smarter about AI systems</h3></div>
<p>Weekly insights on automation, AI workflows, and real builds.</p>
<label><span class="gx-sr">Email address</span><input autocomplete="email" name="email" placeholder="Email address" required type="email"/><button aria-label="Subscribe" type="submit">{ARROW}</button></label>
</form>
</div>
</section>
'''
doc=BS(open(ROOT+'/src/wf-base/workflows.html').read(),'html.parser')
main=doc.find('main');main['id']='p-gloss';main['class']=['pg','ax','ps5','gx','prc']
for l in doc.find_all('link',href='css/parts-workflows.css'): l.decompose()
rv=doc.find('link',href='css/rv.css')
if not doc.find('link',href='css/ps5.css'): rv.insert_after(doc.new_tag('link',rel='stylesheet',href='css/ps5.css'))
g=doc.new_tag('link',rel='stylesheet',href='css/gloss.css');doc.find('link',href='css/ps5.css').insert_after(g)
g.insert_after(doc.new_tag('link',rel='stylesheet',href='css/pricing.css'))
doc.title.string='Pricing: priced per service, unlimited users | Revolte'
m=doc.find('meta',attrs={'name':'description'})
if m: m['content']='Explore flexible pricing for Revolte that unifies coding, deployment, and operations. Start free and scale with enterprise-grade control.'
for s in doc.find_all('script',type='application/ld+json'): s.decompose()
main.clear();main.append(BS(body,'html.parser'))
open(ROOT+'/pricing.html','w').write(str(doc).replace('</body>','<script src="js/pricing.js"></script>\n</body>'));print('pricing.html built')
