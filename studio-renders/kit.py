"""Architectural modelling + Cycles helpers. Units: metres. Front elevation faces -Y."""
import bpy, bmesh, math, random, json, os, sys
import numpy as np
from mathutils import Vector, Matrix, Euler
A=os.environ.get('ASSETS',os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets')); FIT=A+'/fit/'; TR=A+'/trees/'
MATS={}; HAZE={'col':(.5,.55,.65),'d':0.0}
def rgb(h):
    h=h.lstrip('#'); v=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)
def c4(c): return (*c[:3],1)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear()
    s=bpy.context.scene; s.world=bpy.data.worlds.new('W'); return s
def link(o,coll=None): (coll or bpy.context.scene.collection).objects.link(o); return o
def hidden(name):
    c=bpy.data.collections.get(name) or bpy.data.collections.new(name); return c   # unlinked: only instanced

# ---------- node helper
class N:
    def __init__(s,t): s.t=t; s.n=t.nodes; s.l=t.links
    def __call__(s,typ,inp=None,**kw):
        n=s.n.new(typ)
        for k,v in kw.items(): setattr(n,k,v)
        for k,v in (inp or {}).items():
            sk=n.inputs[k]
            if isinstance(v,bpy.types.NodeSocket): s.l.new(v,sk)
            else: sk.default_value=v
        return n
    def math(s,op,a,b=0.0,clamp=False): return s('ShaderNodeMath',{0:a,1:b},operation=op,use_clamp=clamp).outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        n=s('ShaderNodeMix',data_type='RGBA',blend_type=mode)
        for k,v in((0,f),(6,a),(7,b)):
            if isinstance(v,bpy.types.NodeSocket): s.l.new(v,n.inputs[k])
            else: n.inputs[k].default_value=c4(v) if k else v
        return n.outputs[2]
    def ramp(s,f,stops,interp='LINEAR'):
        n=s('ShaderNodeValToRGB',{0:f}); e=n.color_ramp.elements; n.color_ramp.interpolation=interp
        while len(e)<len(stops): e.new(.5)
        for el,(p,c) in zip(e,stops): el.position=p; el.color=c4(c) if not isinstance(c,(int,float)) else (c,c,c,1)
        return n.outputs[0]
def newmat(name):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    m.node_tree.nodes.clear(); return m,N(m.node_tree)
def finish(m,n,sh,haze=False,disp=None):
    if haze and HAZE['d']>0:
        cd=n('ShaderNodeCameraData').outputs['View Distance']
        f=n.math('SUBTRACT',1.0,n.math('EXPONENT',n.math('MULTIPLY',cd,-HAZE['d'])))
        lp=n('ShaderNodeLightPath').outputs['Is Camera Ray']
        em=n('ShaderNodeEmission',{0:c4(HAZE['col']),1:1.0})
        sh=n('ShaderNodeMixShader',{0:n.math('MULTIPLY',f,lp),1:sh,2:em.outputs[0]}).outputs[0]
    o=n('ShaderNodeOutputMaterial',{0:sh}); 
    return m
def img(p,nc=False):
    i=bpy.data.images.load(p,check_existing=True)
    if nc: i.colorspace_settings.name='Non-Color'
    return i
def pbr(name,fid=None,scale=2.0,tint=(1,1,1),sat=1.0,val=1.0,rough=None,rmul=1.0,bump=.25,rot=0,color=None,haze=False,coat=0,spec=.5,vary=.12,metal=0,per=0):
    """Box-projected PBR from a CC0 texture set (or flat colour), with large scale tonal variation."""
    if name in MATS: return MATS[name]
    m,n=newmat(name); tc=n('ShaderNodeTexCoord').outputs['Object']
    mp=n('ShaderNodeMapping',{0:tc,2:(0,0,0) if not rot else (rot if isinstance(rot,tuple) else (0,0,rot)),3:(1/scale,)*3}).outputs[0]
    h=None
    if fid:
        def T(k,nc):
            t=n('ShaderNodeTexImage',{0:mp},projection='BOX',projection_blend=.05); t.image=img(FIT+f'{fid}.{k}.png',nc); return t.outputs[0]
        c=T('color',0); h=n('ShaderNodeRGBToBW',{0:c}).outputs[0]
        c=n('ShaderNodeHueSaturation',{'Saturation':sat,'Value':val,'Color':c}).outputs[0]
        c=n.mix(1.0,c,tint,'MULTIPLY')
        r=n('ShaderNodeSeparateColor',{0:T('orm',1)}).outputs[1] if rough is None and os.path.exists(FIT+f'{fid}.orm.png') else (rough or .6)
        if not isinstance(r,float) and not isinstance(r,int): r=n.math('MULTIPLY',r,rmul,True)
    else:
        c=n('ShaderNodeRGB'); c.outputs[0].default_value=c4(color); c=c.outputs[0]; r=rough if rough is not None else .5
        h=n('ShaderNodeTexNoise',{'Vector':tc,'Scale':60,'Detail':4}).outputs[0]
    if vary:
        big=n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.55,'Detail':6,'Roughness':.62}).outputs[0]
        k=n('ShaderNodeMapRange',{0:big,1:.3,2:.7,3:1-vary,4:1+vary*.6}).outputs[0]
        c=n.mix(1.0,c,n('ShaderNodeCombineColor',{0:k,1:k,2:k}).outputs[0],'MULTIPLY')
    if per:
        ri=n('ShaderNodeNewGeometry').outputs['Random Per Island']
        k=n('ShaderNodeMapRange',{0:ri,1:0,2:1,3:1-per,4:1+per}).outputs[0]
        c=n.mix(1.0,c,n('ShaderNodeCombineColor',{0:k,1:k,2:k}).outputs[0],'MULTIPLY')
    b=n('ShaderNodeBump',{'Strength':bump,'Distance':.02,'Height':h}).outputs[0]
    p=n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':r,'Metallic':metal,'Normal':b,'Coat Weight':coat,'Specular IOR Level':spec})
    MATS[name]=finish(m,n,p.outputs[0],haze); return MATS[name]
def emit(name,col,k):
    if name in MATS: return MATS[name]
    m,n=newmat(name); MATS[name]=finish(m,n,n('ShaderNodeEmission',{0:c4(col),1:k}).outputs[0]); return MATS[name]
def glass(name='glass',tint=(.93,.955,.95),base=.07,rough=0.0,wav=.012,edge=1.0):   # edge: reflection at a grazing angle
    if name in MATS: return MATS[name]
    m,n=newmat(name)
    tc=n('ShaderNodeTexCoord').outputs['Object']
    w=n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.7,'Detail':1}).outputs[0]
    b=n('ShaderNodeBump',{'Strength':wav*4,'Distance':.1,'Height':w}).outputs[0]
    f=n('ShaderNodeLayerWeight',{0:.5}).outputs['Facing']
    f=n.math('ADD',base,n.math('MULTIPLY',n.math('POWER',f,5.0),edge-base),True)
    lp=n('ShaderNodeLightPath'); sh=n.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray'])
    f=n.math('MULTIPLY',f,n.math('SUBTRACT',1.0,sh))
    g=n('ShaderNodeBsdfAnisotropic',{0:(1,1,1,1),1:rough,'Normal':b}).outputs[0]
    t=n('ShaderNodeBsdfTransparent',{0:c4(tint)}).outputs[0]
    MATS[name]=finish(m,n,n('ShaderNodeMixShader',{0:f,1:t,2:g}).outputs[0]); return MATS[name]
def water(name='water',tint=(.42,.72,.75),bump=.05,scale=3.0,deep=None,rough=0.0,base=.03):
    if name in MATS: return MATS[name]
    m,n=newmat(name); tc=n('ShaderNodeTexCoord').outputs['Object']
    w=n('ShaderNodeTexNoise',{'Vector':tc,'Scale':scale,'Detail':3,'Roughness':.55,'Distortion':.6}).outputs[0]
    b=n('ShaderNodeBump',{'Strength':bump,'Distance':.1,'Height':w}).outputs[0]
    f=n('ShaderNodeLayerWeight',{0:.5}).outputs['Facing']
    f=n.math('ADD',base,n.math('MULTIPLY',n.math('POWER',f,4.2),1-base),True)
    g=n('ShaderNodeBsdfAnisotropic',{0:(1,1,1,1),1:rough,'Normal':b}).outputs[0]
    t=n('ShaderNodeBsdfTransparent',{0:c4(tint)}).outputs[0] if deep is None else n('ShaderNodeBsdfDiffuse',{0:c4(deep)}).outputs[0]
    MATS[name]=finish(m,n,n('ShaderNodeMixShader',{0:f,1:t,2:g}).outputs[0]); return MATS[name]
def curtain(name='curtain',col=(.78,.74,.68)):
    if name in MATS: return MATS[name]
    m,n=newmat(name)
    d=n('ShaderNodeBsdfDiffuse',{0:c4(col)}).outputs[0]; t=n('ShaderNodeBsdfTranslucent',{0:c4(col)}).outputs[0]; tr=n('ShaderNodeBsdfTransparent',{0:(1,1,1,1)}).outputs[0]
    a=n('ShaderNodeMixShader',{0:.55,1:d,2:t}).outputs[0]
    MATS[name]=finish(m,n,n('ShaderNodeMixShader',{0:.22,1:a,2:tr}).outputs[0]); return MATS[name]

# ---------- geometry
def mesh_obj(name,bm,mat,coll=None,smooth=False):
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if mat: me.materials.append(mat)
    if smooth:
        for p in me.polygons: p.use_smooth=True
    return link(bpy.data.objects.new(name,me),coll)
def _box(bm,b):
    x0,y0,z0,x1,y1,z1=b
    if x1<x0:x0,x1=x1,x0
    if y1<y0:y0,y1=y1,y0
    if z1<z0:z0,z1=z1,z0
    v=[bm.verts.new(p) for p in((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1))]
    for f in((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)): bm.faces.new([v[i] for i in f])
def boxes(name,bs,mat,bevel=.008,coll=None):
    bm=bmesh.new()
    for b in bs: _box(bm,b)
    if bevel: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bevel,segments=1,affect='EDGES',clamp_overlap=True)
    return mesh_obj(name,bm,mat,coll)
def box(name,b,mat,bevel=.008,coll=None): return boxes(name,[b],mat,bevel,coll)
def wall(name,axis,a0,a1,t0,t1,z0,z1,mat,holes=(),bevel=.008):
    """axis 'x': runs along x between a0..a1, thickness y t0..t1. holes=[(a0,a1,z0,z1)]"""
    us=sorted({a0,a1,*[min(max(v,a0),a1) for h in holes for v in h[:2]]}); vs=sorted({z0,z1,*[min(max(v,z0),z1) for h in holes for v in h[2:]]})
    bm=bmesh.new(); V={}
    P=(lambda u,v:(u,t0,v)) if axis=='x' else (lambda u,v:(t0,u,v))
    def vert(i,j):
        if (i,j) not in V: V[i,j]=bm.verts.new(P(us[i],vs[j]))
        return V[i,j]
    for i in range(len(us)-1):
        for j in range(len(vs)-1):
            cu,cv=(us[i]+us[i+1])/2,(vs[j]+vs[j+1])/2
            if any(h[0]<cu<h[1] and h[2]<cv<h[3] for h in holes): continue
            bm.faces.new([vert(i,j),vert(i+1,j),vert(i+1,j+1),vert(i,j+1)])
    r=bmesh.ops.extrude_face_region(bm,geom=bm.faces[:]); d=(0,t1-t0,0) if axis=='x' else (t1-t0,0,0)
    bmesh.ops.translate(bm,verts=[g for g in r['geom'] if isinstance(g,bmesh.types.BMVert)],vec=d)
    bmesh.ops.dissolve_limit(bm,angle_limit=.01,verts=bm.verts[:],edges=bm.edges[:]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    if bevel: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if e.calc_face_angle(0)>.5],offset=bevel,segments=1,affect='EDGES',clamp_overlap=True)
    return mesh_obj(name,bm,mat)
def pane(axis,a0,a1,t,z0,z1,mat):
    bm=bmesh.new(); j=random.uniform(-.004,.004)
    q=[(a0,t+j,z0),(a1,t-j,z0),(a1,t-j,z1),(a0,t+j,z1)]
    if axis=='y': q=[(p[1],p[0],p[2]) for p in q]
    bm.faces.new([bm.verts.new(p) for p in q]); o=mesh_obj('pane',bm,mat); o['clayhide']=1; return o
def glaze(axis,a0,a1,t,z0,z1,n=1,frame=.05,depth=.09,mat=None,gl=None,rails=(),open_=()):
    """Framed glazing with n bays. t = centre plane."""
    mat=mat or metal(); gl=gl or glass(); B=[]; f=frame;d=depth/2
    def b(u0,u1,v0,v1): B.append((u0,t-d,v0,u1,t+d,v1) if axis=='x' else (t-d,u0,v0,t+d,u1,v1))
    b(a0,a1,z0,z0+f); b(a0,a1,z1-f,z1); w=(a1-a0)/n
    for i in range(n+1):
        c=a0+i*w; ff=f/2 if 0<i<n else f
        b(max(a0,c-ff),min(a1,c+ff),z0+f,z1-f)
    for r in rails: b(a0,a1,r-f/2,r+f/2)
    boxes('frame',B,mat,.004)
    for i in range(n):
        if i in open_: continue
        pane(axis,a0+i*w,a0+(i+1)*w,t,z0+f,z1-f,gl)
def battens(name,axis,a0,a1,t0,t1,z0,z1,mat,w=.06,gap=.03,jit=.004,holes=(),vertical=True):
    B=[];u=a0
    rng=random.Random(hash(name)%9999)
    if vertical:
        while u<a1-.001:
            u1=min(u+w,a1); segs=[(z0,z1)]
            for h in holes:
                if h[0]<(u+u1)/2<h[1]:
                    ns=[]
                    for s in segs:
                        if h[2]>s[0]: ns.append((s[0],min(h[2],s[1])))
                        if h[3]<s[1]: ns.append((max(h[3],s[0]),s[1]))
                    segs=ns
            j=rng.uniform(-jit,jit)
            for s in segs:
                if s[1]-s[0]>.02: B.append((u,t0+j,s[0],u1,t1,s[1]) if axis=='x' else (t0+j,u,s[0],t1,u1,s[1]))
            u+=w+gap
    else:
        z=z0
        while z<z1-.001:
            zz=min(z+w,z1); segs=[(a0,a1)]
            for h in holes:
                if h[2]<(z+zz)/2<h[3]:
                    ns=[]
                    for s in segs:
                        if h[0]>s[0]: ns.append((s[0],min(h[0],s[1])))
                        if h[1]<s[1]: ns.append((max(h[1],s[0]),s[1]))
                    segs=ns
            j=rng.uniform(-jit,jit)
            for s in segs:
                if s[1]-s[0]>.02: B.append((s[0],t0+j,z,s[1],t1,zz) if axis=='x' else (t0+j,s[0],z,t1,s[1],zz))
            z+=w+gap
    return boxes(name,B,mat,.003)
def prism(name,pts,z0,z1,mat,bevel=0):
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x,y,z0)) for x,y in pts]); r=bmesh.ops.extrude_face_region(bm,geom=[f])
    bmesh.ops.translate(bm,verts=[g for g in r['geom'] if isinstance(g,bmesh.types.BMVert)],vec=(0,0,z1-z0)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    if bevel: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bevel,segments=1,affect='EDGES')
    return mesh_obj(name,bm,mat)
def poly(name,pts,mat):  # arbitrary 3D polygon faces list
    bm=bmesh.new()
    for f in pts: bm.faces.new([bm.verts.new(p) for p in f])
    return mesh_obj(name,bm,mat)
def solid(name,face,vec,mat,bevel=.01):
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new(p) for p in face]); r=bmesh.ops.extrude_face_region(bm,geom=[f])
    bmesh.ops.translate(bm,verts=[g for g in r['geom'] if isinstance(g,bmesh.types.BMVert)],vec=vec); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    if bevel: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bevel,segments=1,affect='EDGES')
    return mesh_obj(name,bm,mat)
def ground(name,x0,y0,x1,y1,z,mat,holes=(),res=None,fn=None):
    """Flat or displaced ground with rectangular holes."""
    if res:
        xs=list(np.linspace(x0,x1,res[0]+1)); ys=list(np.linspace(y0,y1,res[1]+1))
    else: xs=[x0,x1]; ys=[y0,y1]
    xs=sorted({*[round(x,4) for x in xs],*[h[i] for h in holes for i in(0,2) if x0<h[i]<x1]}); ys=sorted({*[round(y,4) for y in ys],*[h[i] for h in holes for i in(1,3) if y0<h[i]<y1]})
    bm=bmesh.new(); V={}
    def vv(i,j):
        if (i,j) not in V:
            V[i,j]=bm.verts.new((xs[i],ys[j],z+(fn(xs[i],ys[j]) if fn else 0)))
        return V[i,j]
    for i in range(len(xs)-1):
        for j in range(len(ys)-1):
            cx,cy=(xs[i]+xs[i+1])/2,(ys[j]+ys[j+1])/2
            if any(h[0]<cx<h[2] and h[1]<cy<h[3] for h in holes): continue
            bm.faces.new([vv(i,j),vv(i+1,j),vv(i+1,j+1),vv(i,j+1)])
    o=mesh_obj(name,bm,mat,smooth=bool(fn)); o['gr']=1; return o
def paving(name,x0,y0,x1,y1,z,mat,w=1.2,d=.6,gap=.008,th=.04,holes=()):
    B=[];y=y0;r=0
    while y<y1-.01:
        x=x0-(w/2 if r%2 else 0)
        while x<x1-.01:
            a,b,c,e=max(x,x0),y,min(x+w-gap,x1),min(y+d-gap,y1); cx,cy=(a+c)/2,(b+e)/2
            rs=[(a,b,c,e)]
            for h in holes:
                ns=[]
                for q0,r0,q1,r1 in rs:
                    if q1<=h[0] or q0>=h[2] or r1<=h[1] or r0>=h[3]: ns.append((q0,r0,q1,r1)); continue
                    if q0<h[0]: ns.append((q0,r0,h[0],r1))
                    if q1>h[2]: ns.append((h[2],r0,q1,r1))
                    m0,m1=max(q0,h[0]),min(q1,h[2])
                    if r0<h[1]: ns.append((m0,r0,m1,h[1]))
                    if r1>h[3]: ns.append((m0,h[3],m1,r1))
                rs=ns
            zz=z+random.uniform(-.0015,.0015)
            for q0,r0,q1,r1 in rs:
                if q1-q0>.02 and r1-r0>.02: B.append((q0,r0,z-th,q1,r1,zz))
            x+=w
        y+=d;r+=1
    return boxes(name,B,mat,.004)
def cyl(name,x,y,z0,z1,r,mat,seg=48,coll=None,r2=None):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=z1-z0,matrix=Matrix.Translation((x,y,(z0+z1)/2)))
    bmesh.ops.bevel(bm,geom=[e for e in bm.edges if e.calc_face_angle(0)>.8],offset=min(.006,r*.1),segments=2,affect='EDGES')
    o=mesh_obj(name,bm,mat,coll)
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    return o
def drape(x0,x1,y,z0,z1,mat=None,axis='x',amp=.05,wl=.16):
    mat=mat or curtain(); n=int(abs(x1-x0)/.02); bm=bmesh.new(); prev=None
    ph=random.random()*9
    for i in range(n+1):
        u=x0+(x1-x0)*i/n; t=y+amp*math.sin(u/wl*math.tau+ph+.8*math.sin(u*1.7))
        p=[(u,t,z0),(u,y+(t-y)*.7,z1)] if axis=='x' else [(t,u,z0),(y+(t-y)*.7,u,z1)]
        c=[bm.verts.new(q) for q in p]
        if prev: bm.faces.new([prev[0],c[0],c[1],prev[1]])
        prev=c
    return mesh_obj('curtain',bm,mat,smooth=True)
# ---------- shared materials
def metal(name='metal',col='#1b1c1e',rough=.42): return pbr(name,color=rgb(col),rough=rough,bump=.02,vary=.04,metal=.6)
def concrete(name='concrete',tint=(.86,.85,.83),val=.95,scale=3.2,**k): return pbr(name,'wall.concrete',scale,tint=tint,sat=.5,val=val,bump=.45,vary=.16,rough=.72,**k)
def smoothcrete(name='smoothcrete',tint=(1.25,1.23,1.18),val=1.0,scale=3.5,**k): return pbr(name,'wall.plaster-white',scale,tint=tint,sat=.35,val=val,bump=.12,vary=.1,rough=.7,**k)
def plaster(name='plaster',col='#e9e5dc',**k): return pbr(name,color=rgb(col),rough=.86,bump=.08,vary=.05,**k)

# ---------- assets
_cache={}
def furn(fid,x,y,z,rot=0,scale=1.0,tint=None):
    """Instance a CC0 GLB. rot in degrees about Z; model front faces -Y after import."""
    if fid not in _cache or _cache[fid][0] not in bpy.data.collections:
        before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=FIT+fid+'.glb'); new=[o for o in bpy.data.objects if o not in before]
        c=hidden('A_'+fid)
        for o in new:
            for q in list(o.users_collection): q.objects.unlink(o)
            c.objects.link(o)
        _cache[fid]=(c.name,)
    e=bpy.data.objects.new(fid,None); e.instance_type='COLLECTION'; e.instance_collection=bpy.data.collections[_cache[fid][0]]
    e.location=(x,y,z); e.rotation_euler=(0,0,math.radians(rot)); e.scale=(scale,)*3; e['veg']=0; return link(e)
def leafmat(kind,tint,haze=True):
    k=f'leaf_{kind}_{tint}'
    if k in MATS: return MATS[k]
    p=f'{TR}leaves/{kind}_rgba.png'
    if not os.path.exists(p):
        from PIL import Image; Image.open(f'{TR}leaves/{kind}_color.png').convert('RGBA').save(p)
    m,n=newmat(k); uv=n('ShaderNodeTexCoord').outputs['UV']; t=n('ShaderNodeTexImage',{0:uv}); t.image=img(p)
    oi=n('ShaderNodeObjectInfo').outputs['Random']; ri=n('ShaderNodeNewGeometry').outputs['Random Per Island']
    v=n.math('ADD',n.math('MULTIPLY',ri,.5),n.math('MULTIPLY',oi,.35)); v=n.math('ADD',v,.55)
    c=n.mix(1.0,t.outputs[0],tint,'MULTIPLY'); c=n.mix(1.0,c,n('ShaderNodeCombineColor',{0:v,1:v,2:v}).outputs[0],'MULTIPLY')
    d=n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':.55,'Specular IOR Level':.25}).outputs[0]; tl=n('ShaderNodeBsdfTranslucent',{0:n.mix(1.0,c,(1.3,1.5,.6),'MULTIPLY')}).outputs[0]
    s=n('ShaderNodeMixShader',{0:.38,1:d,2:tl}).outputs[0]
    a=n.math('GREATER_THAN',t.outputs[1],.45); tr=n('ShaderNodeBsdfTransparent').outputs[0]
    if haze and HAZE['d']>0:
        cd=n('ShaderNodeCameraData').outputs['View Distance']; f=n.math('SUBTRACT',1.0,n.math('EXPONENT',n.math('MULTIPLY',cd,-HAZE['d'])))
        f=n.math('MULTIPLY',f,n('ShaderNodeLightPath').outputs['Is Camera Ray']); s=n('ShaderNodeMixShader',{0:f,1:s,2:n('ShaderNodeEmission',{0:c4(HAZE['col'])}).outputs[0]}).outputs[0]
    MATS[k]=finish(m,n,n('ShaderNodeMixShader',{0:a,1:tr,2:s}).outputs[0]); return MATS[k]
def barkmat(kind,tint=(1,1,1)):
    k='bark_'+kind+str(tint)
    if k in MATS: return MATS[k]
    m,n=newmat(k); uv=n('ShaderNodeTexCoord').outputs['UV']; t=n('ShaderNodeTexImage',{0:uv}); t.image=img(f'{TR}bark/{kind}_color_1k.jpg')
    b=n('ShaderNodeBump',{'Strength':.6,'Height':n('ShaderNodeRGBToBW',{0:t.outputs[0]}).outputs[0]}).outputs[0]
    MATS[k]=finish(m,n,n('ShaderNodeBsdfPrincipled',{'Base Color':n.mix(1.0,t.outputs[0],tint,'MULTIPLY'),'Roughness':.9,'Normal':b}).outputs[0],True); return MATS[k]
def tree_coll(tid,tint=(1,1,1),leaves=1.0,leafscale=1.0,bark=None,btint=(1,1,1)):
    key=f'T_{tid}_{tint}_{leaves}'
    if key in bpy.data.collections: return bpy.data.collections[key]
    d=json.load(open(f'{TR}{tid}.json')); c=hidden(key); hmax=max(d['b']['p'][1::3]); s=1/hmax   # normalised to 1 m tall
    for part,mat in(('b',barkmat(bark or d['bark'],btint)),('l',leafmat(d['leaf'],tint))):
        if part=='l' and leaves<=0: continue
        g=d[part]; P=np.array(g['p']).reshape(-1,3); U=np.array(g['u']).reshape(-1,2); I=np.array(g['i']).reshape(-1,3)
        if part=='l':
            q=len(P)//4; keep=np.random.RandomState(3).rand(q)<leaves; I=I[np.repeat(keep,2)] if len(I)==2*q else I
            if leafscale!=1:
                Q=P.reshape(q,4,3); m=Q.mean(1,keepdims=True); P=((Q-m)*leafscale+m).reshape(-1,3)
        V=np.stack([P[:,0],-P[:,2],P[:,1]],1)*s
        me=bpy.data.meshes.new(key+part); me.from_pydata(V.tolist(),[],I.tolist()); ul=me.uv_layers.new(); ul.data.foreach_set('uv',U[I.reshape(-1)].reshape(-1)); me.materials.append(mat)
        if part=='b':
            for p in me.polygons: p.use_smooth=True
        c.objects.link(bpy.data.objects.new(key+part,me))
    return c
def tree(tid,x,y,z,h,rot=None,**k):
    c=tree_coll(tid,**k); e=bpy.data.objects.new('veg_'+tid,None); e.instance_type='COLLECTION'; e.instance_collection=c; e.location=(x,y,z)
    w=random.uniform(.9,1.1); e.scale=(h*w,h*w,h); e.rotation_euler=(0,0,random.uniform(0,6.28) if rot is None else rot); e['veg']=1; return link(e)
def grassmat(name,a,b,haze=True):
    if name in MATS: return MATS[name]
    m,n=newmat(name); oi=n('ShaderNodeObjectInfo').outputs['Random']; ri=n('ShaderNodeNewGeometry').outputs['Random Per Island']
    z=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeTexCoord').outputs['UV']}).outputs[1]
    c=n.mix(n.math('MULTIPLY',n.math('ADD',oi,ri),.5),a,b); c=n.mix(n('ShaderNodeMapRange',{0:z,1:0,2:1,3:.35,4:1.0}).outputs[0],(0.01,.012,.006),c)
    d=n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':.5,'Specular IOR Level':.3}).outputs[0]; tl=n('ShaderNodeBsdfTranslucent',{0:c}).outputs[0]
    MATS[name]=finish(m,n,n('ShaderNodeMixShader',{0:.35,1:d,2:tl}).outputs[0],haze); return MATS[name]
def tuft(name,mat,blades=40,r=.12,h=(.04,.09),w=.004,lean=.5,seg=3):
    if name in bpy.data.collections: return bpy.data.collections[name]
    rng=random.Random(name); c=hidden(name)
    for v in range(3):
        bm=bmesh.new(); uvl=bm.loops.layers.uv.new()
        for _ in range(blades):
            a=rng.uniform(0,6.28); rr=r*math.sqrt(rng.random()); bx,by=rr*math.cos(a),rr*math.sin(a); H=rng.uniform(*h); d=rng.uniform(0,6.28); L=rng.uniform(.1,1)*lean*H
            px,py=-math.sin(d),math.cos(d); prev=None
            for k in range(seg+1):
                t=k/seg; ww=w*(1-t*.92); cx=bx+math.cos(d)*L*t*t; cy=by+math.sin(d)*L*t*t; z=H*(t-.18*lean*t*t)
                q=[bm.verts.new((cx-px*ww,cy-py*ww,z)),bm.verts.new((cx+px*ww,cy+py*ww,z))]
                if prev:
                    f=bm.faces.new([prev[0],prev[1],q[1],q[0]])
                    for lp,tt in zip(f.loops,((k-1)/seg,(k-1)/seg,t,t)): lp[uvl].uv=(.5,tt)
                prev=q
        mesh_obj(f'{name}_{v}',bm,mat,c)
    return c
def scatter(target,coll,density,smin=.7,smax=1.3,seed=1,tilt=.12,pick=True,mask=None):
    """Geometry-nodes instancing of a collection on a mesh surface."""
    g=bpy.data.node_groups.new('scatter','GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    n=N(g); i=n('NodeGroupInput'); o=n('NodeGroupOutput')
    dens=density
    if mask:
        nz=n('ShaderNodeTexNoise',{'Vector':n('GeometryNodeInputPosition').outputs[0],'Scale':mask,'Detail':2}).outputs[0]
        dens=n.math('MULTIPLY',n('ShaderNodeMapRange',{0:nz,1:.42,2:.62,3:0,4:1}).outputs[0],density)
    d=n('GeometryNodeDistributePointsOnFaces',{'Mesh':i.outputs[0],'Density':dens,'Seed':seed})
    ci=n('GeometryNodeCollectionInfo',{0:coll}); 
    ci.inputs[1].default_value=pick; ci.inputs[2].default_value=pick
    r=n('FunctionNodeRandomValue',data_type='FLOAT_VECTOR'); r.inputs[0].default_value=(-tilt,-tilt,0); r.inputs[1].default_value=(tilt,tilt,6.283)
    sc=n('FunctionNodeRandomValue',data_type='FLOAT'); sc.inputs[0].default_value=smin; sc.inputs[1].default_value=smax; sc.inputs['Seed'].default_value=7
    ins=n('GeometryNodeInstanceOnPoints',{'Points':d.outputs[0],'Instance':ci.outputs[0],'Pick Instance':pick,'Rotation':r.outputs[0],'Scale':sc.outputs[0]})
    j=n('GeometryNodeJoinGeometry'); g.links.new(ins.outputs[0],j.inputs[0]); g.links.new(i.outputs[0],j.inputs[0]); g.links.new(j.outputs[0],o.inputs[0])
    md=target.modifiers.new('s','NODES'); md.node_group=g; target['scatter']=1; return target
def lawnmat(name='lawn',tint=(.5,.62,.32),haze=True):
    if name in MATS: return MATS[name]
    m,n=newmat(name); tc=n('ShaderNodeTexCoord').outputs['Object']; mp=n('ShaderNodeMapping',{0:tc,3:(.35,)*3}).outputs[0]
    t=n('ShaderNodeTexImage',{0:mp}); t.image=img(TR+'grass.jpg'); mp2=n('ShaderNodeMapping',{0:tc,3:(.047,)*3}).outputs[0]; t2=n('ShaderNodeTexImage',{0:mp2}); t2.image=img(TR+'grass.jpg')
    c=n.mix(.45,t.outputs[0],t2.outputs[0]); c=n.mix(1.0,c,tint,'MULTIPLY')
    MATS[name]=finish(m,n,n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':.95,'Specular IOR Level':.1}).outputs[0],haze); return MATS[name]
def gravelmat(name='gravel',a='#8d877c',b='#5d584f',scale=55,haze=False):
    if name in MATS: return MATS[name]
    m,n=newmat(name); tc=n('ShaderNodeTexCoord').outputs['Object']; v=n('ShaderNodeTexVoronoi',{'Vector':tc,'Scale':scale})
    r=n('ShaderNodeSeparateColor',{0:v.outputs['Color']}).outputs[0]; c=n.mix(r,rgb(a),rgb(b)); d=n.ramp(v.outputs['Distance'],[(0,1),(.75,.15)]); c=n.mix(1.0,c,d,'MULTIPLY')
    bp=n('ShaderNodeBump',{'Strength':1.0,'Distance':.02,'Height':d,}).outputs[0]
    MATS[name]=finish(m,n,n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':.9,'Normal':bp}).outputs[0],haze); return MATS[name]

# ---------- lights
KEL={2700:(1,.56,.24),3000:(1,.63,.33),3500:(1,.72,.46),4000:(1,.8,.6)}
def area(x,y,z,sx,sy,w,k=2700,rot=(0,0,0),col=None,spread=math.pi):
    l=bpy.data.lights.new('area','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=w; l.color=col or KEL[k]; l.spread=spread
    o=link(bpy.data.objects.new('L_area',l)); o.location=(x,y,z); o.rotation_euler=rot; o.visible_camera=False; o.visible_glossy=False; return o
def spot(x,y,z,w,k=2700,ang=70,blend=.6,rot=(0,0,0),r=.03):
    l=bpy.data.lights.new('spot','SPOT'); l.energy=w; l.color=KEL[k]; l.spot_size=math.radians(ang); l.spot_blend=blend; l.shadow_soft_size=r
    o=link(bpy.data.objects.new('L_spot',l)); o.location=(x,y,z); o.rotation_euler=rot; o.visible_glossy=False; return o
def point(x,y,z,w,k=2700,r=.06):
    l=bpy.data.lights.new('pt','POINT'); l.energy=w; l.color=KEL[k]; l.shadow_soft_size=r; o=link(bpy.data.objects.new('L_pt',l)); o.location=(x,y,z); o.visible_glossy=False; o.visible_camera=False; return o
def downlight(x,y,z,w=18,k=2700,ang=80):
    cyl('dl',x,y,z-.012,z+.01,.045,emit('dl',KEL[k],14),20); return spot(x,y,z-.02,w,k,ang)
def sun(az,el,strength,ang=.53,col=(1,.95,.88)):
    """az: compass-ish degrees, direction the light COMES from, measured CCW from +X."""
    l=bpy.data.lights.new('sun','SUN'); l.energy=strength; l.angle=math.radians(ang); l.color=col; o=link(bpy.data.objects.new('L_sun',l))
    a,e=math.radians(az),math.radians(el); d=Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o

# ---------- sky
def sky(stops,az=0,glow=((1,.5,.2),1.5,6),clouds=None,strength=1.0,light=1.0,nishita=None,ground=(.03,.03,.035)):
    """stops: [(sin(elev), rgb)], glow: (colour,gain,exponent) around azimuth az.
    clouds: dict(cover,scale,lit,dark,amt,stretch,seed). light = multiplier for non camera rays."""
    w=bpy.context.scene.world; w.use_nodes=True; w.node_tree.nodes.clear(); n=N(w.node_tree)
    d=n('ShaderNodeTexCoord').outputs['Generated']; s=n('ShaderNodeSeparateXYZ',{0:d}); z=s.outputs[2]
    zc=n.math('MAXIMUM',z,0.0); a=math.radians(az); sd=(math.cos(a),math.sin(a),0)
    if nishita:
        t=n('ShaderNodeTexSky',sky_type='MULTIPLE_SCATTERING'); t.sun_disc=False; t.sun_elevation=math.radians(nishita.get('el',35)); t.sun_rotation=math.radians(90-az); 
        for k in('air_density','aerosol_density','ozone_density','altitude'):
            if k in nishita: setattr(t,k,nishita[k])
        g=nishita.get('gain',.1); base=n.mix(1.0,t.outputs[0],(g,g,g),'MULTIPLY')
        if 'tint' in nishita: base=n.mix(1.0,base,nishita['tint'],'MULTIPLY')
    else: base=n.ramp(zc,stops,'EASE')
    dot=n('ShaderNodeVectorMath',{0:d,1:sd},operation='DOT_PRODUCT').outputs['Value']; dot=n.math('MAXIMUM',dot,0.0)
    if glow:
        gc,gg,ge=glow; low=n.math('EXPONENT',n.math('MULTIPLY',zc,-ge)); g=n.math('MULTIPLY',n.math('MULTIPLY',n.math('POWER',dot,3.0),low),gg)
        base=n.mix(1.0,base,n.mix(1.0,gc,n('ShaderNodeCombineColor',{0:g,1:g,2:g}).outputs[0],'MULTIPLY'),'ADD')
    if clouds:
        k=clouds; inv=n.math('DIVIDE',1.0,n.math('ADD',zc,k.get('h',.10)))
        p=n('ShaderNodeCombineXYZ',{0:n.math('MULTIPLY',s.outputs[0],inv),1:n.math('MULTIPLY',s.outputs[1],inv),2:k.get('seed',0)}).outputs[0]
        st=k.get('stretch',(1,1)); mp=n('ShaderNodeMapping',{0:p,2:(0,0,k.get('rot',.5)),3:(k['scale']*st[0],k['scale']*st[1],1)}).outputs[0]
        nz=n('ShaderNodeTexNoise',{'Vector':mp,'Scale':1.0,'Detail':12,'Roughness':k.get('rough',.58),'Distortion':k.get('dist',.5)}).outputs[0]
        den=n('ShaderNodeMapRange',{0:nz,1:1-k['cover'],2:1-k['cover']+k.get('soft',.22),3:0,4:1},interpolation_type='SMOOTHSTEP').outputs[0]
        nz2=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeVectorMath',{0:mp,1:(math.cos(a)*.12,math.sin(a)*.12,0)},operation='ADD').outputs[0],'Scale':1.0,'Detail':12,'Roughness':.58,'Distortion':k.get('dist',.5)}).outputs[0]
        lit=n('ShaderNodeMapRange',{0:n.math('SUBTRACT',nz,nz2),1:-.05,2:.06,3:0,4:1}).outputs[0]
        warm=n.math('MULTIPLY',lit,n.math('ADD',k.get('amb',.25),n.math('MULTIPLY',n.math('POWER',dot,1.5),1-k.get('amb',.25))))
        cc=n.mix(warm,k['dark'],k['lit']); fade=n('ShaderNodeMapRange',{0:zc,1:.0,2:k.get('fade',.08),3:0,4:1}).outputs[0]
        base=n.mix(n.math('MULTIPLY',n.math('MULTIPLY',den,fade),k.get('amt',.9)),base,cc)
    below=n.math('LESS_THAN',z,0.0); base=n.mix(below,base,ground)
    lp=n('ShaderNodeLightPath').outputs['Is Camera Ray']; k=n('ShaderNodeMapRange',{0:lp,1:0,2:1,3:strength*light,4:strength}).outputs[0]
    bg=n('ShaderNodeBackground',{0:base,1:k}); n('ShaderNodeOutputWorld',{0:bg.outputs[0]}); w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=1024
# ---------- camera / render
def camera(pos,tgt,lens=28,shift=(0,0),level=True,name='cam'):
    """level=True keeps verticals vertical (two-point perspective) and moves the framing with lens shift."""
    c=bpy.data.cameras.new(name); c.lens=lens; c.sensor_width=36; c.clip_end=3000; o=link(bpy.data.objects.new(name,c)); o.location=pos
    d=Vector(tgt)-Vector(pos)
    if level:
        hd=math.hypot(d.x,d.y); c.shift_y=shift[1]+(d.z/hd)*lens/36; d.z=0
    else: c.shift_y=shift[1]
    c.shift_x=shift[0]; o.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def setup(w,h,spp=96,exposure=0.0,look='AgX - Medium High Contrast',clamp=8,bounces=10):
    s=bpy.context.scene; s.render.engine='CYCLES'; cy=s.cycles; cy.device='CPU'; cy.samples=spp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03
    cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.denoising_prefilter='ACCURATE'
    cy.max_bounces=bounces; cy.diffuse_bounces=4; cy.glossy_bounces=5; cy.transmission_bounces=6; cy.transparent_max_bounces=96; cy.sample_clamp_indirect=clamp; cy.caustics_reflective=False; cy.caustics_refractive=False
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.use_persistent_data=True; s.render.threads_mode='AUTO'
    s.view_settings.view_transform='AgX'
    for lk in(look,'AgX - Medium High Contrast','None'):
        try: s.view_settings.look=lk; break
        except TypeError: pass
    s.view_settings.exposure=exposure; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_depth='16'
def render(path):
    import time; t=time.time(); bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True); print(f'RENDERED {path} {time.time()-t:.0f}s',flush=True)
def studio(az=-60,el=42,interior=False,massing=None):
    """Clay presentation: pale model on a dark studio ground, vegetation removed. Same camera as the final."""
    w=bpy.context.scene.world; w.node_tree.nodes.clear(); n=N(w.node_tree)
    z=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeTexCoord').outputs['Generated']}).outputs[2]
    bgc=n.ramp(n.math('MAXIMUM',z,0.0),[(0,rgb('#26313d')),(.35,rgb('#141d26')),(1,rgb('#101820'))]); lp=n('ShaderNodeLightPath').outputs['Is Camera Ray']
    a=n('ShaderNodeBackground',{0:(.62,.72,.9,1),1:.55 if not interior else 2.2}); b=n('ShaderNodeBackground',{0:bgc,1:1.0}); n('ShaderNodeOutputWorld',{0:n('ShaderNodeMixShader',{0:lp,1:a.outputs[0],2:b.outputs[0]}).outputs[0]})
    HAZE.update(col=rgb('#26313d'),d=.011)
    m,n=newmat('CLAY'); finish(m,n,n('ShaderNodeBsdfPrincipled',{'Base Color':c4(rgb('#d9d4ca')),'Roughness':.8}).outputs[0])
    g,n=newmat('CLAYGR'); finish(g,n,n('ShaderNodeBsdfPrincipled',{'Base Color':c4(rgb('#333f4c')),'Roughness':.9}).outputs[0],True)
    gl=glass('clayglass',(.80,.85,.9),.10)
    for o in list(bpy.data.objects):
        nm=o.name.lower()
        if o.type=='LIGHT': o.hide_render=not interior
        if interior and o.type=='LIGHT' and o.data.type!='SUN': o.data.color=(1,.95,.9)
        if o.get('veg') or o.get('ridge') or nm.startswith(('curtain','cp','dl')) and nm.startswith('curtain'): o.hide_render=True
        if o.get('scatter'):
            for md in o.modifiers: md.show_render=False
        if o.type=='MESH':
            gr=o.get('gr') or nm.startswith(('lake','water','rw','w','path','sp','drive')) and not nm.startswith('wall') and not nm.startswith('wl')
            mm=gl if o.get('clayhide') else g if gr else m
            for i in range(len(o.data.materials)): o.data.materials[i]=mm
    sun(az,el,4.2,3,(1,.95,.88))
def lines(path,w,h,ss=2,fadeon=True,width=1.0,only=None,color=(245,243,239),keep_ground=True,thr=.10):
    """Hidden-line drawing: edges from normals, object ids and depth, supersampled."""
    from PIL import Image
    s=bpy.context.scene
    m,n=newmat('IDN'); g=n('ShaderNodeNewGeometry'); v=n('ShaderNodeVectorMath',{0:g.outputs['True Normal'],1:(.5,.5,.5),2:(.5,.5,.5)},operation='MULTIPLY_ADD').outputs[0]; finish(m,n,n('ShaderNodeEmission',{0:v}).outputs[0])
    d,n=newmat('IDD'); cd=n('ShaderNodeCameraData').outputs['View Z Depth']; oi=n('ShaderNodeObjectInfo').outputs['Random']; dd=n.math('DIVIDE',n.math('LOGARITHM',cd,2.0),12.0)
    finish(d,n,n('ShaderNodeEmission',{0:n('ShaderNodeCombineColor',{0:dd,1:oi,2:.5}).outputs[0]}).outputs[0])
    for o in bpy.data.objects:
        if o.get('veg') or o.get('ridge') or o.get('clayhide') or o.type=='LIGHT' or o.name.startswith('curtain') or (only and o.type=='MESH' and not only(o)): o.hide_render=True
        if o.get('scatter'):
            for md in o.modifiers: md.show_render=False
        if o.get('gr') and not keep_ground: o.hide_render=True
    wd=s.world; wd.node_tree.nodes.clear(); q=N(wd.node_tree); q('ShaderNodeOutputWorld',{0:q('ShaderNodeBackground',{0:(0,0,0,1)}).outputs[0]})
    s.view_settings.view_transform='Raw'; s.view_settings.look='None'; s.view_settings.exposure=0; s.cycles.samples=1; s.cycles.use_denoising=False; s.cycles.use_adaptive_sampling=False; s.cycles.pixel_filter_type='BOX'; s.cycles.filter_width=.01
    s.render.resolution_x=w*ss; s.render.resolution_y=h*ss; A_=[]
    for k,mm in(('n',m),('d',d)):
        for me in bpy.data.meshes:
            for i in range(len(me.materials)): me.materials[i]=mm
        s.render.filepath=path+f'.{k}.png'; bpy.ops.render.render(write_still=True)
        im=bpy.data.images.load(path+f'.{k}.png'); im.colorspace_settings.name='Non-Color'; a=np.empty(len(im.pixels),dtype=np.float32); im.pixels.foreach_get(a); A_.append(a.reshape(h*ss,w*ss,4)[::-1,:,:3]); os.remove(path+f'.{k}.png')
    nn,dp=A_; z=2**(dp[...,0]*12); idm=dp[...,1]
    def diff(a,b): return np.abs(a-b)
    E=np.zeros((h*ss,w*ss),bool)
    for ax in(0,1):
        r=lambda x:np.roll(x,1,ax)
        dn=diff(nn,r(nn)).sum(-1)>.12; dz=diff(z,r(z))/np.minimum(z,r(z)); di=(diff(idm,r(idm))>1e-4)&(dz>.003); E|=dn|(dz>.02)|di
    E[0]=E[-1]=0; E[:,0]=E[:,-1]=0
    f=E.astype(np.float32).reshape(h,ss,w,ss).mean((1,3)); f=np.clip(f*ss*width/1.6,0,1)
    fade=np.clip(1.15-np.log2(np.maximum(z.reshape(h,ss,w,ss).max((1,3)),1))/9.5,.25,1); f=f*fade if fadeon else f
    out=np.dstack([np.full((h,w),c,np.uint8) for c in color]+[(f*255).astype(np.uint8)]); Image.fromarray(out,'RGBA').save(path); print('LINES',path,flush=True)

# ---------- own furniture
def softbox(name,b,mat,r=.05,coll=None):
    x0,y0,z0,x1,y1,z1=b; bm=bmesh.new(); _box(bm,b); r=min(r,(x1-x0)*.45,(y1-y0)*.45,(z1-z0)*.45)
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=r,segments=4,profile=.6,affect='EDGES'); return mesh_obj(name,bm,mat,coll,smooth=True)
def linen(name='sofa_linen',col='#b9b1a2'):
    if name in MATS: return MATS[name]
    return pbr(name,'fabric.linen',.5,tint=tuple(v*1.9 for v in rgb(col)),sat=.0,val=1.5,rough=.95,bump=.5,vary=.06)
def place(objs,x,y,z,rot):
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rot),4,'Z')
    for o in objs: o.matrix_world=M@o.matrix_world
def sofa(x,y,z,rot=0,w=2.6,d=1.0,seats=2,mat=None,chaise=None):
    """Low modular sofa, centre origin, front faces -Y."""
    m=mat or linen(); O=[]; h=w/2
    O+=[softbox('s',(-h,-d/2,.12,h,d/2,.30),m,.03)]; O+=[softbox('s',(-h,d/2-.22,.28,h,d/2,.70),m,.06),softbox('s',(-h,-d/2,.28,-h+.2,d/2-.2,.56),m,.06),softbox('s',(h-.2,-d/2,.28,h,d/2-.2,.56),m,.06)]
    sw=(w-.4)/seats
    for i in range(seats):
        a=-h+.2+i*sw; O.append(softbox('s',(a+.005,-d/2-.02,.29,a+sw-.005,d/2-.2,.46),m,.055))
        c=softbox('s',(a+.03,-.09,-.2,a+sw-.03,.09,.2),m,.085); c.location=(0,d/2-.32,.64); c.rotation_euler=(math.radians(-14),0,0); bpy.context.view_layer.update(); O.append(c)
    if chaise:
        s=chaise; a=(h-sw-.2) if s>0 else -h+.2; O+=[softbox('s',(a,-d/2-.75,.12,a+sw+.2*(s>0),-d/2+.02,.30),m,.03),softbox('s',(a+.005,-d/2-.76,.29,a+sw-.005+.2*(s>0),-d/2,.46),m,.055)]
    lg=metal(); O.append(boxes('sl',[(-h+.1,-d/2+.1,0,-h+.14,-d/2+.14,.13),(h-.14,-d/2+.1,0,h-.1,-d/2+.14,.13),(-h+.1,d/2-.14,0,-h+.14,d/2-.1,.13),(h-.14,d/2-.14,0,h-.1,d/2-.1,.13)],lg,.002))
    bpy.context.view_layer.update(); place(O,x,y,z,rot); return O
def pillow(x,y,z,rot,mat,s=.45,tilt=-18):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=16,radius=.5)
    for v in bm.verts:
        p=v.co; e=.42; f=lambda t:math.copysign(abs(t*2)**e,t)/2; v.co=(f(p.x)*s,p.y*.17*(1-.0),f(p.z)*s)
    o=mesh_obj('pillow',bm,mat,smooth=True); o.matrix_world=Matrix.Translation((x,y,z+s*.46))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X'); return o
def firemat():
    if 'firem' in MATS: return MATS['firem']
    m,n=newmat('firem'); tc=n('ShaderNodeTexCoord').outputs['Generated']; mp=n('ShaderNodeMapping',{0:tc,3:(9,9,1.6)}).outputs[0]
    nz=n('ShaderNodeTexNoise',{'Vector':mp,'Scale':1.6,'Detail':5,'Distortion':1.2}).outputs[0]; z=n('ShaderNodeSeparateXYZ',{0:tc}).outputs[2]
    f=n.math('SUBTRACT',nz,n.math('MULTIPLY',z,.55)); c=n.ramp(f,[(.20,(0.003,.0015,.001)),(.33,(.35,.03,.001)),(.47,(.9,.18,.01)),(.64,(1,.45,.08))])
    MATS['firem']=finish(m,n,n('ShaderNodeEmission',{0:c,1:1.9}).outputs[0]); return MATS['firem']
def terrain(name,cx,cy,R,mat,fn,holes=(),res=120): return ground(name,cx-R,cy-R,cx+R,cy+R,0,mat,holes=holes,res=(res,res),fn=fn)
def ridges(specs,mat,seed=0,center=(0,0)):
    """Ring terrain: natural ridgelines around the site. specs=[(inner radius, height, base z)]"""
    from mathutils import noise
    for j,(R,H,base) in enumerate(specs):
        bm=bmesh.new(); rows=16; seg=420; V=[]
        for r in range(rows+1):
            f=r/rows; rad=R*(1+.55*f); env=math.sin(min(1,f*1.25)*math.pi/2)**1.4 if f<.8 else 1; row=[]
            for i in range(seg):
                a=i/seg*math.tau; x,y=rad*math.cos(a),rad*math.sin(a); k=5.2/R
                n=noise.ridged_multi_fractal(Vector((x*k+seed+j*7.3,y*k,seed*.7)),1.0,2.1,6,1.0,2.0)*.42
                row.append(bm.verts.new((center[0]+x,center[1]+y,base+env*H*max(.05,n))))
            V.append(row)
        for r in range(rows):
            for i in range(seg): bm.faces.new([V[r][i],V[r][(i+1)%seg],V[r+1][(i+1)%seg],V[r+1][i]])
        mesh_obj('ridge',bm,mat,smooth=True)['ridge']=1
def forest(n,cx,cy,r0,r1,kinds,hr=(9,16),cam=None,clear=25,fn=None,seed=5,skip=None):
    r=random.Random(seed)
    for i in range(n):
        a=r.uniform(0,math.tau); d=math.sqrt(r.uniform(r0*r0,r1*r1)); x,y=cx+d*math.cos(a),cy+d*math.sin(a)
        if cam and math.hypot(x-cam[0],y-cam[1])<clear: continue
        if skip and skip(x,y): continue
        t,c=r.choice(kinds); tree(t,x,y,(fn(x,y) if fn else 0)-.25,r.uniform(*hr),tint=c)

def soften(p=.6,k2700=None):
    for k in (2700,3000,3500,4000): KEL[k]=tuple(v**p for v in KEL[k])
