"""Five further concept studies. Each is a function(light) returning cameras."""
from kit import *; import skies
G=lambda:(lawnmat(),grassmat('gblade',(.05,.09,.02),(.12,.155,.04)))
def court():
    """Brick Court: a one-storey brick house wrapped around a gravel courtyard. Golden hour."""
    random.seed(3); soften(.55); skies.golden(az=-52,el=17,s=9.5,cover=.45,k=.9)
    br=pbr('brick','wall.brick-white',2.1,tint=(1.18,1.02,.88),sat=.75,val=1.0,rough=.85,bump=.6,vary=.12); wd=pbr('fascia','wall.walnut',2.0,tint=(.9,.68,.5),val=.9,rough=.5,per=.1); sf=pbr('soffit','wall.oak',2.4,tint=(1,.78,.55),val=.95,rough=.5,per=.12)
    st=pbr('stone','wall.plaster-white',2.6,tint=(1.2,1.12,1.0),sat=.35,rough=.65,bump=.12,per=.08); dk=metal(); gv=gravelmat('gravel','#b9ad9a','#857a69',60); wht=plaster('wht','#efe9de'); F=.12
    lw,gm=G(); ground('far',-4000,-4000,4000,4000,-.06,lw); ground('court',-6,-16,13,8,0,gv)
    # back wing (glazed) x -13..14, y 8..14.5
    box('b_fl',(-13,8,0,14,14.5,F),st,0); wall('b_back','x',-13,14,14.2,14.55,0,3.3,br); wall('b_l','x',-13,-5.4,7.9,8.25,0,3.3,br); wall('b_r','x',9.2,14,7.9,8.25,0,3.3,br,[(10.6,11.3,F,2.7)]); wall('b_re','y',8.25,14.2,13.65,14,0,3.3,br)
    glaze('x',-5.4,9.2,8.12,F,3.0,8); box('b_hd',(-5.4,7.95,3.0,9.2,8.25,3.3),dk); glaze('x',10.6,11.3,8.1,F,2.7,1)
    # left wing x -13..-6, y -13..8
    wall('l_r','y',-13,7.9,-6.35,-6,0,3.3,br,[(-9.5,-4.2,F,3.0),(-1.6,-.9,.9,2.7),(1.2,6.4,F,3.0)]); glaze('y',-9.5,-4.2,-6.18,F,3.0,3); glaze('y',1.2,6.4,-6.18,F,3.0,3); glaze('y',-1.6,-.9,-6.18,.9,2.7,1); wall('l_f','x',-12.65,-6.35,-13,-12.65,0,3.3,br); wall('l_l','y',-13,14.5,-13,-12.65,0,3.3,br); box('l_fl',(-12.7,-12.7,0,-6.1,8,F),st,0)
    # roofs with deep eaves
    boxes('roof',[(-14,6.4,3.3,15,15.5,3.62),(-14,-14,3.3,-4.6,6.4,3.62)],wd,.015); boxes('cop',[(-14.03,6.37,3.62,15.03,15.53,3.68),(-14.03,-14.03,3.62,-4.57,6.4,3.68)],dk,.004)
    boxes('sf',[(-4.6+i*.14,6.45,3.27,-4.6+i*.14+.13,7.95,3.3) for i in range(139)]+[(-6.0,-13.9+i*.14,3.27,-4.65,-13.9+i*.14+.13,3.3) for i in range(145)],sf,.002); box('ceil',(-5.4,8.2,3.0,9.2,14.2,3.05),wht,0)
    box('chim',(3.2,10.2,3.3,5.0,11.2,6.4),br,.01); box('chc',(3.1,10.1,6.4,5.1,11.3,6.5),dk)
    # perforated brick garden wall on the right
    B=[]
    for r in range(33):
        for i in range(56):
            y=-16+i*.42+(.21 if r%2 else 0)
            B.append((12.4,y,r*.085,12.62,y+(.30 if 8<r<27 else .415),r*.085+.075))
    boxes('perf',B,pbr('brickp','wall.brick-white',2.1,tint=(1.18,1.0,.86),sat=.7,rough=.9,bump=.5,per=.16),.004); box('perfc',(12.35,-16,2.80,12.67,7.6,2.88),st)
    # paving, rill
    paving('p1',-4.6,5.0,12.3,7.95,.1,st,1.5,.75); paving('p2',-6,-13,-4.4,5.0,.1,st,.75,1.5); boxes('rill',[(7.2,-15,-.3,7.35,5,.12),(8.35,-15,-.3,8.5,5,.12),(7.35,-15,-.3,8.35,5,-.25)],st,.006); poly('rw',[[(7.35,-15,.05),(8.35,-15,.05),(8.35,5,.05),(7.35,5,.05)]],water('rw',(.35,.42,.42),.03,2))
    boxes('sp',[(-3.4+i*1.25,-3.2,-.02,-3.4+i*1.25+1.05,-1.2,.05) for i in range(8)],st,.01)
    # planting
    orn=tuft('orn',grassmat('oblade',(.20,.17,.07),(.32,.25,.12)),130,.12,(.5,1.05),.004,1.1,5); b=ground('bed',9.0,-15.5,12.3,4.6,.01,gravelmat('mulch','#6a5a48','#3a3025',40)); scatter(b,orn,1.6,.7,1.2); b2=ground('bed2',-2.4,-9.8,5.2,-4.4,.012,gravelmat('mulch2','#8d7d68','#5d503f',40)); lav=tuft('lav',grassmat('lblade',(.12,.15,.08),(.20,.19,.14)),110,.13,(.2,.4),.005,.7,3); scatter(b2,lav,2.6,.6,1.3,mask=.6)
    tree('oak_a',1.6,-.0,0,6.8,rot=.6,tint=(.85,.95,.55)); tree('bush_a',-3.6,3.6,0,.9,tint=(.6,.75,.45)); tree('ash_a',11.2,-1.0,0,5.2,rot=2,tint=(.8,.9,.5)); tree('bush_c',4.6,-6.4,0,.8); tree('bush_a',-1.6,-8.6,0,.8,tint=(.6,.75,.45))
    forest(110,0,20,34,95,[('oak_b',(.7,.8,.45)),('ash_b',(.75,.85,.5)),('aspen_b',(.9,.9,.5))],(9,15),cam=(0,-20),clear=42); forest(46,-25,-205,0,85,[('oak_b',(.7,.8,.45)),('ash_b',(.75,.85,.5))],(8,13),seed=17)
    # interior
    sofa(-2.0,12.2,F,0,2.8); furn('table.coffee-round',-2.0,10.7,F); furn('plant.floor-tall',-4.6,13.2,F,0,1.3); box('dt',(4.2,10.6,F+.7,7.4,11.6,F+.76),sf); boxes('dl',[(4.5,10.8,F,4.6,11.4,F+.7),(7.0,10.8,F,7.1,11.4,F+.7)],dk)
    for x in(4.9,5.8,6.7): furn('chair.dining',x,10.3,F,180); furn('chair.dining',x,11.9,F,0)
    furn('light.pendant-modern',5.8,11.1,F+1.35,0,.7); area(1.5,11.2,2.95,12,3.5,260); area(-9.4,3.6,2.95,4,4,80); area(-9.4,-7,2.95,4,4,80); furn('outdoor.table-set',10.2,6.3,.1,20)
    return dict(main=dict(pos=(11.2,-13.2,1.65),tgt=(-1.6,6.0,2.5),lens=25),b=dict(pos=(-3.2,-9.4,1.6),tgt=(3.4,8,2.3),lens=27),d=dict(pos=(-1.0,4.2,1.5),tgt=(-6.3,-6,2.0),lens=30))
def salt():
    """Salt House: white rendered volumes, one cut each. Dry landscape, hard sun."""
    random.seed(5); soften(.55); skies.day(az=-154,el=36,s=8.5,cover=.42,seed=1.7,haze=.0007,k=.8)
    w=pbr('render',color=rgb('#f1ece2'),rough=.9,bump=.12,vary=.05); wd=pbr('oakd','wall.oak',2.4,tint=(1.0,.78,.56),val=.9,rough=.5,per=.12); st=pbr('trav','wall.plaster-white',2.6,tint=(1.5,1.36,1.16),sat=.5,val=1.05,rough=.7,bump=.12,per=.06); dk=metal('bronze','#3a2c1e'); F=.1
    sand=gravelmat('sand','#c9b698','#a48e6e',38,True); hill=pbr('hillt',color=rgb('#9a8466'),rough=1,bump=.0,vary=.3,haze=True)
    from mathutils import noise
    fn=lambda x,y:max(0,math.hypot(x,y-4)-26)*.05*(.6+noise.noise(Vector((x*.02,y*.02,3))))
    PH=[(-6.6,-6.4,8.7,-2.2)]; terrain('land',0,30,220,sand,fn,res=150,holes=PH); ridges([(300,60,-14),(620,150,-14)],hill,3)
    # volumes
    wall('A_f','x',-9,3,0,.5,0,4.2,w,[(-6.2,-1.2,F,3.0)],.02); wall('A_l','y',.5,10,-9,-8.5,0,4.2,w,bevel=.02); wall('A_r','y',.5,10,2.5,3,0,4.2,w,bevel=.02); wall('A_b','x',-9,3,9.5,10,0,4.2,w); box('A_t',(-8.6,.4,3.9,2.6,9.6,4.0),w,0)
    wall('B_f','x',-3.4,9.2,2.6,3.1,4.0,8.2,w,[(4.6,7.8,4.6,7.5)],.02); wall('B_r','y',3.1,11,8.7,9.2,4.0,8.2,w,[(5,6,4.9,7.4)],.02); wall('B_l','y',3.1,11,-3.4,-2.9,4,8.2,w,bevel=.02); wall('B_b','x',-3.4,9.2,10.6,11,4,8.2,w); boxes('B_t',[(-3,3,7.9,8.8,10.8,8.0),(-3.2,2.8,3.95,9.0,10.9,4.05)],w,0)
    box('fin',(8.7,-6,0,9.2,2.6,4.0),w,.02); wall('C_r','y',2.6,11,8.7,9.2,0,4,w,[(4,9,F,3.0)],.02); boxes('fl',[(-8.6,.5,0,3,10.6,F),(3,.1,0,9,10.6,F)],st,0); box('fl_l',(-6.2,.004,F-.01,-1.2,2.3,F+.02),st,0)
    # recessed loggia in A
    box('A_in',(-6.2,2.2,F,-1.2,2.3,3.0),wd,0); battens('A_bt','x',-6.2,-3.75,2.12,2.2,F,3.0,wd,.1,.012); glaze('x',-3.7,-1.2,2.1,F,3.0,2); boxes('A_side',[(-6.25,.5,F,-6.2,2.3,3.0),(-1.2,.5,F,-1.15,2.3,3.0)],w,0); box('A_c',(-6.2,.4,3.0,-1.2,2.3,3.05),wd,0)
    glaze('x',4.6,7.8,2.95,4.6,7.5,2); box('B_rm',(3.4,6.5,4.05,8.7,6.6,7.9),w,0); glaze('x',3,8.7,4.2,F,3.9,3); box('pe',(3,2.6,3.9,8.7,4.2,4.0),wd,0); glaze('y',4,9,8.95,F,3.0,3)
    # stair against volume A
    boxes('st',[(3.05+i*.0,-.2-0,0,3.05,0,0) for i in range(0)]+[(-9-1.25,10-.32*(i+1),0,-9,10-.32*i,.2*(20-i)) for i in range(20)],w,.01)
    # terrace, pool
    paving('ter',-11,-7.6,13,.0,.08,st,1.2,1.2,.008,.05,holes=((-6.4,-6.2,8.7,-2.4),)); P=(-6.4,-6.2,8.6,-2.4)
    boxes('pool',[(P[0],P[1],-1.1,P[2],P[3],-1.0),(P[0]-.2,P[1],-1.1,P[0],P[3],.06),(P[2],P[1],-1.1,P[2]+.1,P[3],.06),(P[0],P[1]-.2,-1.1,P[2],P[1],.06),(P[0],P[3],-1.1,P[2],P[3]+.2,.06)],pbr('ptile',color=(.30,.50,.52),rough=.4,vary=.1,bump=.1),0); poly('w',[[(P[0],P[1],0),(P[2],P[1],0),(P[2],P[3],0),(P[0],P[3],0)]],water('w',(.50,.80,.80),.035,2.2))
    # planting: olives and agave-like grasses
    ol=(.62,.72,.60)
    tree('oak_a',-11.8,-2.6,0,5.6,rot=.5,tint=ol,leaves=.8); tree('oak_a',12.2,-3.2,0,4.6,rot=2.5,tint=ol,leaves=.8); tree('ash_a',-15,8,0,6.4,rot=1,tint=ol); tree('oak_a',16,10,0,6.2,rot=4,tint=ol,leaves=.8)
    ag=tuft('ag',grassmat('ablade',(.10,.15,.10),(.17,.22,.15)),46,.08,(.4,.75),.022,.9,4); dry=tuft('dry',grassmat('dblade',(.34,.26,.13),(.46,.36,.19)),90,.12,(.3,.7),.004,1.1,4)
    for x0,y0,x1,y1 in((-15,-9,-11.2,-1),(13.2,-8,18,6),(-16,-15,18,-8.2)): b=ground('bed',x0,y0,x1,y1,.01,sand); scatter(b,ag,.10,.8,1.6); b=ground('bed',x0,y0,x1,y1,.015,sand); scatter(b,dry,.5,.6,1.3,seed=4,mask=.35)
    g=terrain('scr',0,30,120,sand,lambda x,y:fn(x,y)+.02,res=60,holes=PH); scatter(g,dry,.05,1,2,seed=3); forest(70,0,40,34,130,[('oak_a',ol),('bush_a',(.6,.7,.45))],(2.5,6),cam=(0,-20),clear=36,fn=fn)
    furn('chair.lounge-midcentury',-4.9,1.2,F,-20); area(-3.7,1.4,2.95,4,1.4,30); area(6,7,3.7,4,3,60); sofa(6,8.6,F,0,2.6)
    fab=pbr('outfab',color=(.7,.66,.58),rough=.95,bump=.3)
    for x in(9.7,11.0): softbox('lg',(x,-6.0,.08,x+.8,-4.1,.36),fab,.05); 
    return dict(main=dict(pos=(-1.0,-25,2.7),tgt=(-.2,0,3.4),lens=32),b=dict(pos=(15.5,-13.5,1.6),tgt=(2.0,3,3.8),lens=29),d=dict(pos=(-8.4,-7.4,1.55),tgt=(-1.6,2.0,2.6),lens=30))
def gables():
    """Twin Gables: two charred-timber barns joined by a glass link, first frost."""
    random.seed(9); soften(.8); skies.mist(az=70,k=.62); HAZE.update(col=(.27,.305,.345),d=.0085)
    ch=pbr('charred','wall.walnut',2.0,tint=(.10,.095,.095),sat=.15,val=1.0,rough=.62,bump=.5,per=.35); rf=pbr('seam',color=rgb('#23262a'),rough=.45,metal=.5,vary=.1,bump=.02); sf=pbr('soffit','wall.oak',2.2,tint=(1.05,.80,.55),val=1.0,rough=.5,per=.12); dk=metal(); wht=plaster('wht','#ece6da'); oak=pbr('oakfloor','floor.oak',2.4,tint=(1.05,.9,.75),sat=.85,rough=.42); st=pbr('stone','wall.plaster-white',2.6,tint=(.95,.95,.96),sat=.2,rough=.75,per=.08); F=.15
    frost=grassmat('fblade',(.22,.21,.13),(.46,.44,.36)); lw=lawnmat('frostlawn',(.85,.88,.80)); g=ground('near',-22,-24,30,20,0,lw); scatter(g,tuft('fT',frost,44,.14,(.05,.12),.0034,.8),60,.7,1.5)
    fn=lambda x,y:max(0,math.hypot(x-3,y)-34)*.10; terrain('far',3,20,190,lw,lambda x,y:fn(x,y)-.03,res=110)
    def barn(x0,y0,W,L,eave,ridge,front=True):
        x1=x0+W; xm=(x0+x1)/2; y1=y0+L; ov=.9; s=(ridge-eave)/(W/2)
        # roof planes with standing seams, overhanging front as a deep reveal
        for sgn,xe in((-1,x0),(1,x1)):
            solid('roof',[(xe,y0-ov,eave),(xm,y0-ov,ridge),(xm,y1+.05,ridge),(xe,y1+.05,eave)],(0,0,.22),rf,.01)
            B=[]
            n=int((L+ov)/.45)
            for i in range(n+1):
                y=y0-ov+.02+i*.45; solid('seam',[(xe,y,eave+.22),(xm,y,ridge+.22),(xm,y+.025,ridge+.22),(xe,y+.025,eave+.22)],(0,0,.035),rf,0)
        for x,t in((x0,.25),(x1-.25,.25)):
            box('wl',(x+.02,y0-ov+.02,0,x+t-.02,y1,eave+.02),wht,0)
        battens('cl','y',y0-ov,y1,x0-.03,x0+.03,0,eave+.12,ch,.13,.008); battens('cr','y',y0-ov,y1,x1-.03,x1+.03,0,eave+.12,ch,.13,.008)
        # reveal lining
        boxes('rv',[(x0+.23,y0-ov+.03,0,x0+.26,y0,eave),(x1-.26,y0-ov+.03,0,x1-.23,y0,eave)],sf,0)
        for sgn,xe in((-1,x0),(1,x1)):
            for k in range(7): solid('rs',[(xe,y0-ov+.03+k*.14,eave-.03),(xm,y0-ov+.03+k*.14,ridge-.03),(xm,y0-ov+.03+k*.14+.13,ridge-.03),(xe,y0-ov+.03+k*.14+.13,eave-.03)],(0,0,.02),sf,0)
            solid('ceil',[(xe,y0,eave-.05),(xm,y0,ridge-.05),(xm,y1,ridge-.05),(xe,y1,eave-.05)],(0,0,.03),wht,0)
        box('fl',(x0+.1,y0-ov,0,x1-.1,y1,F),oak,0)
        return xm,s
    def gable_glass(x0,W,y,eave,ridge,n=4):
        x1=x0+W; xm=(x0+x1)/2; h=lambda x:ridge-.1-abs(x-xm)*(ridge-eave)/(W/2); B=[]; a0,a1=x0+.26,x1-.26; w=(a1-a0)/n
        for i in range(n+1): x=a0+i*w; B.append((x-.03,y-.05,F,x+.03,y+.05,h(x)))
        B+= [(a0,y-.05,F,a1,y+.05,F+.06),(a0,y-.05,2.75,a1,y+.05,2.83)]; boxes('gf',B,dk,.003)
        for i in range(n):
            u0,u1=a0+i*w,a0+(i+1)*w; j=random.uniform(-.004,.004)
            for q in([(u0,y+j,F),(u1,y-j,F),(u1,y-j,2.75),(u0,y+j,2.75)],[(u0,y-j,2.83),(u1,y+j,2.83),(u1,y+j,h(u1)),(xm,y,h(xm)) if u0<xm<u1-.01 and u0+.01<xm else (u1,y+j,h(u1)-.001),(u0,y-j,h(u0))]):
                bm=bmesh.new(); bm.faces.new([bm.verts.new(p) for p in q]); o=mesh_obj('pane',bm,glass()); o['clayhide']=1
    barn(-4,0,6.6,15,3.1,6.6); gable_glass(-4,6.6,0,3.1,6.6); barn(6.2,4.5,6.6,13,3.1,6.6); 
    # second barn: mostly solid gable with one tall slot
    xm=9.5; y=4.5
    for a,b,z0 in((6.45,8.3,0),(8.3,9.3,2.75),(9.3,12.55,0)):
        u=a
        while u<b-.01:
            u1=min(u+.138,b); h=lambda x:6.5-abs(x-xm)*3.5/3.3
            solid('g2',[(u,y+random.uniform(-.004,.004),z0),(u1-.008,y,z0),(u1-.008,y,h(u1)),(u,y,h(u))],(0,.05,0),ch,0); u=u1
    glaze('x',8.3,9.3,y+.04,F,2.75,1); wall('g2b','x',6.45,12.55,y+.06,y+.2,0,3.1,wht,[(8.3,9.3,F,2.75)]); solid('g2bt',[(6.45,y+.06,3.1),(12.55,y+.06,3.1),(9.5,y+.06,6.35)],(0,.1,0),wht,0)
    # windows in barn B side + glass link
    glaze('x',2.62,6.2,6.6,F,2.6,3); glaze('x',2.62,6.2,9.4,F,2.6,3); boxes('lr',[(2.5,6.3,2.6,6.3,9.7,2.82)],rf,.01); box('lf',(2.5,6.5,0,6.3,9.5,F),oak,0); box('lc',(2.6,6.5,2.57,6.2,9.5,2.6),sf,0)
    boxes('chm',[(-.0,9,6.0,.9,9.9,8.3)],pbr('brk','wall.brick-white',2.1,tint=(.25,.24,.24),sat=.2,rough=.9,bump=.5),.01)
    # interior barn A
    wall('ia','x',-3.75,2.35,8.2,8.35,F,3.1,wht,[(1.0,1.9,F,2.5)]); solid('iat',[(-3.75,8.2,3.1),(2.35,8.2,3.1),(-.7,8.2,6.4)],(0,.1,0),wht,0); box('stove',(-1.0,7.4,F,-.3,8.1,F+1.2),dk,.02); cyl('flue',-.65,7.75,F+1.2,6.1,.09,dk); box('sg',(-.95,7.38,F+.45,-.35,7.4,F+.95),firemat(),0)
    sofa(-2.6,4.2,F,90,2.6); furn('chair.lounge-midcentury',1.1,5.2,F,-100); furn('table.coffee-round',-.8,4.2,F); furn('plant.floor-tall',1.8,7.4,F,0,1.3); box('rug',(-2.6,2.7,F,1.4,6.2,F+.02),pbr('rug','floor.carpet-wool',1.1,tint=(1.5,1.42,1.28),sat=.4,val=1.1,rough=.95),.004); furn('chair.arm-modern',.6,2.5,F,-60)
    for y in(1.6,3.9,6.2): boxes('beam',[(-3.8,y,3.0,2.4,y+.14,3.2)],sf,.006)
    furn('light.pendant-modern',-.7,3.2,2.35,0,.9); point(-.7,3.2,2.45,60); area(-.7,4,5.4,2,5,420,2700); area(9.5,9,3.0,3,4,260); area(4.4,8,2.5,2.4,2,70); area(-.7,-.45,3.2,2,.5,16)
    # approach, planting
    boxes('path',[(-1.6+.35*math.sin(i*.35),-1.9-i*1.0,-.02,.1+.35*math.sin(i*.35),-1.15-i*1.0,.05) for i in range(22)],st,.01); paving('ter',-4.2,-1.0+-.4,2.8,-.9,.1,st,1.2,.5)
    orn=tuft('orn',grassmat('oblade',(.24,.19,.10),(.40,.33,.20)),130,.12,(.5,1.1),.004,1.1,5)
    for b_ in((2.9,-1.5,6.0,5.8),(-6.4,-1.5,-4.2,9),(6.2,2.6,12.6,4.3)): b=ground('bed',*b_[:2],*b_[2:],.01,gravelmat('mulch','#4a4038','#221c18',40)); scatter(b,orn,1.7,.7,1.2,seed=int(b_[0]*7)%50)
    tree('aspen_a',4.4,2.0,0,8.2,rot=.5,tint=(.8,.75,.5),leaves=.35); tree('aspen_c',-6.6,1.5,0,6.0,rot=2,tint=(.8,.75,.5),leaves=.4)
    pk=[('pine_a',(.45,.55,.5)),('pine_b',(.42,.52,.48)),('pine_b',(.38,.48,.45))]; forest(150,3,8,22,75,pk,(12,21),cam=(-8,-20),clear=30,fn=fn,seed=8); forest(170,3,8,75,150,pk,(14,22),cam=(-8,-20),clear=36,fn=fn,seed=12)
    return dict(main=dict(pos=(-9.0,-15.5,1.6),tgt=(2.6,2.5,3.5),lens=29),b=dict(pos=(-.7,-9.6,1.6),tgt=(-.7,0,3.2),lens=31),d=dict(pos=(12.5,-7.5,1.6),tgt=(3.4,5.5,2.9),lens=30))
def room():
    """The Long Room: double-height interior study. North light, oak, concrete, linen."""
    random.seed(4); soften(.6); skies.day(az=150,el=33,s=9,cover=.55,k=1.5,haze=.002)
    conc=concrete('concrete',tint=(.95,.93,.90),val=1.0,scale=3.4); oak=pbr('oakfloor','floor.oak',2.6,tint=(1.15,1.0,.84),sat=.75,val=1.05,rough=.40,bump=.1); ow=pbr('oakwall','wall.oak',2.6,tint=(1.08,.90,.70),sat=.95,val=1.0,rough=.45,per=.07); wht=plaster('wht','#efeae0'); dk=metal(); st=pbr('stone','wall.plaster-white',2.6,tint=(1.3,1.24,1.14),sat=.3,rough=.6)
    W,Lh,H=7.4,13.0,5.6   # room x 0..W, y 0..Lh ; glazing on x=0 (left), camera looks +y
    box('fl',(0,-1,-.1,W,Lh,0),oak,0); wall('back','x',0,W+.3,Lh,Lh+.3,0,H,conc,[(5.2,6.6,0,2.6)]); glaze('x',5.2,6.6,Lh+.15,0,2.6,1); wall('right','y',-1,Lh,W,W+.3,0,H,wht,[(8.6,12.6,3.05,H)]); wall('front','x',0,W,-1.3,-1,0,H,wht)
    glaze('y',.4,Lh-.5,-.05,0,H-.35,9,.05,.12,rails=(2.9,)); boxes('lp',[(-.3,-1,0,0,.4,H),(-.3,Lh-.5,0,0,Lh,H),(-.3,-1,H-.35,0,Lh,H)],conc,.006)
    box('ceil',(0,-1,H,W,Lh,H+.1),wht,0); boxes('beams',[(0,.6+i*1.25,H-.42,W,.6+i*1.25+.12,H) for i in range(10)],ow,.008); solid('rf',[(-.6,-1.5,H+.1),(W+.4,-1.5,H+.1),(W+.4,Lh+.5,H+.1),(-.6,Lh+.5,H+.1)],(0,0,.3),conc,0)
    # concrete chimney breast w/ fire
    box('cb',(1.5,Lh-.75,0,4.3,Lh,H-.0),conc,.01); box('fi',(1.9,Lh-.77,.42,3.9,Lh-.75,.95),firemat(),0); boxes('ff',[(1.85,Lh-.79,.37,3.95,Lh-.74,.42),(1.85,Lh-.79,.95,3.95,Lh-.74,1.0)],dk,.002); box('hr',(.3,Lh-1.3,.0,4.9,Lh-.0,.30),st,.01)
    boxes('logs',[(4.42,Lh-.6,.32,5.0,Lh-.1,.36)],dk) ; 
    # oak wall + shelves + gallery on right
    boxes('op',[(W-.05,-.98+i*.40,0,W-.0,-.98+i*.40+.392,2.75) for i in range(24)],ow,.003); boxes('gal',[(W-1.5,8.2,2.78,W,Lh,3.0)],conc,.01); 
    for i in range(4): pane('y',8.2+i*1.2+.02,8.2+(i+1)*1.2-.02,W-1.46,3.0,4.0,glass())
    pane('x',W-1.44,W-.02,8.24,3.0,4.0,glass()); boxes('hr2',[(W-1.49,8.2,4.0,W-1.43,Lh,4.04),(W-1.49,8.2,4.0,W,8.26,4.04)]+[(W-1.475,y-.015,3.0,W-1.445,y+.015,4.0) for y in(8.225,9.4,10.6,11.8)]+[(W-.04,8.215,3.0,W-.01,8.245,4.0),(W-1.49,8.2,3.0,W-1.43,Lh,3.03)],dk); box('gb',(W+.3,8.6,3.0,W+2.0,12.6,3.05),oak,0); wall('gbw','y',8.4,12.8,W+2.0,W+2.1,3,H,ow); box('gbc',(W,8.4,H,W+2.1,12.8,H+.1),wht,0); boxes('bk',[(W+1.6,8.7+i*.95,3.05,W+2.0,8.7+i*.95+.05,5.2) for i in range(5)]+[(W+1.6,8.7,3.5+j*.5,W+2.0,12.55,3.54+j*.5) for j in range(4)],ow,.003)
    rb=random.Random(2)
    for j in range(3):
        y=8.8
        while y<12.4:
            t=rb.uniform(.02,.05); 
            if rb.random()<.8: box('bkk',(W+1.66,y,3.54+j*.5,W+1.9,y+t,3.54+j*.5+rb.uniform(.2,.32)),pbr('bk%d'%rb.randint(0,4),color=rb.choice([(.35,.3,.24),(.1,.12,.15),(.5,.45,.36),(.28,.14,.07),(.6,.56,.5)]),rough=.8),.001)
            y+=t+.002
    # furniture
    box('rug',(1.1,5.0,0,6.0,10.6,.02),pbr('rug','floor.carpet-wool',1.1,tint=(1.75,1.66,1.5),sat=.4,val=1.15,rough=.95,bump=.4),.006)
    sofa(5.5,8.0,0.02,-90,3.4,1.05,3); pillow(5.62,6.8,.46,-100,pbr('pg',color=rgb('#9a7436'),rough=.95,bump=.4)); pillow(5.62,9.1,.46,-80,pbr('pd',color=rgb('#4a5058'),rough=.95,bump=.4)); furn('chair.lounge-midcentury',1.9,6.6,0.02,110); furn('chair.lounge-midcentury',1.9,8.9,0.02,75); furn('table.coffee-round',3.7,7.9,.02,0,1.35); furn('decor.books',3.55,7.9,.55,20,.8); furn('decor.vase-ceramic',3.95,7.75,.55,0,.9)
    box('dt',(3.0,1.0,.72,4.1,3.9,.77),ow,.008); boxes('dl',[(3.2,1.3,0,3.9,1.36,.72),(3.2,3.5,0,3.9,3.56,.72)],dk)
    for y in(1.6,2.45,3.3): furn('chair.dining',2.75,y,0,90); furn('chair.dining',4.35,y,0,-90)
    for y in(1.6,2.45,3.3): furn('light.pendant-modern',3.55,y,1.62,0,.6); point(3.55,y,1.7,7); cyl('cord',3.55,y,2.2,H-.02,.006,dk,8)
    furn('plant.floor-tall',.75,11.0,0,40,1.7); furn('plant.floor-02',6.9,4.6,0,0,1.2); furn('art.frame-landscape',W-.06,6.6,1.35,90,1.5)
    # a small print of a house in the frame
    X=W-.064; box('art',(X,6.10,1.41,X+.008,7.10,2.04),pbr('paper',color=(.80,.77,.70),rough=.9),0); ink=pbr('ink',color=(.018,.028,.040),rough=.9)
    boxes('art1',[(X-.002,6.22,1.592,X,6.98,1.597),(X-.002,6.30,1.597,X,6.76,1.695)],ink,0); box('art2',(X-.002,6.54,1.695,X,6.93,1.79),pbr('ink2',color=(.13,.16,.19),rough=.9),0); box('art3',(X-.004,6.38,1.605,X-.002,6.52,1.68),pbr('ink3',color=(.62,.36,.07),rough=.9),0)
    furn('cabinet.wood-modern',W-.35,2.4,0,-90,1.0); furn('decor.vase-tall',W-.35,1.9,.8,0,1.0)
    for y in(.9,4.4): drape(y,y+.9,.18,0.02,H-.4,axis='y')
    for y in(9,11.5): downlight(W-.8,y,2.77,10)
    area(3.7,6,H-.5,5,8,60,4000); area(W+1.1,10.6,H-.1,1.4,3.5,45,3500)
    lw,gm=G(); g=ground('gr',-260,-160,-.4,260,-.12,lw); ground('gr3',-.4,Lh+.45,200,260,-.12,lw); scatter(ground('gn3',-.4,Lh+.45,16,30,-.1,lw),tuft('lawnT3',gm,46,.13,(.035,.075),.0032,.6),60); g2=ground('gn',-9,-4,-.4,18,-.1,lw); scatter(g2,tuft('lawnT',gm,46,.13,(.035,.075),.0032,.6),60); orn=tuft('orn',grassmat('oblade',(.20,.18,.08),(.32,.26,.13)),130,.12,(.5,1.05),.004,1.1,5); scatter(ground('b',-2.6,-2,-.6,16,-.05,lw),orn,1.6)
    tree('aspen_a',-4.5,4.5,-.1,7.5,rot=1,tint=(.8,.95,.55)); tree('aspen_a',-6.2,8.5,-.1,8.5,rot=3,tint=(.8,.95,.55)); tree('aspen_c',-3.6,11.5,-.1,6,rot=2,tint=(.8,.95,.55)); forest(60,-45,8,8,34,[('oak_b',(.6,.75,.42)),('ash_b',(.65,.8,.45))],(9,14)); far=[('oak_b',(.55,.7,.42)),('ash_b',(.6,.75,.45))]
    tree('aspen_c',8.6,25,-.1,6.5,rot=.7,tint=(.8,.95,.55)); forest(70,20,75,6,45,far,(9,14),seed=9); forest(110,-95,30,6,60,far,(10,15),seed=14)   # what the garden door and the far windows look out on
    return dict(main=dict(pos=(4.35,-.7,1.5),tgt=(3.55,12,1.95),lens=19.5),b=dict(pos=(6.9,11.6,1.55),tgt=(1.2,4.5,1.75),lens=22),d=dict(pos=(1.0,4.6,1.45),tgt=(6.6,10.2,1.95),lens=24))
def pavilion():
    """Still Pavilion: a single thin roof over water, blue hour."""
    random.seed(6); soften(.85); skies.blue(az=95,k=1.7); HAZE.update(col=(.11,.145,.225),d=.0042)
    rf=pbr('roof',color=rgb('#d6d1c6'),rough=.7,vary=.06); sf=pbr('soffit','wall.oak',2.4,tint=(1.0,.76,.52),val=1.0,rough=.45,per=.12); st=pbr('stone','wall.plaster-white',2.6,tint=(1.0,.97,.92),sat=.3,rough=.6,per=.07); dk=metal(); conc=concrete(); oak=pbr('oakfloor','floor.oak',2.4,tint=(1.05,.9,.75),sat=.85,rough=.42); ow=pbr('oakwall','wall.oak',2.6,tint=(1.05,.82,.6),rough=.45,per=.07); F=.42
    from mathutils import noise
    lake=water('lake',bump=.022,scale=1.1,deep=(.004,.008,.012),base=.05); poly('lake',[[(-400,-200,0),(400,-200,0),(400,10,0),(-400,10,0)]],lake)
    lw,gm=G(); fn=lambda x,y:(min(1,max(0,y-7.5)/3)*.35-.1+max(0,y-26)*.16*(.8+noise.noise(Vector((x*.02,y*.02,1))))); terrain('shore',0,150,143,lw,fn,res=140)
    ridges([(300,90,-8),(560,210,-8)],pbr('mount',color=(.03,.04,.045),rough=1,bump=0,vary=.2,haze=True),11)
    box('pl',(-13,-3.4,.12,13,7.6,F),st,.01); boxes('plu',[(-12.6,-3.0,-1,12.6,7.4,.12)],dk,0); paving('pf',-13,-3.4,13,7.6,F+.012,st,1.6,.8,.008,.02)
    box('rf',(-14.4,-4.6,3.72,14.4,8.8,3.98),rf,.012); boxes('sf',[(-14.35+i*.16,-4.55,3.68,-14.35+i*.16+.15,8.75,3.72) for i in range(179)],sf,.002)
    glaze('x',-9.6,9.6,-1.2,F,3.68,8); glaze('x',-9.6,9.6,6.2,F,3.68,8); glaze('y',-1.2,6.2,-9.6,F,3.68,3); glaze('y',-1.2,6.2,9.6,F,3.68,3)
    boxes('col',[(x-.05,y-.05,F,x+.05,y+.05,3.7) for x in(-12.6,-4.2,4.2,12.6) for y in(-3.0,7.2)],dk,.004)
    box('core',(-2.6,2.4,F,2.6,5.0,3.68),ow,.006); box('cf',(-1.2,2.37,F+.45,1.2,2.4,F+1.0),firemat(),0); box('cs',(-2.6,2.0,F,2.6,2.4,F+.32),conc)
    sofa(-5.6,3.6,F+.02,0,3.0,1.0,3); furn('table.coffee-round',-5.6,1.7,F+.02,0,1.2); furn('chair.lounge-midcentury',-7.9,1.6,F+.02,60); furn('plant.floor-tall',-8.8,5.2,F+.02,0,1.4); furn('light.pendant-modern',6.0,2.4,F+1.55,0,.7); point(6.0,2.4,F+1.62,20)
    box('dt',(4.4,1.8,F+.72,7.8,2.9,F+.77),ow); boxes('dl',[(4.8,2.0,F,4.9,2.7,F+.72),(7.3,2.0,F,7.4,2.7,F+.72)],dk)
    for x in(5.2,6.1,7.0): furn('chair.dining',x,1.5,F,180); furn('chair.dining',x,3.2,F,0)
    furn('plant.floor-02',8.8,5.2,F+.02,0,1.2)
    area(-5.8,2.4,3.6,5.5,5,330); area(6,2.4,3.6,5.5,5,330); area(0,.4,3.6,4,1.6,110)
    for x in(-12,-8.4,-4.8,-1.2,1.2,4.8,8.4,12): downlight(x,-2.6,3.68,22)
    boxes('step',[(-1.4,-3.4-.9*(i+1)-.1*i,.1,1.4,-3.4-.9*i-.1*i,.22) for i in range(0)],st)
    pk=[('pine_a',(.4,.5,.46)),('pine_b',(.38,.48,.45)),('ash_b',(.4,.5,.36))]; forest(220,0,60,0,72,pk,(10,19),fn=fn,seed=2,skip=lambda x,y:y<15 or (abs(x)<15 and y<19)); forest(160,0,130,0,120,pk,(12,20),fn=fn,seed=4,skip=lambda x,y:y<60)
    orn=tuft('orn',grassmat('oblade',(.16,.15,.07),(.25,.21,.11)),130,.12,(.5,1.05),.004,1.1,5)
    for a,b in((-40,-14.6),(14.6,40)): scatter(ground('sh',a,8.6,b,12.5,.16,lw),orn,1.3)
    return dict(main=dict(pos=(0,-27,1.35),tgt=(0,0,2.25),lens=30),b=dict(pos=(20,-17.5,1.5),tgt=(3.0,1,2.4),lens=30),d=dict(pos=(-15.5,-7.2,1.6),tgt=(-3.5,1.6,2.2),lens=27))
