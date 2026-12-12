#!/usr/bin/env python3
"""Build contact.html.
Copy is verbatim from the live page https://revolte.ai/contact (pulled Dec 12 2026 at Partha's request): hero, the three
support channels, the "How can we help?" form (First Name, Last Name, Email ID, Company Name, How can we help?, consent
line, Submit), five FAQs and the closing "Bring AI Execution To Your Engineering Team" with Book a Demo.
Only the live page's FAQ heading typo ("Frequently Added Questions") is corrected. The live footer newsletter block is
site chrome, not page content, so it is not repeated here.
The look is ours: Platform landscape photo hero (core Revolte image) with the form as a white stroked card, channels as
plain rows with hairlines (no cards inside cards), the site's FAQ component and the photo close, both shared with Pricing.
Head, nav and footer come from src/wf-base/workflows.html. The page reuses the Pricing base (main id p-gloss, class prc,
css/gloss.css + css/pricing.css) and adds css/contact.css (ct- classes). The Book a demo popup lives in js/demo.js and is
loaded on every page by js/inner.js and js/home.js. Do not hand-edit contact.html."""
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
ARROW='<svg aria-hidden="true" class="gx-ar" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
PLUS='<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14"></path> <path d="M12 5v14"></path></svg>'
IC={'mail':'<svg aria-hidden="true" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    'life':'<svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="m5.6 5.6 3.9 3.9M14.5 14.5l3.9 3.9M18.4 5.6l-3.9 3.9M9.5 14.5l-3.9 3.9"/></svg>',
    'users':'<svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.2a6.5 6.5 0 0 1 3.5 5.8"/></svg>'}
CH=[('life','Facing Issues or Errors?','Email us at <a href="mailto:support@revolte.ai">support@revolte.ai</a> with a brief description of the issue <br class="ct-br"/>(include your project name if available).'),
    ('users','Join our Community','Join Revolte to connect with developers and get updates.</p><p class="ct-soc"><a aria-label="Revolte on GitHub" href="https://github.com/revolte-ai" rel="noopener" target="_blank"><svg aria-hidden="true" viewBox="0 0 16 16"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg></a><a aria-label="Revolte on Reddit" href="https://www.reddit.com/user/hello_revolte/" rel="noopener" target="_blank"><svg aria-hidden="true" viewBox="0 0 24 24"><path fill-rule="evenodd" d="M12 0a12 12 0 1 0 0 24 12 12 0 0 0 0-24Zm5.2 5.1a1.5 1.5 0 1 1-1.45 1.9l-2.5-.53-.72 3.38c1.75.08 3.33.6 4.5 1.4a1.75 1.75 0 1 1 1.95 2.84c.02.16.03.33.03.5 0 2.55-3.14 4.6-7.01 4.6s-7.01-2.05-7.01-4.6c0-.17.01-.34.04-.5a1.75 1.75 0 1 1 1.94-2.84c1.2-.82 2.82-1.34 4.62-1.4l.86-4.03a.4.4 0 0 1 .48-.31l2.87.61c.25-.6.83-1.02 1.4-1.02ZM9.3 12.2a1.3 1.3 0 1 0 0 2.6 1.3 1.3 0 0 0 0-2.6Zm5.4 0a1.3 1.3 0 1 0 0 2.6 1.3 1.3 0 0 0 0-2.6Zm-5.36 4.1a.4.4 0 0 0-.28.68c.7.7 1.86.95 2.94.95s2.24-.25 2.94-.95a.4.4 0 1 0-.57-.57c-.48.48-1.42.72-2.37.72s-1.89-.24-2.37-.72a.4.4 0 0 0-.29-.11Z"/></svg></a>'),
    ('mail','hello@revolte.ai','')]
FAQ=[('How can I contact the Revolte team?',
      ['You can contact the Revolte team through multiple channels depending on your requirement. For product demos or platform walkthroughs, you can submit the demo request form on the website. For technical questions, support requests, operational issues, or general inquiries, you can submit the contact form or email the team directly at support@revolte.ai.',
       'You can also join the Revolte Discord or GitHub community to ask questions, discuss engineering workflows, and connect with the broader developer community around AI-native software delivery.']),
     ('How quickly will the Revolte team respond after I submit the contact form?',
      ['The Revolte team reviews inquiries based on the engineering use case, modernization requirements, and software delivery workflows shared through the contact form and respond back within 2 business days.',
       'Teams exploring AI-native software delivery, migration, observability, or operational automation can use the contact page to start technical discussions with the Revolte team immediately.']),
     ('What information should I include when contacting Revolte?',
      ["When contacting Revolte, it helps to include details about your current engineering stack, software delivery workflows, deployment environments, modernization goals, operational challenges, or production systems so the team can better understand how Revolte's AI agents can support your workflows."]),
     ('Can I contact Revolte about existing production systems or legacy applications?',
      ['Yes. Revolte supports both modern cloud-native applications and existing production systems. Engineering teams can contact Revolte to discuss modernization, migration, runtime operations, observability, deployment workflows, or AI-assisted software delivery for legacy environments.']),
     ('Can I discuss a specific engineering challenge or migration use case with the Revolte team?',
      ['Yes. Revolte supports discussions around software modernization, AI-native software delivery, deployment workflows, observability, runtime operations, legacy migration, production reliability, and engineering automation. Teams can use the contact form or support channels to discuss specific technical challenges, existing infrastructure, or operational workflows with the Revolte team.'])]

def chan(k,h,p):
    if not p: return f'<li><i>{IC[k]}</i><div><a class="ct-mail" href="mailto:{h}">{h}</a></div></li>'
    return f'<li><i>{IC[k]}</i><div><h3>{h}</h3><p>{p}</p></div></li>'
def fld(i,label,name,typ='text',ac='',full=False):
    inp=(f'<textarea id="{i}" name="{name}" required rows="2"></textarea>' if typ=='area' else f'<input autocomplete="{ac}" id="{i}" name="{name}" required type="{typ}"/>')
    return f'<div class="ct-f{" ct-f--w" if full else ""}"><label for="{i}">{label}</label>{inp}</div>'
faq=''.join(f'<div class="q"><button aria-expanded="false" type="button">{q}{PLUS}</button><div class="a" role="region">{"".join(f"<p>{x}</p>" for x in a)}</div></div>' for q,a in FAQ)
body=f'''
<section class="ct-hero dark">
<div aria-hidden="true" class="ct-ph"></div>
<div class="ct-opt" role="group" aria-label="Background colour options (temporary, for review)"><span>Background</span><button type="button" data-bg="blue" aria-pressed="true">1 Blue</button><button type="button" data-bg="purple" aria-pressed="false">2 Purple</button><button type="button" data-bg="teal" aria-pressed="false">3 Teal</button><button type="button" data-bg="green" aria-pressed="false">4 Green</button><button type="button" data-bg="graphite" aria-pressed="false">5 Graphite</button><button type="button" data-bg="wine" aria-pressed="false">6 Wine</button></div>
<div class="ps-w ct-g">
<div class="ct-l">
<span class="gx-eb">Contact</span>
<h1 class="gx-h1">We've got the support you need<span class="fs">.</span></h1>
<p class="gx-lede">Revolte support is available via documentation and email, helping teams find guidance or get help quickly.</p>
<ul class="ct-ch">{''.join(chan(*c) for c in CH)}</ul>
</div>
<form action="#" class="ct-form" id="form" novalidate>
<h2>How can we help?</h2>
<div class="ct-fs">
{fld('cf-fn','First Name','firstname','text','given-name')}
{fld('cf-ln','Last Name','lastname','text','family-name')}
{fld('cf-em','Email ID','email','email','email',True)}
{fld('cf-co','Company Name','company','text','organization',True)}
{fld('cf-ms','How can we help?','message','area','',True)}
</div>
<p class="ct-ok">By submitting this, I confirm that I have read and understood the <a href="#">Privacy Policy</a></p>
<button class="ct-sub" type="submit">Submit {ARROW}</button>
</form>
</div>
</section>
<section class="faq pg-faq pz-faq" id="faq">
<div class="wrap g">
<div class="l rv"><span class="mono">FAQ</span><h2>Frequently asked questions</h2><p>Still have questions? Our team can help you!</p><a class="pz-btn" href="#form">Contact us {ARROW}</a></div>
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
main=doc.find('main');main['id']='p-gloss';main['class']=['pg','ax','ps5','gx','prc','ctc']
for l in doc.find_all('link',href='css/parts-workflows.css'): l.decompose()
rv=doc.find('link',href='css/rv.css')
if not doc.find('link',href='css/stage.css'): rv.insert_after(doc.new_tag('link',rel='stylesheet',href='css/stage.css'))
if not doc.find('link',href='css/ps5.css'): rv.insert_after(doc.new_tag('link',rel='stylesheet',href='css/ps5.css'))
g=doc.new_tag('link',rel='stylesheet',href='css/gloss.css');doc.find('link',href='css/ps5.css').insert_after(g)
p=doc.new_tag('link',rel='stylesheet',href='css/pricing.css');g.insert_after(p)
p.insert_after(doc.new_tag('link',rel='stylesheet',href='css/contact.css'))
doc.title.string='Contact Revolte | AI for Software Engineering'
m=doc.find('meta',attrs={'name':'description'})
if m: m['content']='Revolte support is available via documentation and email, helping teams find guidance or get help quickly.'
for s in doc.find_all('script',type='application/ld+json'): s.decompose()
main.clear();main.append(BS(body,'html.parser'))
open(ROOT+'/contact.html','w').write(str(doc).replace('</body>','<script src="js/pricing.js"></script>\n<script>(function(){var m=document.getElementById(\'p-gloss\'),b=[].slice.call(document.querySelectorAll(\'.ct-opt button\'));function set(n){m.setAttribute(\'data-bg\',n);b.forEach(function(x){x.setAttribute(\'aria-pressed\',x.getAttribute(\'data-bg\')===n)})}var q=/[?&]bg=([a-z]+)/.exec(location.search);if(q)set(q[1]);b.forEach(function(x){x.addEventListener(\'click\',function(){set(x.getAttribute(\'data-bg\'))})})})();</script>\n</body>'));print('contact.html built')
