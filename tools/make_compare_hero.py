#!/usr/bin/env python3
"""Compare hero card background: the Platform landscape photo, motion blurred, darker at the top for the headline, with a warm
glow at the bottom centre behind the dock, and film grain. Writes assets/img/cmp-dock.jpg
and cmp-dock-m.jpg (phone crop). Re-run to regenerate."""
from PIL import Image, ImageFilter, ImageDraw, ImageChops, ImageEnhance
import numpy as np
ROOT=__file__.rsplit('/tools/',1)[0]
def make(w,h,out,gy,gr):
    src=Image.open(ROOT+'/assets/img/platform.jpg').convert('RGB')
    sw,sh=src.size;sc=max(w/sw,h/sh);src=src.resize((int(sw*sc)+1,int(sh*sc)+1),Image.LANCZOS)
    x=(src.size[0]-w)//2;y=(src.size[1]-h)//2;im=src.crop((x,y,x+w,y+h))
    a=np.asarray(im).astype(np.float32)
    k=max(3,w//9);pad=np.pad(a,((0,0),(k,k),(0,0)),mode='edge');cs=np.cumsum(pad,axis=1)
    a=(cs[:,2*k:,:]-cs[:,:-2*k,:])/(2*k)                     # horizontal motion blur
    im=Image.fromarray(a.clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(w/260))
    im=ImageEnhance.Color(im).enhance(.9)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    a=np.asarray(im).astype(np.float32)
    top=np.clip(1-(yy/(h*.62)),0,1)**1.2                     # darker at the top, where the headline sits
    a=a*(0.88-top*.5)[...,None]
    glow=np.exp(-(((xx-w/2)/(w*gr))**2+((yy-h*gy)/(h*.3))**2))
    L=np.clip(glow*.6,0,1)[...,None]
    a=255-(255-a)*(1-L*np.array([1,.96,.9]))                 # warm white glow behind the dock (screen)
    g=np.random.default_rng(7).normal(0,6.5,(h,w,1));a=a+g
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(out,quality=84,optimize=True,progressive=True)
make(2400,1500,ROOT+'/assets/img/cmp-dock.jpg',.86,.3)
make(900,1500,ROOT+'/assets/img/cmp-dock-m.jpg',.84,.5)
