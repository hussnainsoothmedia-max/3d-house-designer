"""Grade the raw Cycles output and write the web masters. usage: post.py in_dir out_dir [previews_dir]"""
import sys,os,glob
import numpy as np
from PIL import Image,ImageFilter
I,O=sys.argv[1:3]; PV=sys.argv[3] if len(sys.argv)>3 else None
os.makedirs(O,exist_ok=True)
import bpy
def load16(p):
    im=bpy.data.images.load(p); im.colorspace_settings.name='Non-Color'; w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(h,w,4)[::-1,:,:3].copy()
def blur(a,r):
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)); s=im.resize((im.width//4,im.height//4),Image.BILINEAR).filter(ImageFilter.GaussianBlur(r/4)).resize(im.size,Image.BICUBIC); return np.asarray(s).astype(np.float32)/255
def grade(a,glow=.16,vig=.10,sharp=.35):
    h,w=a.shape[:2]; lum=a.max(-1,keepdims=True); hi=a*np.clip((lum-.72)/.28,0,1); b=blur(hi,w*.008)*.6+blur(hi,w*.03)*.4; a=1-(1-a)*(1-b*glow)
    im=Image.fromarray((np.clip(a,0,1)*255+np.random.rand(h,w,1)-.5).clip(0,255).astype(np.uint8)); s=np.asarray(im.filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32)/255; a=a+(a-s)*sharp
    y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j]; v=1-vig*np.clip((x*x+y*y)/2,0,1)[...,None]**1.5; return np.clip(a*v,0,1)
def save(a,p,q=90):
    n=(np.random.rand(*a.shape[:2],1)-.5)/255*1.6; Image.fromarray((np.clip(a+n,0,1)*255+.5).astype(np.uint8)).save(p,quality=q,method=5)
NAVY=np.array([16,24,32],np.float32)/255
for p in sorted(glob.glob(I+'/*.png')):
    n=os.path.basename(p)[:-4]; o=f'{O}/{n}.webp'
    if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(p): continue
    if n in('lw-plot','lw-lines','lw-lines-m'):
        i=Image.open(p); b=Image.new('RGBA',i.size,(16,24,32,255)); b.alpha_composite(i); b.convert('RGB').save(o,quality=88,method=5)
    elif n=='lw-elevation': Image.open(p).save(o,quality=90,method=5)
    else:
        a=load16(p); clay='clay' in n or 'mass' in n; save(grade(a,.05 if clay else .16,.0 if clay else .10),o)
    print('post',n,Image.open(o).size,os.path.getsize(o)//1024,'KB')
