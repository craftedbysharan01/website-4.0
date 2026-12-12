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
# One colour family, like the dock reference, kept deep and calm (Partha: the bright version was not premium):
# ink navy at the top and edges, a muted blue lifting towards the dock, a soft pale highlight right behind it.
INK,NAVY,BLUE,MIST,LIGHT='#0c1320','#16263f','#2d5587','#6f9bc8','#cfe0f0'
make(2400,1200,ROOT+'/assets/img/cmp-dock.jpg',[(.08,.02,.38,INK),(.5,-.05,.34,INK),(.92,.05,.38,INK),(.0,.6,.3,NAVY),(1,.6,.3,NAVY),(.28,.62,.22,BLUE),(.72,.62,.22,BLUE),(.5,.74,.15,MIST),(.5,.8,.07,LIGHT),(.15,1.05,.3,NAVY),(.85,1.05,.3,NAVY),(.5,1.1,.2,BLUE)],grain=6)
make(900,1500,ROOT+'/assets/img/cmp-dock-m.jpg',[(.2,.0,.34,INK),(.8,.05,.34,INK),(.1,.45,.3,NAVY),(.9,.45,.3,NAVY),(.5,.66,.2,BLUE),(.5,.78,.13,MIST),(.5,.8,.06,LIGHT),(.1,1,.28,NAVY),(.9,1,.28,NAVY)],grain=6)
