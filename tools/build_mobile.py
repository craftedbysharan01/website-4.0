"""Builds the phone homepage (<main id="m">) from the desktop markup in index.html.

The phone page is its own layout, shown only below 761px (css/mobile.css). Its copy,
icons, logos and product cards are pulled from the desktop sections at build time so
the two never drift apart. Run after any desktop content change:
    python3 tools/build_mobile.py
"""
import copy, re, sys
from bs4 import BeautifulSoup

PATH = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
html = open(PATH, encoding='utf-8').read()
html = re.sub(r'\n?<!--M:START-->.*?<!--M:END-->\n?', '\n', html, flags=re.S)
soup = BeautifulSoup(html, 'lxml')
q = soup.select_one
qa = soup.select

def svg(el):
    s = el if el.name == 'svg' else el.find('svg')
    s = copy.copy(s)
    s['aria-hidden'] = 'true'
    for a in ('role', 'aria-label'):
        if a in s.attrs: del s[a]
    return str(s)

import base64, hashlib, os
def asset(src, name):
    m = re.match(r'data:image/(jpeg|png|webp);base64,(.+)', src, re.S)
    if not m: return src
    ext = 'jpg' if m.group(1) == 'jpeg' else m.group(1)
    os.makedirs('assets/m', exist_ok=True)
    path = f'assets/m/{name}.{ext}'
    open(path, 'wb').write(base64.b64decode(m.group(2)))
    return path

def text(el):
    return el.get_text(' ', strip=True)

ARROW = svg(q('.om .head a.link'))            # arrow right
ARROW_UP = svg(q('section.close .cprompt .btn'))  # arrow up
PLAY = svg(q('#film .play'))

# ---------- hero
chips = ''.join(
    f'<button type="button" class="m-chip" data-p="{c["data-p"]}">{svg(c)}<span>{text(c)}</span></button>'
    for c in qa('.hero .chips .chip'))
logos = ''.join(f'<li>{str(c.find("svg"))}</li>' for c in qa('.hero .trust .cl'))

# ---------- definition
DEF = text(q('#def'))
vps = ''.join(
    f'<li><span class="m-ic">{svg(v.select_one(".vp-ic"))}</span><div><h3>{text(v.h3)}</h3><p>{text(v.p)}</p></div></li>'
    for v in qa('.vp .vp-i'))

# ---------- operating model
tabs = [text(b) for b in qa('#om .omx-tabs button')]
caps = ['You set the goal, the constraints and the risk you will accept.',
        'Long-running agents work the task in a sandbox, grounded in your context.',
        'A run closes on a re-scan, a parity check or a red-then-green test. Not on a claim.']
oms = ''
for i, c in enumerate(qa('#om .omx-card')):
    oms += (f'<li class="m-om__step"><span class="m-om__n">{tabs[i]}</span>'
            f'<div class="m-om__card"><span class="m-ic m-ic--light">{svg(c.select_one(".ico"))}</span>'
            f'<div><h3>{text(c.h3)}</h3><p>{text(c.p)}</p></div><em>{text(c.em)}</em></div>'
            f'<p class="m-om__cap">{caps[i]}</p></li>')

# ---------- platform
panes = {p['data-px']: p for p in qa('#pfa .pane')}
items = ''
for t in sorted(qa('#pfa .pt'), key=lambda t: int(t['data-i'])):
    i = t['data-i']
    pane = copy.copy(panes[i])
    for el in pane.select('[id]'):
        del el['id']
    pane['class'] = ['pane', 'on']
    lab = text(t.select_one('.mono'))
    num, word = lab.split(' ', 1)
    open_ = i == '0'
    items += (f'<li class="m-acc{" is-open" if open_ else ""}">'
              f'<h3><button type="button" aria-expanded="{"true" if open_ else "false"}" aria-controls="m-pf-{i}" id="m-pfb-{i}">'
              f'<span class="m-acc__n">{num}</span><span class="m-acc__t">{text(t.h3)}</span><span class="m-acc__k">{word}</span><i aria-hidden="true"></i></button></h3>'
              f'<div class="m-acc__p" id="m-pf-{i}" role="region" aria-labelledby="m-pfb-{i}"{"" if open_ else " hidden"}>'
              f'<p>{text(t.p)}</p><div class="m-px" aria-hidden="true"><div class="pxw m-pxw">{pane}</div></div></div></li>')
PF_H = text(q('#platform .head h2'))
PF_S = text(q('#platform .head .sub'))

# ---------- integrations
il = q('.integ-b .icard .l')
runs = ''.join(f'<li>{svg(s)}{text(s)}</li>' for s in il.select('.iruns span'))
seen, tiles = set(), ''
for el in qa('#orbit .orb') + qa('#orbpool i'):
    s = el.find('svg')
    if not s: continue
    key = re.sub(r'\s+', '', str(s.find('path') or s))[:400]
    if key in seen: continue
    seen.add(key)
    tiles += f'<li>{str(s)}</li>'
    if len(seen) == 15: break

# ---------- templates
UC_H = text(q('.uc .head h2'))
UC_L = q('.uc .head a')

# ---------- doors
doors = ''
for n, d in enumerate(qa('#pdoors .pdoor')):
    img = d.select_one('img')
    btns = d.select('.cta a')
    doors += (f'<li class="m-door rv"><img src="{asset(img["src"], f"door-{n+1}")}" alt="" loading="lazy">'
              f'<h3>{text(d.h3)}</h3><p>{text(d.p)}</p><div class="m-door__cta">'
              f'<a class="m-btn m-btn--ink" href="{btns[0]["href"]}">{text(btns[0])}</a>'
              f'<a class="m-link" href="{btns[1]["href"]}">{text(btns[1])} {ARROW}</a></div></li>')
ST_H = text(q('#start .head h2')); ST_S = text(q('#start .head .sub'))

# ---------- enterprise
el_ = q('.ent-l')
seals = ''.join(str(s) for s in el_.select('.seals > svg'))
ents = ''.join(f'<li><span class="m-ic m-ic--dark">{svg(t.i)}</span><h3>{text(t.h3)}</h3><p>{text(t.p)}</p></li>'
               for t in qa('.ent-g .ent-t'))

# ---------- proof
how = q('.oxt-how')
awards = ''.join(f'<li>{"".join(str(x) for x in s.contents if getattr(x,"name",None) in ("svg","img"))}<span>{text(s)}</span></li>' for s in how.select('.aw span'))

# ---------- essays
essays = ''
for n, a in enumerate(qa('#povlist .thesis')):
    img = a.select_one('img.cov')
    essays += (f'<li><a class="m-essay" href="{a["href"]}"><img src="{asset(img["src"], f"essay-{n+1}")}" alt="" loading="lazy">'
               f'<span><small>{text(a.select_one(".side .mono"))}</small><b>{text(a.select_one(".side b"))}</b></span></a></li>')
PV_H = text(q('.pov .head h2'))
PV_L = q('.pov a.more')

# ---------- faq
faq = ''.join(f'<details class="m-q"><summary>{text(x.button)}<i aria-hidden="true"></i></summary><div class="m-q__a">{x.select_one(".a").decode_contents()}</div></details>'
              for x in qa('#qs .q'))
fl = q('.faq .l')

# ---------- close
cl = q('section.close .wrap')

M = f'''<!--M:START-->
<main id="m" class="m">
<section class="m-hero" aria-labelledby="m-h1">
  <div class="m-hero__bg" aria-hidden="true"></div>
  <div class="m-hero__in">
    <h1 id="m-h1">Your <span class="m-nw">always-on</span> software factory</h1>
    <form class="m-prompt" id="m-prompt" action="#m-start">
      <label class="m-sr" for="m-pin">Describe the work for Revolte</label>
      <textarea id="m-pin" name="work" rows="3" placeholder="Describe the work. Fix a bug"></textarea>
      <button class="m-go" type="submit" aria-label="Start building">{ARROW_UP}</button>
    </form>
    <div class="m-chips" role="group" aria-label="Example tasks">{chips}</div>
  </div>
  <div class="m-hero__logos"><p>Trusted by engineering teams at</p><ul>{logos}</ul></div>
</section>

<section class="m-film" aria-label="Product film">
  <button class="m-film__frame" type="button" aria-label="Play the product film"><span class="m-film__play">{PLAY}</span></button>
  <p class="m-film__cap">Watch a ticket become a signed-off pull request</p>
</section>

<section class="m-def">
  <p class="m-def__s" id="m-def">{DEF}</p>
  <ul class="m-vp">{vps}</ul>
</section>

<section class="m-om m-dark" aria-labelledby="m-om-h">
  <div class="m-om__bg" aria-hidden="true"></div>
  <h2 id="m-om-h">Humans define intent<span class="m-dot">.</span><br>Revolte executes<span class="m-dot">.</span></h2>
  <ol class="m-om__steps">{oms}</ol>
  <a class="m-link m-link--light" href="#m-pov">Read the manifesto {ARROW}</a>
</section>

<section class="m-pf m-dark" id="m-platform" aria-labelledby="m-pf-h">
  <p class="m-eye">Platform</p>
  <h2 id="m-pf-h">{PF_H}</h2>
  <p class="m-sub">{PF_S}</p>
  <ul class="m-accs">{items}</ul>
  <div class="m-int">
    <h3>{text(il.h3)}</h3>
    <p>{text(il.p)}</p>
    <p class="m-int__k">Runs in</p>
    <ul class="m-int__runs">{runs}</ul>
    <ul class="m-int__tiles" aria-label="Tools Revolte connects to">{tiles}</ul>
  </div>
</section>

<section class="m-uc m-dark" aria-labelledby="m-uc-h">
  <h2 id="m-uc-h">{UC_H}</h2>
  <div class="m-uc__tabs" role="tablist" aria-label="Filter templates by stage" id="m-tgf"></div>
  <ul class="m-uc__grid" id="m-tgg"></ul>
  <a class="m-link m-link--light" href="{UC_L['href']}">{text(UC_L)} {ARROW}</a>
</section>

<section class="m-start" id="m-start" aria-labelledby="m-st-h">
  <h2 id="m-st-h">{ST_H}</h2>
  <p class="m-sub">{ST_S}</p>
  <ul class="m-doors">{doors}</ul>
</section>

<section class="m-ent m-dark" aria-labelledby="m-ent-h">
  <p class="m-eye">{text(el_.select_one(".mono"))}</p>
  <h2 id="m-ent-h">{text(el_.h2)}</h2>
  <p class="m-sub">{text(el_.p)}</p>
  <div class="m-seals">{seals}</div>
  <ul class="m-ent__g">{ents}</ul>
  <a class="m-link m-link--light" href="{el_.select_one("a")["href"]}">{text(el_.select_one("a"))} {ARROW}</a>
</section>

<section class="m-proof m-dark" aria-label="Results">
  <div class="m-stat"><p><small>Up to</small><b>8x</b><span>faster release cycles</span></p></div>
  <p class="m-proof__how">{text(how.p)}</p>
  <ul class="m-awards">{awards}</ul>
</section>

<section class="m-pov m-dark" id="m-pov" aria-labelledby="m-pov-h">
  <h2 id="m-pov-h">{PV_H}</h2>
  <ul class="m-essays">{essays}</ul>
  <a class="m-link m-link--light" href="{PV_L['href']}">{text(PV_L)} {ARROW}</a>
</section>

<section class="m-faq" aria-labelledby="m-faq-h">
  <p class="m-eye">{text(fl.select_one(".mono"))}</p>
  <h2 id="m-faq-h">{text(fl.h2)}</h2>
  <div class="m-faq__list">{faq}</div>
  <div class="m-faq__talk"><p>{text(fl.p)}</p><a class="m-btn m-btn--ghost" href="{fl.a["href"]}">{text(fl.a)}</a></div>
</section>

<section class="m-close m-dark" aria-labelledby="m-close-h">
  <div class="m-close__bg" aria-hidden="true"></div>
  <h2 id="m-close-h">Hand over the ticket<br><span>Sign off the result</span><span class="m-dot">.</span></h2>
  <form class="m-prompt m-prompt--close" action="#m-start">
    <label class="m-sr" for="m-cin">Describe what to build or fix</label>
    <textarea id="m-cin" name="work" rows="3" placeholder="Describe what to build or fix"></textarea>
    <button class="m-go" type="submit" aria-label="Start building">{ARROW_UP}</button>
  </form>
  <p class="m-close__foot">Free plan, no credit card <a href="{cl.select_one(".cfoot a")["href"]}">Book a demo {ARROW}</a></p>
</section>
</main>
<!--M:END-->
'''

i = html.index('</header>') + len('</header>')
out = html[:i] + '\n' + M + html[i:]
open(PATH, 'w', encoding='utf-8').write(out)
print('mobile block', len(M), 'bytes')
