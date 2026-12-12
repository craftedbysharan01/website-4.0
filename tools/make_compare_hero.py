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
def photo(src,out,w,h,cx=.5,cy=.5,shade=.42,blur=6,grain=7):
    """Dec 12 (Partha: warm multicolour, premium, fresh): an image-model colour field (assets/src/*.png, made in Figma
    with gpt-image), upscaled, softened, darkened at the top for the white headline, with fine grain."""
    im=Image.open(ROOT+'/'+src).convert('RGB');sw,sh=im.size;sc=max(w/sw,h/sh)
    im=im.resize((int(sw*sc)+1,int(sh*sc)+1),Image.LANCZOS);x=int((im.size[0]-w)*cx);y=int((im.size[1]-h)*cy);im=im.crop((x,y,x+w,y+h))
    im=im.filter(ImageFilter.GaussianBlur(blur));a=np.asarray(im).astype(np.float32)
    yy=np.mgrid[0:h,0:w][0].astype(np.float32)/h
    top=np.clip(1-yy/.62,0,1)**1.3;a=a*(1-top*shade)[...,None]
    a=a+np.random.default_rng(7).normal(0,grain,(h,w,1))
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(out,quality=86,optimize=True,progressive=True)

def glow(src,out,w,h,cx=.5,cy=.8,rx=.4,ry=.42,grain=6):
    """Dec 12 (Partha): dark hero; the whole warm multicolour field is fitted into one soft area behind the dock."""
    im=ImageEnhance.Color(Image.open(ROOT+'/'+src).convert('RGB')).enhance(1.25)
    gw,gh=int(w*rx*2.2),int(h*ry*2.2);im=im.resize((gw,gh),Image.LANCZOS).filter(ImageFilter.GaussianBlur(w/220))
    canvas=Image.new('RGB',(w,h),(14,14,15));canvas.paste(im,(int(w*cx-gw/2),int(h*cy-gh/2)))
    a=np.asarray(canvas).astype(np.float32);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);xx/=w;yy/=h
    d=np.sqrt(((xx-cx)/rx)**2+((yy-cy)/ry)**2);m=np.clip(1-d,0,1);m=m*m*(3-2*m)            # smooth falloff
    base=np.array([14,14,15],np.float32);a=base+(a-base)*m[...,None]
    a=a+np.random.default_rng(7).normal(0,grain,(h,w,1))
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(out,quality=86,optimize=True,progressive=True)

if __name__=='__main__':
    import sys
    name=sys.argv[1] if len(sys.argv)>1 else 'silk'
    if name in ('glow-silk','glow-paint'):
        n=name[5:];glow('assets/src/cmp-'+n+'.png',ROOT+'/assets/img/cmp-dock.jpg',2400,1500);glow('assets/src/cmp-'+n+'.png',ROOT+'/assets/img/cmp-dock-m.jpg',900,1700,cy=.82,rx=.62,ry=.3);sys.exit()
    if name in ('silk','paint'):
        photo('assets/src/cmp-'+name+'.png',ROOT+'/assets/img/cmp-dock.jpg',2400,1500);photo('assets/src/cmp-'+name+'.png',ROOT+'/assets/img/cmp-dock-m.jpg',900,1700,cx=.55);sys.exit()
    field(name,2400,1500,ROOT+'/assets/img/cmp-dock.jpg');field(name,900,1700,ROOT+'/assets/img/cmp-dock-m.jpg',True)
