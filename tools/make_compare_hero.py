#!/usr/bin/env python3
"""Compare hero card background: the Platform landscape photo, motion blurred, darkened at the edges, with a soft
light beam falling from the top centre (where the Revolte tile sits) and film grain. Writes assets/img/cmp-dock.jpg
and cmp-dock-m.jpg (phone crop). Re-run to regenerate."""
from PIL import Image, ImageFilter, ImageDraw, ImageChops, ImageEnhance
import numpy as np
ROOT=__file__.rsplit('/tools/',1)[0]
def make(w,h,out,beam_top,beam_bot):
    src=Image.open(ROOT+'/assets/img/platform.jpg').convert('RGB')
    sw,sh=src.size;sc=max(w/sw,h/sh);src=src.resize((int(sw*sc)+1,int(sh*sc)+1),Image.LANCZOS)
    x=(src.size[0]-w)//2;y=(src.size[1]-h)//2;im=src.crop((x,y,x+w,y+h))
    a=np.asarray(im).astype(np.float32)
    k=max(3,w//14);pad=np.pad(a,((0,0),(k,k),(0,0)),mode='edge');cs=np.cumsum(pad,axis=1)
    a=(cs[:,2*k:,:]-cs[:,:-2*k,:])/(2*k)                     # horizontal motion blur
    im=Image.fromarray(a.clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(w/400))
    im=ImageEnhance.Color(im).enhance(.82);im=ImageEnhance.Brightness(im).enhance(.6)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);dx=(xx-w/2)/(w/2);dy=(yy-h*.45)/(h*.6)
    vig=1-np.clip((dx*dx*.75+dy*dy*.55),0,1)*.62
    a=np.asarray(im).astype(np.float32)*vig[...,None]
    m=Image.new('L',(w,h),0);d=ImageDraw.Draw(m)
    d.polygon([(w/2-beam_top,-20),(w/2+beam_top,-20),(w/2+beam_bot,h*.86),(w/2-beam_bot,h*.86)],fill=255)
    m=m.filter(ImageFilter.GaussianBlur(w/22));b=np.asarray(m).astype(np.float32)/255
    b=b*np.clip(1.08-(yy/h)*.75,0,1)                          # fades as it falls
    glow=np.exp(-(((xx-w/2)/(w*.2))**2+((yy-h*.6)/(h*.26))**2))*.5
    L=np.clip(b*.62+glow*.5,0,1)[...,None]
    a=255-(255-a)*(1-L*np.array([1,.97,.93]))                 # screen with warm white
    g=np.random.default_rng(7).normal(0,7.5,(h,w,1));a=a+g
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(out,quality=84,optimize=True,progressive=True)
make(2400,1240,ROOT+'/assets/img/cmp-dock.jpg',70,330)
make(900,1040,ROOT+'/assets/img/cmp-dock-m.jpg',40,190)
