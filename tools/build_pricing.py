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
 dict(n='Free',tag='For hobbyists and solo builders exploring AI-native DevOps',price='<sup>$</sup>0',per='Free forever',sh='No credit card',
      cta='Start Building',lim=[('Users','Up to 3'),('Monthly credits','35 / repo'),('Projects','1'),('Sandbox hours / month','50')],pz='$0 · Free forever'),
 dict(n='Starter',tag='For indie developers and small teams shipping their first services to production',price='<sup>$</sup>'+sw('20','25'),per='/ month / repo',
      sh=sw('Base Free + · Billed annually','Base Free + · Billed monthly'),
      cta='Get Started',lim=[('Users','Up to 10'),('Monthly credits','100 / repo'),('Projects','2'),('Sandbox hours / month','240')],pz=sw('$20 / month / repo · billed annually','$25 / month / repo · billed monthly')),
 dict(n='Growth',hl=1,tag='For scaling teams running many services across multiple environments',price='<sup>$</sup>'+sw('199','249'),per='/ month / repo',
      sh=sw('Base Starter + · Billed annually','Base Starter + · Billed monthly'),
      cta='Get Started',lim=[('Users','Unlimited'),('Monthly credits','500 / repo'),('Projects','Unlimited'),('Sandbox hours / month','580')],pz=sw('$199 / month / repo · billed annually','$249 / month / repo · billed monthly')),
 dict(n='Enterprise',tag='For larger organisations with custom infrastructure, compliance, and scale requirements',price='Custom',per='',sh='Volume pricing · Annual contract',
      cta='Talk to Sales',lim=[('Users','Unlimited'),('Monthly credits','Committed'),('Projects','Unlimited'),('Sandbox hours / month','Custom')],pz='Custom'),
]
# v632 (Partha's updated revolte.ai pricing page, index-v6.html): "On every plan, including Free" row under the cards
EVERY=[('All AI models','Every model we support, on every plan. None are locked to a higher plan.'),
 ('System and custom workflows','Run ready-made workflows or build your own. Advanced enterprise connectors from Starter.'),
 ('Buy credits anytime','Need more than your monthly credits? Top up on any plan, pay as you go.'),
 ('Enterprise-grade security','SOC 2 Type 2, GDPR, and zero-day data retention.')]
SEC='<div class="pz-sec"><span><svg aria-label="SOC 2 Type 2" class="seal pz-seal" role="img" viewbox="0 0 80 80"><defs><path d="M40,40 m-29,0 a29,29 0 1,1 58,0 a29,29 0 1,1 -58,0" id="pzseal-p"></path></defs><circle class="s1" cx="40" cy="40" r="38"></circle><circle class="s2" cx="40" cy="40" r="22"></circle><text class="st"><textpath href="#pzseal-p" startoffset="0" textlength="178">INDEPENDENTLY AUDITED · SECURITY · </textpath></text><text class="sb" text-anchor="middle" x="40" y="41">SOC 2</text><text class="ss" text-anchor="middle" x="40" y="51">TYPE 2</text><circle class="sd" cx="40" cy="25.5" r="1.6"></circle></svg><b>SOC 2 Type 2</b></span><span><svg aria-label="GDPR compliant" class="seal pz-seal" role="img" viewbox="0 0 80 80"><circle class="s1" cx="40" cy="40" r="38"></circle><circle class="s2" cx="40" cy="40" r="22"></circle><circle class="sd" cx="69.00" cy="40.00" r="1.5"></circle><circle class="sd" cx="65.11" cy="54.50" r="1.5"></circle><circle class="sd" cx="54.50" cy="65.11" r="1.5"></circle><circle class="sd" cx="40.00" cy="69.00" r="1.5"></circle><circle class="sd" cx="25.50" cy="65.11" r="1.5"></circle><circle class="sd" cx="14.89" cy="54.50" r="1.5"></circle><circle class="sd" cx="11.00" cy="40.00" r="1.5"></circle><circle class="sd" cx="14.89" cy="25.50" r="1.5"></circle><circle class="sd" cx="25.50" cy="14.89" r="1.5"></circle><circle class="sd" cx="40.00" cy="11.00" r="1.5"></circle><circle class="sd" cx="54.50" cy="14.89" r="1.5"></circle><circle class="sd" cx="65.11" cy="25.50" r="1.5"></circle><text class="sb" text-anchor="middle" x="40" y="41">GDPR</text><text class="ss" text-anchor="middle" x="40" y="51">COMPLIANT</text></svg><b>GDPR</b></span><span><svg aria-hidden="true" class="pz-zr" viewBox="0 0 24 24"><path d="M12 3.5 5 6.5v5c0 4.3 2.9 7.6 7 9 4.1-1.4 7-4.7 7-9v-5z"/><path d="M9 12.2l2.2 2.2L15.5 10"/></svg><b>Zero-day data retention</b></span><em>Same on all four plans</em></div>'
EVI=['<path d="M12 3.5l2.2 5.3 5.3 2.2-5.3 2.2L12 18.5l-2.2-5.3L4.5 11l5.3-2.2z"/>', '<rect x="3.5" y="4" width="7" height="6" rx="1.2"/><rect x="13.5" y="14" width="7" height="6" rx="1.2"/><path d="M7 10v4a3 3 0 0 0 3 3h3.5M17 14v-4a3 3 0 0 0-3-3h-3.5"/>', '<ellipse cx="12" cy="7.5" rx="7" ry="3"/><path d="M5 7.5v4.5c0 1.7 3.1 3 7 3s7-1.3 7-3V7.5"/><path d="M12 15v6M9 18h6"/>', '<path d="M12 3.5 5 6.5v5c0 4.3 2.9 7.6 7 9 4.1-1.4 7-4.7 7-9v-5z"/><rect x="9" y="11" width="6" height="4.5" rx="1"/><path d="M10.2 11V9.6a1.8 1.8 0 0 1 3.6 0V11"/>']
TWO=lambda a,b:f'<span class="pz-2l">{a}<br/>{b}</span>'
ROWS=[('g','Plan limits'),
 ('Base plan','No credit card','Base Free +','Base Starter +','Volume pricing · Annual contract'),
 ('Users','Up to 3','Up to 10','Unlimited users','Unlimited users'),
 ('Projects','1','2','Unlimited','Unlimited'),('Apps per project','2','3','Unlimited','Unlimited'),('Previews','1','5','10','Custom'),
 ('g','Agents, workflows and support'),
 ('AI models','<b>All models</b>','<b>All models</b>','<b>All models</b>','<b>All models</b>'),
 ('Agents','Core &amp; system agents: scaffold, build, research &amp; more','Full agents &amp; automation workflows','Full agents &amp; automation workflows','Custom agents with governance, in your own cloud'),
 ('Workflows','System &amp; custom workflows, basic','Everything in Free + advanced connectors','Everything in Starter + unlimited custom workflows','Everything in Growth, tailored to your team'),
 ('Support','Basic email &amp; community','Standard email &amp; community','Priority email &amp; chat','Dedicated account manager &amp; SLA'),
 ('g','Credits and cloud'),
 ('Monthly credits','<b>35</b> credits / repo','<b>100</b> credits / repo','<b>500</b> credits / repo','<b>Committed</b>'),
 ('Extra credits','Buy anytime, pay as you go','Buy anytime, pay as you go','Buy anytime, pay as you go','Buy anytime, with committed-use discounts'),
 ('Cloud','Free hosting','Pay as you go','Pay as you go','Cloud, BYOC, or on-prem'),
 ('g','Sandbox'),
 ('Sandbox hours per month','50','240','580','Custom'),
 ('Sandbox sizes','2 core · 2 GB',TWO('2 core · 2 GB','2 core · 4 GB'),TWO('2 core · 2 GB','2 core · 4 GB'),'Custom'),
 ('g','Security'),
 ('On every plan',('sec',)),
]
STEPS=[('01','Credits included','Each plan includes a monthly credit bucket that refreshes every cycle.',[('Free','35'),('Starter','100'),('Growth','500'),('Enterprise','Committed')],''),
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

LI=lambda d:f'<svg aria-hidden="true" class="pz-li" viewBox="0 0 24 24">{d}</svg>'
PICON=[LI('<path d="M4 7h7M4 12h5M4 17h7"/><circle cx="16" cy="11" r="4"/><path d="m19 14 2.5 2.5"/>'),
 LI('<path d="M12 3.5c3 2 4.5 5.200 4.5 8.500L14.500 15h-5L7.500 12c0-3.300 1.500-6.500 4.500-8.500z"/><circle cx="12" cy="9.500" r="1.500"/><path d="M9.500 15 8 19.500l2.500-1.500M14.500 15l1.500 4.500-2.500-1.500"/>'),
 LI('<path d="M4 16a8 8 0 1 1 16 0"/><path d="m12 16 4-5"/><path d="M6.300 10.300 7.500 11.300M12 8v1.500M17.700 10.300 16.500 11.300"/>'),
 LI('<path d="M5 20.500V5.500l7-2v17M12 9h7v11.500M3.500 20.500h17"/><path d="M8 8.500h1M8 12h1M8 15.500h1M15 12.500h1M15 16h1"/>')]
LIMI={'Users':LI('<circle cx="9" cy="8.500" r="3.200"/><path d="M3 19.500a6 6 0 0 1 12 0"/><circle cx="17" cy="9.500" r="2.400"/><path d="M16.500 14.200a4.800 4.800 0 0 1 5 5.300"/>'),
 'Sandbox hours / month':LI('<circle cx="12" cy="12" r="8.500"/><path d="M12 7.500V12l3 2"/>'),
 'Credits':LI('<ellipse cx="12" cy="8" rx="7" ry="3"/><path d="M5 8v4c0 1.700 3.100 3 7 3s7-1.300 7-3V8M5 12v4c0 1.700 3.100 3 7 3s7-1.300 7-3v-4"/>'),
 'Cloud':LI('<path d="M7 18.500h10a4 4 0 0 0 .500-8A6 6 0 0 0 6 11a3.800 3.800 0 0 0 1 7.500z"/>'),
 'Projects':LI('<path d="M3.500 7.500a2 2 0 0 1 2-2h4l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2z"/>'),
 'Apps':LI('<rect x="4" y="4" width="6.500" height="6.500" rx="1"/><rect x="13.500" y="4" width="6.500" height="6.500" rx="1"/><rect x="4" y="13.500" width="6.500" height="6.500" rx="1"/><rect x="13.500" y="13.500" width="6.500" height="6.500" rx="1"/>'),
 'Preview':LI('<path d="M2.500 12S6 5.500 12 5.500 21.500 12 21.500 12 18 18.500 12 18.500 2.500 12 2.500 12z"/><circle cx="12" cy="12" r="2.800"/>')}
SHI=[LI('<rect x="3.500" y="6" width="17" height="12" rx="2"/><path d="M3.500 10h17M7 14.500h3"/>'),LI('<path d="M12 3.500 5 6.500v5c0 4.300 2.900 7.600 7 9 4.100-1.400 7-4.700 7-9v-5z"/>')]
NTI=LI('<rect x="3.500" y="6" width="17" height="12" rx="2"/><path d="M3.500 10h17"/><circle cx="16.500" cy="14.500" r="2"/>')
LIMI['Monthly credits']=LIMI['Credits']
def shl(p):
    # the designer's "a · b" line, shown as two icon rows (as on revolte.ai/pricing)
    sh=p['sh']
    if sh.startswith('<span data-a='):
        A=sh.split('data-a="')[1].split('"')[0].split(' · ');M=sh.split('data-m="')[1].split('"')[0].split(' · ')
        parts=[f'<span data-a="{x}" data-m="{y}">{x}</span>' for x,y in zip(A,M)]
    else: parts=sh.split(' · ')
    return '<ul class="pz-sh">'+''.join(f'<li>{SHI[k]}{t}</li>' for k,t in enumerate(parts))+'</ul>'
def card(p,i):
    hl=' is-hl' if p.get('hl') else ''
    def meter(a,b):
        # small visual next to each limit: pips for counts, a bar for credits
        if a in('Projects','Apps','Preview') and b.isdigit(): return '<i class="pz-pips">'+''.join(f'<u class="{"on" if k<int(b) else ""}"></u>' for k in range(5))+'</i>'
        if a=='Credits':
            w={'20':'14','50':'28','500':'72'}.get(b,'100'); return f'<i class="pz-cbar"><u style="width:{w}%"></u></i>'
        return ''
    lim=''.join(f'<div><dt>{LIMI[a]}{a}</dt><dd>{b}</dd></div>' for a,b in p['lim'])
    per=f'<small>{p["per"]}</small>' if p['per'] else ''
    return (f'<article class="pz-card{hl} gx-rv" style="--d:{i}"><div class="pz-ch"><span class="pz-pi">{PICON[i]}</span><h3>{p["n"]}</h3></div><p class="pz-tag">{p["tag"]}</p>'
            f'<div class="pz-price"><b>{p["price"]}</b>{per}</div>'
            f'<a class="pz-btn" href="#">{p["cta"]} {ARROW}</a>{shl(p)}<dl class="pz-lim">{lim}</dl></article>')
def table():
    th=''.join(f'<th class="{"x-us" if p.get("hl") else ""}" data-c="{i}" scope="col"><span class="nm">{p["n"]}</span><span class="pz">{p["pz"]}</span><a class="pz-btn" href="#">{p["cta"]}</a></th>' for i,p in enumerate(PLANS))
    out=''
    for r in ROWS:
        if r[0]=='g': out+=f'<tr class="pz-gp"><th colspan="5" scope="colgroup">{r[1]}</th></tr>';continue
        tds=''
        for i,v in enumerate(r[1:]):
            if isinstance(v,tuple) and v[0]=='sec': tds+=f'<td class="pz-secc" colspan="4">{SEC}</td>';break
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

CIC=[I('<circle cx="12" cy="8" r="3.5"/><path d="M5 20a7 7 0 0 1 14 0"/>'),I('<path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/>'),I('<rect x="4" y="8" width="16" height="12" rx="2"/><path d="M12 8V4M9 13v2M15 13v2"/>'),I('<path d="M21 8 12 3 3 8l9 5 9-5zM3 8v8l9 5 9-5V8M12 13v8"/>')]
PARTS=[('Credits included','A monthly bucket that refreshes every cycle.'),('Extra credits','Pay-as-you-go beyond the bucket. Free pauses at its cap.'),('Cloud is separate',f'Billed on consumption, never bundled in. <a class="pz-lk" href="#cloud">See rates {ARROW}</a>')]
parts=''.join(f'<li><span>0{i+1}</span><b>{h}</b><p>{t}</p></li>' for i,(h,t) in enumerate(PARTS))
costs3=''.join(f'<li><span class="pz-c3i">{CIC[i]}</span><p>{t}</p><div class="pz-bar"><i style="--w:{c/MAXC*100:.1f}%"></i></div><b>~{c}<small>credits</small></b></li>' for i,(c,t) in enumerate(COSTS))
BSVG=['<rect x="16" y="78" width="20" height="22" rx="2"/><rect x="44" y="62" width="20" height="38" rx="2"/><rect x="72" y="44" width="20" height="56" rx="2"/><rect x="100" y="24" width="20" height="76" rx="2"/><path d="M18 30C48 34 80 56 122 72"/><circle cx="122" cy="72" r="4"/>',
'<path d="M24 92a46 46 0 0 1 92 0"/><path d="M36 92a34 34 0 0 1 68 0" stroke-dasharray="2 4"/><path d="M70 92 94 62"/><circle cx="70" cy="92" r="5"/><path d="M20 104h100"/>',
'<path d="M16 34h108" stroke-dasharray="2 4"/><path d="M16 100C40 98 52 70 72 50S100 34 124 34"/><circle cx="124" cy="34" r="4"/><path d="M16 104h108"/>']
benw=''.join(f'<li class="xw-c"><span class="xw-n">0{i+1}</span><svg aria-hidden="true" class="xw-a" viewBox="0 0 140 120">{BSVG[i]}</svg><h3>{h}</h3></li>' for i,(h,ic) in enumerate(BEN))
REFRESH='<svg aria-hidden="true" viewBox="0 0 24 24" class="pz-rf"><path d="M3 12a9 9 0 0 1 15.5-6.3L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.5 6.3L3 16M3 21v-5h5"/></svg>'
JST=[('Unit','A credit is your AI usage, normalized',"One credit is Revolte's single unit of AI consumption, metered on the actual model usage an agent spends as it works. You never do token math. Billing works in three parts:",f'<p class="pz-tk">{CHECK}Credits never expire and roll over with your plan.</p>')]+[(['Included','Extra','Cloud'][i],h,pp,lk) for i,(n,h,pp,bk,lk) in enumerate(STEPS)]
jsteps=''.join(f'<li class="x-step{" is-on" if i==0 else ""}"><span class="mono"><i>0{i+1}</i>{t}</span><h3>{h}</h3><p>{pp}</p>{x}</li>' for i,(t,h,pp,x) in enumerate(JST))
sg=''.join(f'<li><b>0{i+1}</b>{t}</li>' for i,(t,_,_,_) in enumerate(JST))
BKW={'35':7,'100':20,'500':100,'Committed':100}
bkt=''.join(f'<li class="{"is-g" if a=="Growth" else ""}"><span>{a}</span><div class="pz-bb"><i style="--w:{BKW[v]}%"></i></div><b>{v}</b></li>' for a,v in STEPS[0][3])
xr=''.join(f'<li class="{"is-g" if a=="Growth" else ""}"><span>{a}</span><b>{v}</b></li>' for a,v in STEPS[1][3])
body=f'''
<section class="pz-hero pz-hx">
<div class="ps-w pz-hx__g">
<div class="pz-hx__t"><span class="pz-pill">Outcome-based pricing</span>
<h1 class="gx-h1">Priced per service. <br/>Unlimited users<span class="fs">.</span></h1>
<div class="pz-bill pz-bill--hx">
<div aria-label="Billing period" class="pz-tg" role="group"><button aria-pressed="false" data-bill="m" type="button">Monthly</button><button aria-pressed="true" data-bill="a" type="button">Annual <em>Save 20%</em></button></div></div>
</div>
</div>
<div class="ps-w pz-plans pz-plans--hx" id="plans">
<div class="pz-panel"><div class="pz-cards">{"".join(card(p,i) for i,p in enumerate(PLANS))}</div></div>
<div class="pz-every gx-rv"><h3>On every plan, including Free</h3><ul>{"".join(f'<li><span class="pz-pi">{LI(EVI[k])}</span><b>{a}</b><p>{b}</p></li>' for k,(a,b) in enumerate(EVERY))}</ul></div>
</div>
</section>
<section class="pz-esx"><div class="ps-w"><div class="pz-est pz-est--w" id="pzest" data-n="3">
<div class="pz-est__h"><span>Your services</span><b><output id="pzn">3</output> <em>repos</em></b></div>
<input aria-label="Number of services" class="pz-est__r" id="pzr" max="10" min="1" step="1" type="range" value="3"/>
<div class="pz-est__s" aria-hidden="true"><i><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 9a9 9 0 0 1-9 9"/></svg></i><i><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 9a9 9 0 0 1-9 9"/></svg></i><i><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 9a9 9 0 0 1-9 9"/></svg></i><i><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 9a9 9 0 0 1-9 9"/></svg></i><i><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 9a9 9 0 0 1-9 9"/></svg></i><i><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 9a9 9 0 0 1-9 9"/></svg></i><i><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 9a9 9 0 0 1-9 9"/></svg></i><i><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 9a9 9 0 0 1-9 9"/></svg></i><i><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 9a9 9 0 0 1-9 9"/></svg></i><i><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 9a9 9 0 0 1-9 9"/></svg></i></div>
<div class="pz-est__u"><span class="pz-est__av"><img alt="" src="assets/av/maya.jpg"/><img alt="" src="assets/av/priya.jpg"/><img alt="" src="assets/av/tl.jpg"/><i>+</i></span><p><b id="pzus">Unlimited users</b><span id="pzud">Everyone on your team, at no extra cost</span></p></div>
<div class="pz-est__f"><div class="pz-est__pr"><b id="pzt">$597</b><span id="pzu">/ month, billed annually</span></div></div>
</div></div></section><section class="gx-sec pz-cmp">
<div class="ps-w">
<div class="pz-hd gx-rv"><div><span class="gx-eb">Compare plans</span><h2 class="gx-h2">Every plan, side by side.</h2></div><p class="gx-lede">Priced per service, with unlimited users on every plan.</p></div>
<div aria-label="Plan shown" class="pz-pick" role="group">{pick}</div>
<div class="pz-tw gx-rv">{table()}</div>
</div>
</section>

<section class="gx-sec pz-cr pz-jr dark">
<div class="ps-w">
<div class="pz-hd gx-rv"><div><span class="gx-eb">AI credits</span><h2 class="gx-h2">How AI credits work</h2></div><p class="gx-lede">One simple unit powers every agent – no tokens, runs or GB to model in your head before you start.</p></div>
<div class="x-jr__g x">
<ol class="x-steps" id="crs">{jsteps}</ol>
<div class="x-recw x-plate"><div class="x-rec pz-rec" id="crr" aria-hidden="true">
<div class="x-rec__h"><span class="x-tl x-rec__tl"><i></i><i></i><i></i></span><div class="x-rec__t"><span class="x-rec__w">AI credits<em class="x-rec__id">Growth</em></span><small>500 credits · <span id="crst">Unit</span></small></div></div>
<ol class="x-sg pz-sg">{sg}</ol>
<div class="x-sv pz-sv">
<div class="x-st pz-s1"><p class="pz-sh4">What typical work costs</p><ul class="pz-cb">{costs}</ul></div>
<div class="x-st pz-s2"><p class="pz-sh4">Monthly credit bucket <em>{REFRESH}Refreshes every cycle</em></p><ul class="pz-bkt">{bkt}</ul></div>
<div class="x-st pz-s3"><p class="pz-sh4">Beyond the bucket <em>Pay-as-you-go</em></p><div class="pz-ov"><div class="pz-ovb"><i class="pz-ovi"></i><i class="pz-ovx"></i><u></u></div><div class="pz-ovl"><span>Bucket</span><span>Cap</span><span>Extra credits</span></div></div><ul class="pz-xr">{xr}</ul></div>
<div class="x-st pz-s4"><p class="pz-sh4">Two meters, billed separately</p><div class="pz-m2"><div class="pz-mt"><span>AI credits</span><div class="pz-mb"><i></i></div><b>Your plan</b></div><div class="pz-mt pz-mt--c"><span>Revolte Cloud</span><div class="pz-mb"><i></i></div><b>On consumption</b></div></div><a class="pz-lk" href="#cloud">See Revolte Cloud rates {ARROW}</a></div>
</div>
<div class="x-rec__f"><span>Credits never expire</span><span>Roll over with your plan</span></div>
</div></div>
</div>
</div>
</section>
<section class="gx-sec pz-dep" id="cloud">
<div class="ps-w pz-dep__g">
<div class="pz-dep__l gx-rv"><span class="gx-eb">Revolte Cloud</span><h2 class="gx-h2">Deploy on Revolte Cloud</h2>
<p class="gx-sub">One click to production – no cloud account, no DevOps. Frontend hosting is free; everything else is metered consumption, never bundled into your subscription, with a spend cap you control.</p>
<ul class="pz-pts"><li>{CHECK}Frontend hosting always free</li><li>{CHECK}Spend caps on every plan</li><li>{CHECK}Pay only for what runs</li><li>{CHECK}BYOC &amp; on-prem on Enterprise</li></ul></div>
<div class="pz-svc">{svc}</div>
</div>
</section>
<section class="gx-sec pz-mx">
<div class="ps-w">
<div class="pz-hd gx-rv"><div><span class="gx-eb">Revolte Cloud rates</span><h2 class="gx-h2">Full service pricing matrix</h2></div><p class="gx-lede">Estimated using our highest-cost region. Actual cloud costs vary by deployment region.</p></div>
<div class="pz-tw gx-rv"><table class="pz-tbl pz-tbl--mx"><caption class="gx-sr">Revolte Cloud rates</caption><thead><tr><th scope="col">Service</th><th scope="col">Rate</th><th scope="col">Unit</th></tr></thead><tbody>{mx}</tbody></table></div>
</div>
</section>
<section class="gx-sec pz-ben pz-loop dark"><div aria-hidden="true" class="pz-lph" style="background-image:url(assets/img/tx-workflows-and-agents.jpg)"></div>
<div class="ps-w">
<div class="pz-hd gx-rv"><div><h2 class="gx-h2">Pricing that rewards momentum</h2></div><p class="gx-lede">The more you scale, the higher your savings. Get better pricing as your usage and impact grow.</p></div>
<ol class="xw pz-xw is-wait">{benw}</ol>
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
</div>
</section>
'''
doc=BS(open(ROOT+'/src/wf-base/workflows.html').read(),'html.parser')
main=doc.find('main');main['id']='p-gloss';main['class']=['pg','ax','ps5','gx','prc']
for l in doc.find_all('link',href='css/parts-workflows.css'): l.decompose()
rv=doc.find('link',href='css/rv.css')
if not doc.find('link',href='css/stage.css'): rv.insert_after(doc.new_tag('link',rel='stylesheet',href='css/stage.css'))
if not doc.find('link',href='css/ps5.css'): rv.insert_after(doc.new_tag('link',rel='stylesheet',href='css/ps5.css'))
g=doc.new_tag('link',rel='stylesheet',href='css/gloss.css');doc.find('link',href='css/ps5.css').insert_after(g)
g.insert_after(doc.new_tag('link',rel='stylesheet',href='css/pricing.css'))
doc.title.string='Pricing: priced per service, unlimited users | Revolte'
m=doc.find('meta',attrs={'name':'description'})
if m: m['content']='Explore flexible pricing for Revolte that unifies coding, deployment, and operations. Start free and scale with enterprise-grade control.'
for s in doc.find_all('script',type='application/ld+json'): s.decompose()
main.clear();main.append(BS(body,'html.parser'))
open(ROOT+'/pricing.html','w').write(str(doc).replace('</body>','<script src="js/pricing.js"></script>\n</body>'));print('pricing.html built')
