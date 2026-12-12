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
CH=[('life','Facing Issues or Errors?','Email us at <a href="mailto:support@revolte.ai">support@revolte.ai</a> with a brief description of the issue (include your project name if available).'),
    ('users','Join our Community','<a href="https://github.com/revolte-ai" rel="noopener" target="_blank">Join Revolte</a> to connect with developers and get updates.'),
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
    inp=(f'<textarea id="{i}" name="{name}" required rows="4"></textarea>' if typ=='area' else f'<input autocomplete="{ac}" id="{i}" name="{name}" required type="{typ}"/>')
    return f'<div class="ct-f{" ct-f--w" if full else ""}"><label for="{i}">{label}</label>{inp}</div>'
faq=''.join(f'<div class="q"><button aria-expanded="false" type="button">{q}{PLUS}</button><div class="a" role="region">{"".join(f"<p>{x}</p>" for x in a)}</div></div>' for q,a in FAQ)
body=f'''
<section class="ct-hero dark">
<div aria-hidden="true" class="ct-ph"></div>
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
open(ROOT+'/contact.html','w').write(str(doc).replace('</body>','<script src="js/pricing.js"></script>\n</body>'));print('contact.html built')
