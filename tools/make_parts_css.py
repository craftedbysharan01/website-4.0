#!/usr/bin/env python3
"""One-time: turn the Platform artifact's component CSS into css/parts.css.

Keeps only the product-surface components, scopes them under .ax with an a-
class prefix (so nothing collides with home.css), and swaps the artifact's
fonts and colours for the site's tokens. Usage:
python3 tools/make_parts_css.py <artifact.css> > css/parts.base.css
"""
import re, sys

DROP = {'header', 'nav', 'logo', 'btn', 'tg', 'note', 'flag', 'page', 'body', 'html', 'footer', 'rv',
        'subnav', 'map', 'layer', 'row2', 'mbtn', 'mdetail', 'jr', 'jpanel', 'chip2', 'loop', 'cmp',
        'close', 'agenda', 'trust', 'hero', 'eb', 'lede', 'wrap', 'mono', 'pf', 'band', 'proof',
        'logos', 'creds', 'logobar', 'def', 'sec-h', 'closebar', 'qa', 'doc', 'form', 'quote', 'camp',
        'waves', 'wave', 'badges', 'badge', 'pillars', 'pillar'}
DROP_EL = re.compile(r'^(\*|html|body|a|h1|h2|h1,h2|:root|header|footer|nav)$')


def fix_decl(d):
    d = d.replace('"Stack Sans Notch","Inter Tight",sans-serif', 'var(--head)')
    d = d.replace('"Inter Tight",system-ui,sans-serif', 'var(--body)')
    d = d.replace('"Inter Tight",sans-serif', 'var(--body)')
    d = d.replace('"Geist Mono",ui-monospace,monospace', 'var(--mono)')
    d = d.replace('"Geist Mono",monospace', 'var(--mono)')
    d = re.sub(r'font:500 ([\d.]+px) var\(--mono\)', r'font:400 \1 var(--mono)', d)
    d = re.sub(r'font:600 ([\d.]+px) var\(--mono\)', r'font:400 \1 var(--mono)', d)
    d = d.replace('font-weight:200', 'font-weight:300')
    d = d.replace('#151312', 'var(--card)').replace('#0D0D0D', 'var(--canvas)').replace('#F4F1EC', 'var(--dtext)')
    d = d.replace('background:#E8FAA3;color:#1d2a00', 'background:rgba(61,214,140,.16);color:#0f6b3e')
    d = d.replace('background:#E8FAA3', 'background:rgba(61,214,140,.22)')
    d = d.replace('color:#E8FAA3', 'color:var(--mint)')
    d = d.replace('#3d7a00', 'var(--green)')
    d = d.replace('border-radius:3px', 'border-radius:4px')
    return d


def fix_sel(sel):
    out = []
    for s in sel.split(','):
        s = s.strip()
        if not s or DROP_EL.match(s):
            continue
        classes = set(re.findall(r'\.([a-zA-Z][\w-]*)', s))
        if classes & DROP or s.startswith(('header', 'footer', 'body', 'html')):
            continue
        s = re.sub(r'\.dk\b', '.DARK', s)
        s = re.sub(r'\.([a-zA-Z][\w-]*)', lambda m: '.a-' + m.group(1), s)
        s = s.replace('.a-DARK', '.dark')
        out.append('.ax ' + s)
    return ','.join(out)


def walk(css):
    out, i = [], 0
    while i < len(css):
        j = css.find('{', i)
        if j < 0:
            break
        head = css[i:j].strip()
        head = re.sub(r'/\*.*?\*/', '', head, flags=re.S).strip()
        if head.startswith('@media') or head.startswith('@supports'):
            depth, k = 1, j + 1
            while depth:
                depth += {'{': 1, '}': -1}.get(css[k], 0)
                k += 1
            inner = walk(css[j + 1:k - 1])
            if inner.strip():
                out.append(head + '{' + inner + '}')
            i = k
        elif head.startswith('@keyframes'):
            depth, k = 1, j + 1
            while depth:
                depth += {'{': 1, '}': -1}.get(css[k], 0)
                k += 1
            out.append(css[i:k].strip())
            i = k
        else:
            k = css.find('}', j)
            body = css[j + 1:k]
            sel = fix_sel(head)
            if sel:
                out.append(sel + '{' + fix_decl(body) + '}')
            i = k + 1
    return '\n'.join(out)


if __name__ == '__main__':
    css = open(sys.argv[1]).read()
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    print('/* Product-surface components from the Platform artifact, scoped under .ax\n'
          '   and re-skinned to the site tokens. Generated once by tools/make_parts_css.py. */')
    print(walk(css))
