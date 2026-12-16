"""Build terms.html, privacy.html, cookies.html from src/legal/*.md (copy verbatim from revolte.ai, Dec 16 2026).
Shell (head, nav, footer, scripts) is taken from the blog article template. Safe to re-run."""
import re, html
SHELL = 'blog-why-a-test-that-passes-twice-is-discarded.html'
COVER = {'terms': ('governance-and-trust', '30% 60%'), 'privacy': ('evidence-and-quality', '60% 30%'), 'cookies': ('agentic-sdlc', '40% 60%')}
PAGES = [
  ('terms', 'Terms and conditions', 'Revolte Terms of Service: the terms that govern your use of the Revolte platform, operated by Poddle.io Ltd.'),
  ('privacy', 'Privacy policy', 'How Revolte collects, uses, discloses and safeguards your personal data.'),
  ('cookies', 'Cookie policy', 'How Revolte uses cookies and similar tracking technologies, and how to manage your preferences.'),
]
LOCAL = {'https://revolte.ai/privacy': 'privacy.html', 'https://revolte.ai/terms': 'terms.html', 'https://revolte.ai/cookies': 'cookies.html', 'https://revolte.ai/pricing': 'pricing.html'}

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    def link(m):
        txt, url = m.group(1), m.group(2)
        href = LOCAL.get(url.rstrip('/'), url)
        ext = '' if href.endswith('.html') or href.startswith('mailto:') else ' target="_blank" rel="noopener"'
        return f'<a href="{href}"{ext}>{txt}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, t)

def slug(t, used):
    s = re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:60] or 's'
    b, i = s, 2
    while s in used: s = f'{b}-{i}'; i += 1
    used.add(s); return s

def convert(md):
    blocks = [b for b in md.strip().split('\n\n') if b.strip()]
    title = blocks.pop(0)[2:].strip()
    lede = None
    if blocks and not blocks[0].startswith('#') and re.match(r'(Last updated|Effective Date)', blocks[0]):
        lede = blocks.pop(0)
    secs, cur, used = [], {'h': None, 'id': 'intro', 'body': []}, set()
    lst = None
    def flush_list():
        nonlocal lst
        if lst: cur['body'].append('<ul class="bl-ul lg-ul">' + ''.join(f'<li>{inline(x)}</li>' for x in lst) + '</ul>'); lst = None
    for b in blocks:
        if b.startswith('## '):
            flush_list(); secs.append(cur); h = b[3:].strip(); cur = {'h': h, 'id': slug(h, used), 'body': []}
        elif b.startswith('### '):
            flush_list(); cur['body'].append(f'<h3>{inline(b[4:].strip())}</h3>')
        elif b.startswith('- '):
            lst = (lst or []) + [b[2:].strip()]
        else:
            flush_list(); cur['body'].append(f'<p>{inline(b)}</p>')
    flush_list(); secs.append(cur)
    secs = [s for s in secs if s['h'] or s['body']]
    return title, lede, secs

def parts(shell):
    i = shell.index('<span class="bl-cv bl-cv--l'); j = shell.index('<svg', i); k = shell.index('</svg>', j) + 6
    graph = shell[j:k]
    li = shell.index('<svg', shell.index('aria-label="Revolte home"')); lk = shell.index('</svg>', li) + 6
    logo = shell[li:lk]
    a = shell.index('<section class="bl-close">'); b = shell.index('</section>', a) + 10
    return graph, logo, shell[a:b]

def cover(key, label, cls, graph, logo):
    img, pos = COVER[key]
    return (f'<span class="bl-cv bl-cv--l lg-cv {cls}"><i style="background-image:url(assets/blog/cv-{img}.jpg);background-position:{pos}"></i>'
            f'<i aria-hidden="true" class="bl-cv__g"></i>{graph}<span class="lg-cv__in" aria-hidden="true"><span class="lg-cv__logo">{logo}</span><b class="lg-cv__t">{label}</b></span></span>')

def build(key, label, desc, shell):
    graph, logo, close = parts(shell)
    title, lede, secs = convert(open(f'src/legal/{key}.md').read())
    toc = [s for s in secs if s['h']]
    others = [(k, l, d) for k, l, d in PAGES if k != key]
    crumb = f'<nav aria-label="Breadcrumb" class="bl-crumb"><span>Legal</span><span>/</span><a href="{key}.html">{label}</a></nav>'
    meta = '<dl class="bl-meta"><div><dt>Category</dt><dd>Legal</dd></div><div><dt>Company</dt><dd>Poddle.io Ltd</dd></div></dl>'
    head = (f'<header class="bl-ah lg-ah"><div class="ps-w bl-ah__w">{crumb}'
            f'<div class="bl-ah__g"><div><h1 class="bl-h1 bl-h1--a">{html.escape(title)}</h1>'
            + (f'<p class="bl-lede lg-date">{html.escape(lede)}</p>' if lede else '') + f'</div>{meta}</div></div>'
            f'<div class="ps-w">{cover(key, label, "bl-cv--hero", graph, logo)}</div></header>')
    cards = ''.join(f'<a class="bl-card" href="{k}.html">{cover(k, l, "", graph, logo)}<span class="bl-card__b"><b>{l}</b><span>{html.escape(d)}</span><em>Legal</em></span></a>' for k, l, d in others)
    rel = (f'<section class="bl-sec bl-rel lg-rel"><div class="ps-w"><div class="bl-head bl-rv"><span class="bl-eb">Related</span>'
           f'<h2 class="bl-h2">More from Legal</h2></div><div class="bl-grid lg-grid bl-rv">{cards}</div></div></section>')
    rail = '<i aria-hidden="true" class="bl-toc__r">' + '<b></b>' * max(48, len(toc) * 4) + '</i><i aria-hidden="true" class="bl-toc__m"></i>'
    links = ''.join(f'<a{" class=\"on\"" if i == 0 else ""} href="#{s["id"]}">{inline(s["h"])}</a>' for i, s in enumerate(toc))
    aside = f'<aside class="bl-toc lg-toc"><nav aria-label="On this page">{rail}{links}</nav></aside>'
    body = ''
    for s in secs:
        h = f'<h2>{inline(s["h"])}</h2>' if s['h'] else ''
        cls = 'bl-s lg-s' + ('' if s['h'] else ' lg-intro')
        idattr = f' id="{s["id"]}"' if s['h'] else ''
        body += f'<section class="{cls}"{idattr}>{h}{"".join(s["body"])}</section>'
    main = (f'<main class="pg ax ps5 bl bl-a lg" id="p-blog"><article class="bl-art">{head}'
            f'<div class="ps-w bl-ag">{aside}<div class="bl-body lg-body">{body}</div></div></article>{rel}{close}</main>')
    a = shell.index('<main'); b = shell.index('</main>') + 7
    out = shell[:a] + main + shell[b:]
    out = re.sub(r'<title>.*?</title>', f'<title>{label} | Revolte</title>', out, count=1, flags=re.S)
    out = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{html.escape(desc)}"', out, count=1)
    out = re.sub(r'<meta property="og:title" content="[^"]*"', f'<meta property="og:title" content="{label} | Revolte"', out)
    out = re.sub(r'<meta property="og:description" content="[^"]*"', f'<meta property="og:description" content="{html.escape(desc)}"', out)
    og = f'https://revolte.ai/assets/og/{key}.jpg'
    tags = (f'<meta property="og:type" content="article"/><meta property="og:title" content="{label} | Revolte"/>'
            f'<meta property="og:description" content="{html.escape(desc)}"/><meta property="og:image" content="{og}"/>'
            f'<meta property="og:image:width" content="1200"/><meta property="og:image:height" content="630"/>'
            f'<meta name="twitter:card" content="summary_large_image"/><meta name="twitter:title" content="{label} | Revolte"/>'
            f'<meta name="twitter:description" content="{html.escape(desc)}"/><meta name="twitter:image" content="{og}"/>')
    out = re.sub(r'<meta (?:property="og:|name="twitter:)[^>]*>', '', out)
    out = out.replace('</title>', '</title>' + tags, 1)
    if 'css/legal.css' not in out:
        out = out.replace('<link href="css/blog.css" rel="stylesheet"/>', '<link href="css/blog.css" rel="stylesheet"/><link href="css/legal.css" rel="stylesheet"/>')
    open(f'{key}.html', 'w').write(out)
    print(key, len(toc), 'sections')

shell = open(SHELL).read()  # footer legal links already point at the legal pages
for k, l, d in PAGES: build(k, l, d, shell)
