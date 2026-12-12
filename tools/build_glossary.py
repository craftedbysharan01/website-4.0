#!/usr/bin/env python3
"""Build glossary.html (the glossary hub). Copy follows the Glossary artifact (PgBec1L6EU8LFN3BTv1v9X),
stored in src/glossary-terms.json; its notes, VERIFY flags and SEO blocks are internal and never on the site.
Head, nav and footer come from src/wf-base/workflows.html. Styles: css/gloss.css. Script: js/gloss.js.
The seven term guide pages (glossary-*.html) are still built by the older import. Do not hand-edit glossary.html."""
import json
from bs4 import BeautifulSoup as BS
ROOT=__file__.rsplit('/tools/',1)[0]
D=json.load(open(ROOT+'/src/glossary-terms.json'));T=D['terms'];BY={t['id']:t for t in T}
ARROW='<svg aria-hidden="true" class="gx-ar" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
SEARCH='<svg aria-hidden="true" class="gx-ic" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>'
CHEV='<svg aria-hidden="true" class="gx-ic gx-chev" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg>'
PLUS='<svg aria-hidden="true" class="gx-ic gx-plus" viewBox="0 0 24 24"><path d="M5 12h14"/><path class="v" d="M12 5v14"/></svg>'

def shell(title,desc):
    doc=BS(open(ROOT+'/src/wf-base/workflows.html').read(),'html.parser')
    main=doc.find('main');main['id']='p-gloss';main['class']=['pg','ax','ps5','gx']
    for l in doc.find_all('link',href='css/parts-workflows.css'): l.decompose()
    rv=doc.find('link',href='css/rv.css')
    if not doc.find('link',href='css/ps5.css'): rv.insert_after(doc.new_tag('link',rel='stylesheet',href='css/ps5.css'))
    doc.find('link',href='css/ps5.css').insert_after(doc.new_tag('link',rel='stylesheet',href='css/gloss.css'))
    if doc.title: doc.title.string=title
    m=doc.find('meta',attrs={'name':'description'})
    if m: m['content']=desc
    for s in doc.find_all('script',type='application/ld+json'): s.decompose()
    return doc,main

def rows(t):
    return ''.join(f'<div class="gx-r{" is-rv" if k=="In Revolte" else ""}"><dt>{k}</dt><dd>{v}</dd></div>' for k,v in t['rows'])
def entry(t):
    rel=''.join(f'<a href="#{i}">{n}</a>' for i,n in t.get('rel',[]))
    rel=f'<div class="gx-rel"><span>Related</span>{rel}</div>' if rel else ''
    guide=f'<a class="gx-guide" href="{t["guide"]}">Read the guide {ARROW}</a>' if t.get('guide') else ''
    foot=f'<div class="gx-foot">{rel}{guide}</div>' if rel or guide else ''
    body=f'<div class="gx-body"><dl>{rows(t)}</dl>{foot}</div>' if t['rows'] or foot else ''
    return (f'<details class="gx-t" data-cat="{t["cat"]}" id="{t["id"]}"><summary><span class="gx-t__h"><h3>{t["n"]}</h3><em>{t["catn"]}</em></span>'
            f'<p>{t["def"]}</p>{PLUS}</summary>{body}</details>')

letters=[]
for t in T:
    L=t['n'][0].upper()
    if not letters or letters[-1][0]!=L: letters.append([L,[]])
    letters[-1][1].append(t)
have={l for l,_ in letters}
az=''.join(f'<a href="#az-{c}">{c}</a>' if c in have else f'<span>{c}</span>' for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')
groups=''.join(f'<section class="gx-g" id="az-{l}"><b aria-hidden="true">{l}</b><div>{"".join(entry(t) for t in ts)}</div></section>' for l,ts in letters)
opts=''.join(f'<option value="{v}">{n}</option>' for v,n in D['cats'])
ent=''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in D['entity'])
# v428: About Revolte fact sheet as a bento of product cards (same words, split on the source's own separators)
E=dict(D['entity'])
def _sp(v):return [x.strip() for x in v.split(' · ') if x.strip()]
def _hd(k):return f'<span class="gx-bk">{k}</span>'
CICONS=['<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><rect height="8" rx="2" width="8" x="3" y="3"></rect> <path d="M7 11v4a2 2 0 0 0 2 2h4"></path> <rect height="8" rx="2" width="8" x="13" y="13"></rect></svg>', '<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"></path> <path d="M14 2v5a1 1 0 0 0 1 1h5"></path> <path d="M10 9H8"></path> <path d="M16 13H8"></path> <path d="M16 17H8"></path></svg>', '<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"></path> <path d="m3.3 7 8.7 5 8.7-5"></path> <path d="M12 22V12"></path></svg>', '<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83z"></path> <path d="M2 12a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 12"></path> <path d="M2 17a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 17"></path></svg>', '<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"></path> <path d="m9 12 2 2 4-4"></path></svg>', '<svg aria-hidden="true" class="ic" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 24 24"><path d="M12 16v5"></path> <path d="M16 14.639V21"></path> <path d="M20 10.656V21"></path> <path d="m22 3-8.646 8.646a.5.5 0 0 1-.708 0L9.354 8.354a.5.5 0 0 0-.707 0L2 15"></path> <path d="M4 18.463V21"></path> <path d="M8 14.656V21"></path></svg>']
MLOGO={'Anthropic': '<svg aria-hidden="true" fill="currentColor" fill-rule="evenodd" viewBox="0 0 24 24"><path d="M13.827 3.52h3.603L24 20h-3.603l-6.57-16.48zm-7.258 0h3.767L16.906 20h-3.674l-1.343-3.461H5.017l-1.344 3.46H0L6.57 3.522zm4.132 9.959L8.453 7.687 6.205 13.48H10.7z"></path></svg>', 'OpenAI': '<svg aria-hidden="true" fill="currentColor" fill-rule="evenodd" viewBox="0 0 24 24"><path d="M9.205 8.658v-2.26c0-.19.072-.333.238-.428l4.543-2.616c.619-.357 1.356-.523 2.117-.523 2.854 0 4.662 2.212 4.662 4.566 0 .167 0 .357-.024.547l-4.71-2.759a.797.797 0 00-.856 0l-5.97 3.473zm10.609 8.8V12.06c0-.333-.143-.57-.429-.737l-5.97-3.473 1.95-1.118a.433.433 0 01.476 0l4.543 2.617c1.309.76 2.189 2.378 2.189 3.948 0 1.808-1.07 3.473-2.76 4.163zM7.802 12.703l-1.95-1.142c-.167-.095-.239-.238-.239-.428V5.899c0-2.545 1.95-4.472 4.591-4.472 1 0 1.927.333 2.712.928L8.23 5.067c-.285.166-.428.404-.428.737v6.898zM12 15.128l-2.795-1.57v-3.33L12 8.658l2.795 1.57v3.33L12 15.128zm1.796 7.23c-1 0-1.927-.332-2.712-.927l4.686-2.712c.285-.166.428-.404.428-.737v-6.898l1.974 1.142c.167.095.238.238.238.428v5.233c0 2.545-1.974 4.472-4.614 4.472zm-5.637-5.303l-4.544-2.617c-1.308-.761-2.188-2.378-2.188-3.948A4.482 4.482 0 014.21 6.327v5.423c0 .333.143.571.428.738l5.947 3.449-1.95 1.118a.432.432 0 01-.476 0zm-.262 3.9c-2.688 0-4.662-2.021-4.662-4.519 0-.19.024-.38.047-.57l4.686 2.71c.286.167.571.167.856 0l5.97-3.448v2.26c0 .19-.07.333-.237.428l-4.543 2.616c-.619.357-1.356.523-2.117.523zm5.899 2.83a5.947 5.947 0 005.827-4.756C22.287 18.339 24 15.84 24 13.296c0-1.665-.713-3.282-1.998-4.448.119-.5.19-.999.19-1.498 0-3.401-2.759-5.947-5.946-5.947-.642 0-1.26.095-1.88.31A5.962 5.962 0 0010.205 0a5.947 5.947 0 00-5.827 4.757C1.713 5.447 0 7.945 0 10.49c0 1.666.713 3.283 1.998 4.448-.119.5-.19 1-.19 1.499 0 3.401 2.759 5.946 5.946 5.946.642 0 1.26-.095 1.88-.309a5.96 5.96 0 004.162 1.713z"></path></svg>', 'xAI': '<svg aria-hidden="true" fill="currentColor" fill-rule="evenodd" viewBox="0 0 24 24"><path d="M6.469 8.776L16.512 23h-4.464L2.005 8.776H6.47zm-.004 7.9l2.233 3.164L6.467 23H2l4.465-6.324zM22 2.582V23h-3.659V7.764L22 2.582zM22 1l-9.952 14.095-2.233-3.163L17.533 1H22z"></path></svg>'}
ILOGO={'GitHub': '<svg aria-hidden="true" viewBox="0 0 18 18" fill="none"><g><path d="M9.00007 0.210938C4.0301 0.210938 0 4.24034 0 9.21101C0 13.1875 2.57878 16.5611 6.15481 17.7512C6.60459 17.8345 6.76976 17.5559 6.76976 17.3182C6.76976 17.1036 6.76132 16.3946 6.75752 15.6426C4.2537 16.187 3.72537 14.5807 3.72537 14.5807C3.31594 13.5404 2.72602 13.2638 2.72602 13.2638C1.90948 12.7052 2.78761 12.7167 2.78761 12.7167C3.69134 12.7801 4.16721 13.6441 4.16721 13.6441C4.96997 15.02 6.27272 14.6223 6.78628 14.3923C6.86707 13.8106 7.1003 13.4135 7.35771 13.1888C5.35866 12.9613 3.25723 12.1895 3.25723 8.74097C3.25723 7.75835 3.60879 6.95545 4.18451 6.32517C4.09106 6.09848 3.78302 5.18316 4.2717 3.94341C4.2717 3.94341 5.02748 3.70153 6.7474 4.86598C7.46529 4.66657 8.23521 4.56659 9.00007 4.56314C9.76493 4.56659 10.5355 4.6665 11.2547 4.86598C12.9725 3.7016 13.7272 3.94348 13.7272 3.94348C14.2171 5.18309 13.9089 6.09855 13.8155 6.32517C14.3925 6.95545 14.7417 7.75835 14.7417 8.74097C14.7417 12.1977 12.6363 12.9589 10.6322 13.1817C10.955 13.461 11.2426 14.0087 11.2426 14.8484C11.2426 16.0526 11.2322 17.0217 11.2322 17.3182C11.2322 17.5577 11.3942 17.8384 11.8504 17.7499C15.4245 16.5586 18 13.1862 18 9.21108C18 4.24034 13.9705 0.210938 9.00007 0.210938Z" fill="#161614"/></g></svg>', 'Jira': '<svg aria-hidden="true" viewBox="0 0 18 18" fill="none"><g><path d="M17.2025 0H8.5575C8.55748 0.512487 8.6584 1.01996 8.85452 1.49344C9.05063 1.96692 9.33808 2.39713 9.70046 2.75951C10.0628 3.1219 10.4931 3.40935 10.9665 3.60546C11.44 3.80157 11.9475 3.9025 12.46 3.90248H14.0525V5.44008C14.0539 7.5934 15.7991 9.3387 17.9524 9.3401V0.749953C17.9524 0.335883 17.6168 0 17.2025 0Z" fill="#2684FF"/><path d="M12.925 4.30762H4.28003C4.28137 6.46094 6.02659 8.20623 8.17998 8.20764H9.77249V9.75016C9.77523 11.9035 11.5217 13.6476 13.675 13.6476V5.05771C13.675 4.6435 13.3392 4.30762 12.925 4.30762Z" fill="url(#paint0_linear_176_4798)"/><path d="M8.64499 8.6123H0C0 10.7676 1.74727 12.5148 3.90248 12.5148H5.49998V14.0523C5.50139 16.2037 7.24359 17.9482 9.39502 17.9523V9.36233C9.39502 8.94812 9.0592 8.6123 8.64499 8.6123Z" fill="url(#paint1_linear_176_4798)"/></g><defs><linearGradient id="paint0_linear_176_4798" x1="13.49" y1="4.32265" x2="9.8349" y2="8.13659" gradientUnits="userSpaceOnUse"><stop offset="0.18" stop-color="#0052CC"/><stop offset="1" stop-color="#2684FF"/></linearGradient><linearGradient id="paint1_linear_176_4798" x1="9.45749" y1="8.6548" x2="5.22947" y2="12.8146" gradientUnits="userSpaceOnUse"><stop offset="0.18" stop-color="#0052CC"/><stop offset="1" stop-color="#2684FF"/></linearGradient></defs></svg>', 'Figma': '<svg aria-hidden="true" viewBox="0 0 18 18" fill="none"><g><path d="M6 18C7.656 18 9 16.656 9 15V12H6C4.344 12 3 13.344 3 15C3 16.656 4.344 18 6 18Z" fill="#0ACF83"/><path d="M3 9C3 7.344 4.344 6 6 6H9V12H6C4.344 12 3 10.656 3 9Z" fill="#A259FF"/><path d="M3 3C3 1.344 4.344 0 6 0H9V6H6C4.344 6 3 4.656 3 3Z" fill="#F24E1E"/><path d="M9 0H12C13.656 0 15 1.344 15 3C15 4.656 13.656 6 12 6H9V0Z" fill="#FF7262"/><path d="M15 9C15 10.656 13.656 12 12 12C10.344 12 9 10.656 9 9C9 7.344 10.344 6 12 6C13.656 6 15 7.344 15 9Z" fill="#1ABCFE"/></g></svg>', 'MCP': '<svg aria-hidden="true" viewBox="0 0 18 18" fill="none"><g><path d="M12.5944 0.915663C13.3175 1.63882 13.6124 2.62819 13.4789 3.56842C14.4191 3.43484 15.4084 3.72973 16.1319 4.45314L16.1684 4.48964C17.3893 5.71055 17.3893 7.69011 16.1684 8.91101L9.77034 15.3091C9.73129 15.3482 9.70935 15.4012 9.70935 15.4564C9.70935 15.5117 9.73129 15.5646 9.77034 15.6037L11.0841 16.9175C11.3283 17.1618 11.3283 17.5576 11.0841 17.8019C10.8399 18.046 10.444 18.046 10.1998 17.8019L8.88613 16.488C8.31632 15.9183 8.31632 14.9945 8.88613 14.4248L15.2841 8.02674C16.0167 7.29417 16.0167 6.10648 15.2838 5.3736L15.2473 5.33709C14.5239 4.61368 13.3566 4.60465 12.622 5.30994L12.5944 5.33709L7.25185 10.6796C7.00769 10.9238 6.61181 10.9238 6.36764 10.6796C6.12341 10.4354 6.12341 10.0395 6.36764 9.79535L11.7101 4.45282C12.4427 3.72019 12.4427 2.53257 11.7101 1.79994C10.9776 1.06743 9.78985 1.06743 9.05729 1.79994L1.9831 8.87425C1.73887 9.11842 1.34299 9.11842 1.09882 8.87425C0.854592 8.63008 0.854592 8.23415 1.09882 7.98998L8.17301 0.915726C9.39398 -0.305242 11.3735 -0.305305 12.5944 0.915663ZM10.8259 2.68434C11.0701 2.92851 11.0701 3.32438 10.8259 3.56855L5.5939 8.80055C4.86127 9.53312 4.86127 10.7208 5.5939 11.4534C6.3264 12.1859 7.51415 12.1859 8.24672 11.4534L13.4787 6.22143C13.7229 5.97726 14.1188 5.97726 14.3629 6.22143C14.6072 6.4656 14.6072 6.86154 14.3629 7.10564L9.13093 12.3377C7.91009 13.5585 5.93053 13.5585 4.70956 12.3377C3.48872 11.1167 3.48872 9.13718 4.70956 7.91627L9.94156 2.68427C10.1858 2.44011 10.5817 2.44017 10.8259 2.68434Z" fill="black"/></g></svg>'}
SEALS='<svg class="seal" viewBox="0 0 80 80" role="img" aria-label="SOC 2 Type 2"><defs><path id="sr-gx" d="M40,40 m-29,0 a29,29 0 1,1 58,0 a29,29 0 1,1 -58,0"/></defs><circle cx="40" cy="40" r="38" class="s1"/><circle cx="40" cy="40" r="22" class="s2"/><text class="st"><textPath href="#sr-gx" startOffset="0" textLength="178">INDEPENDENTLY AUDITED · SECURITY · </textPath></text><text x="40" y="41" class="sb" text-anchor="middle">SOC 2</text><text x="40" y="51" class="ss" text-anchor="middle">TYPE 2</text><circle cx="40" cy="25.5" r="1.6" class="sd"/></svg><svg class="seal" viewBox="0 0 80 80" role="img" aria-label="GDPR compliant"><circle cx="40" cy="40" r="38" class="s1"/><circle cx="40" cy="40" r="22" class="s2"/><circle cx="69.00" cy="40.00" r="1.5" class="sd"/><circle cx="65.11" cy="54.50" r="1.5" class="sd"/><circle cx="54.50" cy="65.11" r="1.5" class="sd"/><circle cx="40.00" cy="69.00" r="1.5" class="sd"/><circle cx="25.50" cy="65.11" r="1.5" class="sd"/><circle cx="14.89" cy="54.50" r="1.5" class="sd"/><circle cx="11.00" cy="40.00" r="1.5" class="sd"/><circle cx="14.89" cy="25.50" r="1.5" class="sd"/><circle cx="25.50" cy="14.89" r="1.5" class="sd"/><circle cx="40.00" cy="11.00" r="1.5" class="sd"/><circle cx="54.50" cy="14.89" r="1.5" class="sd"/><circle cx="65.11" cy="25.50" r="1.5" class="sd"/><text x="40" y="41" class="sb" text-anchor="middle">GDPR</text><text x="40" y="51" class="ss" text-anchor="middle">COMPLIANT</text></svg>'
CK2='<svg aria-hidden="true" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
XX2='<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg>'
def _bento():
    o=[]
    cat=_sp(E['Category'])
    o.append(f'<div class="gx-bc gx-bc--hero">{_hd("Tagline")}<p class="gx-bc__tag">{E["Tagline"]}</p><div class="gx-bc__foot">{_hd("Category")}<div class="gx-pills">'+''.join(f'<span>{c}</span>' for c in cat)+'</div></div></div>')
    comp=_sp(E['Components'])
    o.append(f'<div class="gx-bc gx-bc--comp">{_hd("Components")}<ol class="gx-stack">'+''.join(f'<li style="--k:{i}"><i>{CICONS[i]}</i><b>{c}</b></li>' for i,c in enumerate(comp))+'</ol></div>')
    runs=_sp(E['Runs'])
    o.append(f'<div class="gx-bc gx-bc--runs">{_hd("Runs")}<ul class="gx-runs">'+''.join(f'<li class="{"is-soon" if "coming soon" in r else ""}"><i></i>{r}</li>' for r in runs)+'</ul></div>')
    o.append(f'<div class="gx-bc gx-bc--models">{_hd("Models")}<p>{E["Models"]}</p><div class="gx-mdl gx-logos" aria-hidden="true">'+''.join(f'<span>{v}{k}</span>' for k,v in MLOGO.items())+'</div></div>')
    ig=_sp(E['Integrations'])
    o.append(f'<div class="gx-bc gx-bc--int">{_hd("Integrations")}<ul class="gx-chk">'+''.join(f'<li>{CK2}{x}</li>' for x in ig)+'</ul><div class="gx-mdl gx-logos" aria-hidden="true">'+''.join(f'<span>{v}{k}</span>' for k,v in ILOGO.items())+'</div></div>')
    sec=_sp(E['Security'])
    o.append(f'<div class="gx-bc gx-bc--sec">{_hd("Security")}<div class="gx-seals seals">'+SEALS+'</div><ul class="gx-chk">'+''.join(f'<li>{CK2}{("No training on customer code" if x.startswith("Customer code never used") else x)}</li>' for x in sec[2:])+'</ul></div>')
    isn=E['Is not']
    parts=[x.strip() for x in isn.replace(', or ',', ').split(', ')]
    o.append(f'<div class="gx-bc gx-bc--not">{_hd("Is not")}<p class="gx-sr">{isn}</p><ul class="gx-nots" aria-hidden="true">'+''.join(f'<li>{XX2}<s>{x[0].upper()+x[1:]}</s></li>' for x in parts)+'</ul></div>')
    return '<div class="gx-bento gx-rv" style="--d:1">'+''.join(o)+'</div>'
BENTO=_bento()
import re as _re
def _first(tid):
    t=BY.get(tid)
    if not t:return ''
    s=_re.sub(r'<[^>]+>','',t['def']).strip()
    m=_re.match(r'(.+?[.!?])(\s|$)',s)
    return m.group(1) if m else s
# v447 (Partha, Secoda reference): tab cards on top; panel with the category's terms as an accordion beside a window that shows the open term
CMIMG=['assets/img/platform.jpg','assets/img/workflows-and-agents.jpg','assets/img/governance.jpg','assets/img/context-studio.jpg']
CMIC=[CICONS[3],CICONS[0],CICONS[4],CICONS[1]]
CHV='<svg aria-hidden="true" class="gx-ac__cv" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>'
ARW='<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
def _win(c,t,nm):
    T=BY[t];rows=''.join(f'<li><span>{k}</span><p>{v}</p></li>' for k,v in T.get('rows',[]))
    rel=''.join(f'<i>{n}</i>' for _,n in T.get('rel',[])[:3])
    return (f'<div class="gx-wn"><div class="gx-wn__bar"><i></i><i></i><i></i><span>Revolte glossary</span></div><div class="gx-wn__b">'
            f'<span class="gx-wn__k">{c["h"]}</span><h4>{nm}</h4><p class="gx-wn__d">{_first(t)}</p><ul>{rows}</ul>'+(f'<div class="gx-wn__rel"><span>Related</span>{rel}</div>' if rel else '')+'</div></div>')
def _pane(i,c):
    acc=''.join(f'<div class="gx-ac{" is-on" if k==0 else ""}"><button type="button" aria-expanded="{"true" if k==0 else "false"}"><b>{nm}</b>{CHV}</button><div class="gx-ac__b"><div><p>{_first(t)}</p><a class="gx-ac__a" href="#{t}">Read definition {ARW}</a></div></div></div>' for k,(t,nm) in enumerate(c['a']))
    scr=''.join(f'<div class="gx-sc{" is-on" if k==0 else ""}" style="background-image:url({CMIMG[i]})">{_win(c,t,nm)}</div>' for k,(t,nm) in enumerate(c['a']))
    return f'<div class="gx-pane gx-pane--s{" is-on" if i==0 else ""}" role="tabpanel"{"" if i==0 else " hidden"}><div class="gx-acc">{acc}</div><div class="gx-scv" aria-hidden="true">{scr}</div></div>'
cmap=('<div class="gx-tabs gx-tabs--c" role="tablist">'+''.join(f'<button aria-selected="{"true" if i==0 else "false"}" class="gx-tab{" is-on" if i==0 else ""}" role="tab" type="button"><i>{CMIC[i]}</i><b>{c["h"]}</b><span>{c["p"]}</span></button>' for i,c in enumerate(D['cmap']))+'</div>'
      +''.join(_pane(i,c) for i,c in enumerate(D['cmap'])))
F=BY['t-ai-sdlc']
guides=''.join(f'<a href="{t["guide"]}"><b>{t["n"]}</b>{ARROW}</a>' for t in T if t.get('guide') and t['id']!='t-ai-sdlc-platform')

# v414 hero (Partha): a line-drawn globe with gently moving meridians (SVG, no 3D, no interaction), a frosted search bar as
# the focus, and a background pattern of tiny repeating A to Z letters that grow under the pointer and jump to that letter.
import math
LET=[g for g in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' if any(t['n'][:1].upper()==g for t in T)]
def _lineglobe():
    R=200;c=210;o=[f'<circle class="gx-lg__o" cx="{c}" cy="{c}" r="{R}"/>']
    for lat in (-60,-40,-20,0,20,40,60):
        y=c-R*math.sin(math.radians(lat));rx=R*math.cos(math.radians(lat))
        o.append(f'<ellipse class="gx-lg__p" cx="{c}" cy="{y:.1f}" rx="{rx:.1f}" ry="{rx*.16:.1f}"/>')
    n=9;dur=36
    for k in range(n):
        ph=180/n*k
        vals=';'.join(f'{R*abs(math.cos(math.radians(ph+j*15))):.1f}' for j in range(13))
        o.append(f'<ellipse class="gx-lg__m" cx="{c}" cy="{c}" rx="{R*abs(math.cos(math.radians(ph))):.1f}" ry="{R}"><animate attributeName="rx" dur="{dur}s" repeatCount="indefinite" values="{vals}" calcMode="linear"/></ellipse>')
    o.append(f'<circle class="gx-lg__glint" cx="{c}" cy="{c}" r="{R}" pathLength="100"/>')
    o.append(f'<ellipse class="gx-lg__glint gx-lg__glint--2" cx="{c}" cy="{c}" rx="{R}" ry="{R*.16:.1f}" pathLength="100"/>')
    return f'<svg class="gx-lg" viewBox="0 0 420 420" aria-hidden="true">{"".join(o)}</svg>'
LGLOBE=_lineglobe()

GDS=[t for t in T if t.get('guide') and t['id']!='t-ai-sdlc-platform']
GCV=dict(zip(['glossary-ai-sdlc.html','glossary-ai-software-factory.html','glossary-agentic-sdlc.html','glossary-ai-engineering-workflows.html','glossary-context-engineering.html','glossary-long-running-agents.html','glossary-agent-governance.html'],
 ['platform-and-context','governance-and-trust','agentic-sdlc','why-we-build-it-this-way','evidence-and-quality','leadership-and-operating-model','platform-and-context']))
def _gcards():
    o=''
    for j,t in enumerate(GDS):
        side='l' if j<4 else 'r'
        cv=GCV.get(t['guide'],'platform-and-context')
        o+=f'<a class="gx-gc gx-gc--{side}" data-i="{j}" href="{t["guide"]}" style="--gi:{j}"><b>{t["n"]}</b></a>'
    return f'<svg class="gx-gw" aria-hidden="true"></svg>{o}'
GCARDS=_gcards()
AZP='<div class="gx-azp" id="gazp" aria-hidden="true"></div>'

body=f'''
<section class="gx-gb gx-gb--l" id="ggb" data-let="{''.join(LET)}">
{AZP}
<div class="ps-w">
<div class="gx-gb__t"><h1 class="gx-h1">The language of AI software delivery, explained in practice<span class="fs">.</span></h1>
<p class="gx-lede">What each term means, how it shows up in real engineering work, how Revolte applies it, and what it's often confused with.</p></div>
<div class="gx-gb__s">
{LGLOBE}
{GCARDS}
<form class="gx-hq gx-gb__q" id="ghf" role="search">{SEARCH}<label class="gx-sr" for="ghq">Search terms</label><input autocomplete="off" id="ghq" placeholder="Search {len(T)} terms" type="search"/><button aria-label="Search" type="submit">{ARROW}</button></form>
</div>
<nav aria-label="Guides" class="gx-gl gx-gl--m gx-rv"><span class="gx-eb">Read the guide</span><div>{guides}</div></nav>
</div>
</section>
<section class="gx-sec gx-about dark">
<div class="ps-w">
<div class="gx-ab gx-rv"><span class="gx-eb">About Revolte</span><div><h2>Revolte is an AI SDLC platform.</h2>
<p>Revolte runs engineering work as governed AI workflows. <span>Long-running agents plan, build, test, secure, modernise and operate software, around the clock, in Revolte's cloud, the customer's cloud or locally. People define the intent, approve the outcomes and sign off every run.</span></p></div></div>
{BENTO}
</div>
</section>
<section class="gx-sec gx-map dark">
<div class="ps-w">
<div class="gx-head gx-rv"><span class="gx-eb">How the terms fit together</span><h2 class="gx-h2">From category to components.</h2></div>
<div class="gx-cmx gx-rv" id="gcm">{cmap}</div>
</div>
</section>
<section class="gx-sec gx-all" id="all">
<div class="ps-w">
<div class="gx-head gx-head--tools gx-rv"><div><span class="gx-eb">All terms</span><h2 class="gx-h2">Browse every term, A to Z.</h2></div>
<div class="gx-tools" role="search"><label class="gx-q">{SEARCH}<span class="gx-sr">Search terms</span><input autocomplete="off" id="gq" placeholder='Search terms, such as "MCP" or "flaky"' type="search"/></label>
<label class="gx-sel"><span class="gx-sr">Category</span><select aria-label="Category" id="gc">{opts}</select>{CHEV}</label></div></div>
<nav aria-label="Jump to letter" class="gx-az" id="gaz">{az}</nav>
<div class="gx-list" id="gl">{groups}</div>
<p class="gx-empty" hidden id="ge">No matching term. <a href="#">Suggest one</a> and we'll add it.</p>
</div>
</section>
<section class="gx-sec gx-close dark">
<div class="ps-w gx-close__g"><div class="gx-rv"><h2 class="gx-h2">See these ideas working in one platform.</h2><p class="gx-sub">Run a governed AI workflow on your own repository on the free plan.</p></div>
<div class="gx-close__c gx-rv" style="--d:1"><a class="gx-btn gx-btn--w" href="#">Start free {ARROW}</a><a class="gx-btn gx-btn--od" href="#">Book a demo</a></div></div>
</section>
'''
doc,main=shell('AI SDLC Glossary: Agentic Software Engineering Terms | Revolte',"Definitions, practical context and Revolte's approach for the key terms in AI software delivery, from AI SDLC and AI software factory to agent governance.")
main.clear();main.append(BS(body,'html.parser'))
open(ROOT+'/glossary.html','w').write(str(doc).replace('family=Geist+Mono:wght@400&amp;display','family=Geist+Mono:wght@400&amp;family=Cinzel:wght@400;500&amp;display').replace('</body>','<script src="js/gloss.js"></script>\n</body>'));print('glossary.html built')
