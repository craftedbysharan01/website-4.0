#!/usr/bin/env python3
"""Compare hero card background: the Platform landscape photo, motion blurred, darker at the top for the headline, with a warm
glow at the bottom centre behind the dock, and film grain. Writes assets/img/cmp-dock.jpg
and cmp-dock-m.jpg (phone crop). Re-run to regenerate."""
from PIL import Image, ImageFilter, ImageDraw, ImageChops, ImageEnhance
import numpy as np
ROOT=__file__.rsplit('/tools/',1)[0]
def make(w,h,out,blobs,grain=9):
    # Partha (Dec 12, three reference images): a bright, soft colour field with film grain, no photo and no streaks.
    # Blobs are (x, y, radius, hex) in 0..1 units; colours blend by gaussian weight.
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);xx/=w;yy/=h;asp=w/h
    num=np.zeros((h,w,3),np.float32);den=np.zeros((h,w,1),np.float32)
    for x,y,r,c in blobs:
        col=np.array([int(c[i:i+2],16) for i in (1,3,5)],np.float32)
        wt=np.exp(-(((xx-x)*asp)**2+(yy-y)**2)/(2*r*r))[...,None]
        num+=wt*col;den+=wt
    a=num/np.maximum(den,1e-6)
    a=a+np.random.default_rng(7).normal(0,grain,(h,w,1))
    Image.fromarray(a.clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.4)).save(out,quality=88,optimize=True,progressive=True)
# Palettes: deeper tone at the top (headline), a lighter secondary tone lifting towards the dock, a soft glow behind it.
# Mid-tone and calm: Partha rejected a bright blue (too bright) and a deep navy (too dark).
PAL={ # name: (top, side, lift, glow-mid, glow)
 'dusk':('#34506f','#4a6a8c','#8c93a8','#e2b79a','#f6dcc6'),
 'sage':('#3f5a4e','#577565','#8fa892','#d6dcbc','#f1f0da'),
 'clay':('#8a4a33','#a9603f','#cf8a5c','#efc39a','#f9e3cc'),
 'graphite':('#25272c','#34373e','#5b6068','#a9aeb6','#e6e8ec')}
def field(name,w,h,out,m=False):
    t,sd,l,gm,g=PAL[name]
    if m: bl=[(.2,.0,.34,t),(.8,.05,.34,t),(.1,.42,.3,sd),(.9,.42,.3,sd),(.5,.62,.22,l),(.5,.76,.15,gm),(.5,.8,.07,g),(.1,1,.28,sd),(.9,1,.28,sd)]
    else: bl=[(.08,.0,.38,t),(.5,-.05,.34,t),(.92,.02,.38,t),(.0,.55,.3,sd),(1,.55,.3,sd),(.26,.62,.22,l),(.74,.62,.22,l),(.5,.76,.17,gm),(.5,.84,.08,g),(.12,1.05,.3,sd),(.88,1.05,.3,sd),(.5,1.12,.2,l)]
    make(w,h,out,bl,grain=7)
if __name__=='__main__':
    import sys
    name=sys.argv[1] if len(sys.argv)>1 else 'dusk'
    field(name,2400,1500,ROOT+'/assets/img/cmp-dock.jpg');field(name,900,1700,ROOT+'/assets/img/cmp-dock-m.jpg',True)
