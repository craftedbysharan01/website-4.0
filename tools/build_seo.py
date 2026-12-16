"""SEO head tags, share (OG) images and favicons for every page. Idempotent: re-run after any page generator.
   python3 tools/build_seo.py          -> tags only
   python3 tools/build_seo.py --images -> also re-render assets/og/<page>.jpg (needs playwright)"""
import re, glob, json, os, sys, subprocess
SITE = 'https://revolte.ai'
LABEL = {'index': 'The AI SDLC platform', 'compare': 'Compare Revolte', 'blog': 'Blog', 'contact': 'Contact',
         'changelog': 'Changelog', 'pricing': 'Pricing', 'terms': 'Terms and conditions', 'privacy': 'Privacy policy',
         'cookies': 'Cookie policy', 'platform': 'The AI SDLC platform for engineering teams', 'glossary': 'AI SDLC Glossary',
         'why-revolte': 'Revolte for Enterprises'}
LEGAL = {'terms': ('assets/blog/cv-governance-and-trust.jpg', '30% 60%'), 'privacy': ('assets/blog/cv-evidence-and-quality.jpg', '60% 30%'),
         'cookies': ('assets/blog/cv-agentic-sdlc.jpg', '40% 60%')}
def field(k):
    if k in LEGAL: return LEGAL[k]
    if k == 'index': return ('assets/img/tx-delivery-intelligence.jpg', '50% 50%')
    if k.startswith('integrations-'): return (f'assets/dw/ig-{k[13:]}.jpg', '50% 50%')
    for pre, img in [('solutions', 'solutions'), ('workflows-and-agents', 'workflows-and-agents'), ('workflows', 'workflows'),
                     ('compare', 'compare'), ('contact', 'contact'), ('why-revolte', 'why-revolte'), ('roles', 'why-revolte'),
                     ('integrations', 'integrations'), ('pricing', 'context-studio')]:
        if k.startswith(pre): return (f'assets/img/tx-{img}.jpg', '50% 50%')
    if os.path.exists(f'assets/img/tx-{k}.jpg'): return (f'assets/img/tx-{k}.jpg', '50% 50%')
    if k.startswith('glossary'): return ('assets/blog/cv-agentic-sdlc.jpg', '50% 40%')
    if k == 'blog': return ('assets/blog/cv-why-we-build-it-this-way.jpg', '50% 50%')
    if k.startswith('blog-'): return ('assets/blog/cv-governance-and-trust.jpg', '25% 100%')
    return ('assets/blog/cv-evidence-and-quality.jpg', '50% 50%')
def label(k, title):
    if k in LABEL: return LABEL[k]
    t = title.split(' | ')[0]
    if ':' in t and not t.lower().startswith('what is'): t = t.split(':')[0]
    return t.strip()
pages = sorted(glob.glob('*.html'))
meta = []
for f in pages:
    k = f[:-5]; s = open(f).read()
    title = re.search(r'<title>([^<]*)</title>', s).group(1)
    dm = re.search(r'<meta name="description" content="([^"]*)"', s); desc = dm.group(1) if dm else ''
    meta.append({'k': k, 'label': label(k, title), 'img': field(k)[0], 'pos': field(k)[1]})
    url = SITE + ('/' if k == 'index' else f'/{k}')
    s = re.sub(r'\s*<!-- seo -->.*?<!-- /seo -->', '', s, flags=re.S)
    s = re.sub(r'\s*<meta (?:property="og:|name="twitter:)[^>]*>', '', s)
    s = re.sub(r'\s*<link rel="(?:icon|apple-touch-icon|manifest|shortcut icon)"[^>]*>', '', s)
    s = re.sub(r'\s*<meta name="theme-color"[^>]*>', '', s)
    s = re.sub(r'\s*<link rel="canonical"[^>]*>', '', s)
    s = re.sub(r'\s*<script src="js/favicon\.js[^"]*"[^>]*></script>', '', s)
    tag = (f'\n<!-- seo -->\n<link rel="icon" type="image/svg+xml" href="favicon.svg">\n<link rel="icon" type="image/png" sizes="96x96" href="favicon-96x96.png">\n'
           f'<link rel="shortcut icon" href="favicon.ico">\n<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">\n'
           f'<link rel="manifest" href="site.webmanifest">\n<link rel="canonical" href="{url}">\n<meta name="theme-color" content="#0a0a0b">\n'
           f'<meta property="og:type" content="{"website" if k=="index" else "article" if k.startswith("blog-") else "website"}">\n'
           f'<meta property="og:site_name" content="Revolte">\n<meta property="og:url" content="{url}">\n'
           f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n'
           f'<meta property="og:image" content="{SITE}/assets/og/{k}.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
           f'<meta property="og:image:alt" content="{label(k, title)}, Revolte">\n'
           f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="{title}">\n'
           f'<meta name="twitter:description" content="{desc}">\n<meta name="twitter:image" content="{SITE}/assets/og/{k}.jpg">\n'
           f'<script src="js/favicon.js" defer></script>\n<!-- /seo -->')
    s = s.replace('</title>', '</title>' + tag, 1)
    open(f, 'w').write(s)
json.dump({'name': 'Revolte', 'short_name': 'Revolte', 'start_url': '/', 'display': 'standalone', 'background_color': '#0a0a0b', 'theme_color': '#0a0a0b',
           'icons': [{'src': 'assets/brand/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
                     {'src': 'assets/brand/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                     {'src': 'assets/brand/icon-512-maskable.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]},
          open('site.webmanifest', 'w'), indent=2)
json.dump(meta, open('tools/og-pages.json', 'w'), indent=1)
live = [m['k'] for m in meta if not m['k'].startswith('roles-')]
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>{SITE}{"/" if k == "index" else "/" + k}</loc></url>\n' for k in live) + '</urlset>\n')
open('robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
print(len(pages), 'pages tagged;', len(live), 'in sitemap')
if '--images' in sys.argv: subprocess.run(['node', 'tools/render_og.js'], check=True)
