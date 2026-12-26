import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *; import scenes
n,v,w,h,spp,ex,out=sys.argv[1:8]; mode=sys.argv[8] if len(sys.argv)>8 else ''
reset(); cams=getattr(scenes,n)(); camera(**cams[v]); setup(int(w),int(h),int(spp),float(ex))
if mode=='clay': studio(az={'pavilion':-70,'gables':-160,'salt':-150}.get(n,-55),interior=n=='room')
render(out)
