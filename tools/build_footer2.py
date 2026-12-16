"""Footer (Dec 16, Partha): social links from live revolte.ai (LinkedIn, Instagram, X) in the bottom bar,
Trust Center under Company. Idempotent; patches every html file (root, src/, src/ps5-base/)."""
import json,glob
from pathlib import Path
R=Path(__file__).resolve().parent.parent
I=json.load(open(R/'src/social-icons.json'))
def a(href,label,svg):return f'<a href="{href}" target="_blank" rel="noopener" aria-label="{label}">{svg}</a>'
SOC=('<div class="fsoc">'
 +a('https://www.linkedin.com/company/revolte-ai/','Revolte on LinkedIn',f'<svg viewBox="0 0 256 256" aria-hidden="true">{I["li"]}</svg>')
 +a('https://www.instagram.com/revolteai/','Revolte on Instagram',f'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="{I["ig"]}"/></svg>')
 +a('https://x.com/Revolte_ai','Revolte on X',f'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="{I["x"]}"/></svg>')
 +a('https://www.youtube.com/@RevolteAI','Revolte on YouTube',f'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="{I["yt"]}"/></svg>')
 +'</div>')
TC='<a href="https://trustcenter.revolte.ai/" target="_blank" rel="noopener">Trust Center</a>'
n=0
for f in glob.glob(str(R/'*.html'))+glob.glob(str(R/'src/*.html'))+glob.glob(str(R/'src/ps5-base/*.html')):
    s=open(f).read();o=s
    if '<footer' not in s:continue
    if 'class="fsoc"' not in s and '<nav aria-label="Legal" class="lglinks">' in s:
        s=s.replace('<nav aria-label="Legal" class="lglinks">',SOC+'<nav aria-label="Legal" class="lglinks">',1)
    k='<a href="contact.html">Contact</a></nav>'
    if 'trustcenter.revolte.ai/" target="_blank" rel="noopener">Trust Center' not in s and k in s:
        s=s.replace(k,'<a href="contact.html">Contact</a>'+TC+'</nav>',1)
    if s!=o:open(f,'w').write(s);n+=1
print('patched',n)
