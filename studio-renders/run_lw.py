import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *; import kit,skies,longwater as L
# args: view light w h spp exposure out [mode]
v,li,w,h,spp,ex,out=sys.argv[1:8]; mode=sys.argv[8] if len(sys.argv)>8 else ''
reset(); 
{'dusk':lambda:skies.dusk(),'blue':lambda:skies.blue(),'day':lambda:skies.day(),'golden':lambda:skies.golden()}[li]()
c=L.CAMS[v]; HAZE['d']*=.4 if v=='aerial' else 1; L.build(night=li in('dusk','blue'),interior=v=='interior',rail=(.006,.02) if (v,li)==('rear','dusk') else (.03,.10)); L.landscape(near=v!='aerial' or True,cam=c['pos'])
cam=camera(**c)
if v=='elev': cam.data.type='ORTHO'; cam.data.ortho_scale=36; cam.data.shift_y=0
if v=='aerial': HAZE['d']=.0006
setup(int(w),int(h),int(spp),float(ex))
if mode=='clay': studio(interior=v=='interior')
if mode=='lines': lines(out,int(w),int(h),fadeon=v!='elev',keep_ground=v!='elev',color=(16,24,32) if v=='elev' else (245,243,239)); sys.exit()
if mode=='plot':   # discovery: only the site and its footprint
    B=[(-3,.4,19.6,9),(-5,-2.1,11.2,8.6),(5.4,-1.9,21.4,9.7),(3.6,-1,6,2.4)]
    dash=MATS['stone']
    for a,b,c_,d in B: boxes('plot',[(a,b,.0,c_,b+.05,.03),(a,d-.05,.0,c_,d,.03),(a,b,.0,a+.05,d,.03),(c_-.05,b,.0,c_,d,.03)],dash,0)
    boxes('plot',[(x-.03,y-.03,0,x+.03,y+.03,z) for x,y,z in((-5,-2.1,7.34),(11.2,-2.1,7.34),(11.2,8.6,7.34),(-5,8.6,7.34),(21.4,-1.9,3.9),(21.4,9.7,3.9))],dash,0)
    lines(out,int(w),int(h),only=lambda o:o.name.startswith(('plot','path','drive','deck','near'))); sys.exit()
if mode=='mass':
    for o in list(bpy.data.objects):
        if o.type in('MESH','EMPTY') and not o.get('gr') and not o.name.startswith(('path','drive')): o.hide_render=True
    M=MATS['pale']
    boxes('m',[(-3,.4,0,3.5,9,3.62)],M,.01); boxes('m',[(3.5,2.4,0,6,9,3.62),(6,.15,0,19.6,9,3.55)],M,.01); boxes('m',[(-5,-2.1,3.62,11.2,8.6,7.34)],M,.01); boxes('m',[(5.4,-1.9,3.55,21.4,9.7,3.9)],M,.01)
    boxes('m',[(5.5,-9.6,0,22.4,-8.4,.18),(5.5,-4.4,0,22.4,.15,.18),(5.5,-8.4,0,7.6,-4.4,.18),(20.6,-8.4,0,22.4,-4.4,.18),(19.6,.15,0,22.4,9.6,.18)],M,.01); studio()
render(out)
