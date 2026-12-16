"""Copy the current navbar (header#nav) and footer from index.html into the given pages.
Generators that build from older src/ shells must run this afterwards:
  python3 tools/sync_chrome.py workflows.html workflows-*.html"""
import sys, re, glob
def span(s, open_re, close):
    m = re.search(open_re, s); a = m.start(); b = s.index(close, a) + len(close); return a, b
idx = open('index.html').read()
h = idx[slice(*span(idx, r'<header[^>]*id="nav"', '</header>'))]
f = idx[slice(*span(idx, r'<footer\b', '</footer>'))]
files = [p for a in sys.argv[1:] for p in glob.glob(a)]
for p in files:
    s = open(p).read()
    a, b = span(s, r'<header[^>]*id="nav"', '</header>'); s = s[:a] + h + s[b:]
    a, b = span(s, r'<footer\b', '</footer>'); s = s[:a] + f + s[b:]
    open(p, 'w').write(s)
print(len(files), 'pages synced')
