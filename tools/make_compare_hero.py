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
SKY,DEEP,LEAF,MOSS,SUN,LIGHT='#4f93c9','#356fa6','#5f9a52','#4d8246','#d8c25a','#eef0c8'
make(2400,1400,ROOT+'/assets/img/cmp-dock.jpg',[(.12,.1,.34,DEEP),(.5,.0,.3,SKY),(.9,.15,.34,MOSS),(.22,.6,.3,LEAF),(.78,.62,.3,SUN),(.5,.86,.22,LIGHT),(.02,1,.3,SUN),(1,1,.3,LEAF),(.55,.42,.2,'#7fb0a0')])
make(900,1500,ROOT+'/assets/img/cmp-dock-m.jpg',[(.2,.05,.3,DEEP),(.8,.1,.3,SKY),(.3,.4,.28,MOSS),(.8,.5,.28,LEAF),(.5,.8,.22,LIGHT),(.1,.95,.26,SUN),(.9,.95,.26,SUN)])
