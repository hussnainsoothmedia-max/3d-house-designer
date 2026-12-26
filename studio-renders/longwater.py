"""Long Water House: the studio's lead concept. One model, every view."""
from kit import *; import skies
F=.18      # ground floor finish level
def build(night=True,interior=False,rail=(.03,.10)):   # rail: reflection of the roof balustrade, straight on and at a grazing angle
    if interior:
        for k_ in KEL: KEL[k_]=tuple(v**.55 for v in KEL[k_])
        KEL[2700]=(1,.76,.52)
    random.seed(7)
    conc=concrete(); pale=pbr('pale','wall.plaster-white',4.2,tint=(1.5,1.46,1.38),sat=.25,val=1.05,rough=.75,bump=.08,vary=.07)
    timber=pbr('timber','wall.walnut',2.2,tint=(.86,.66,.50),sat=1.05,val=.82,rough=.5,bump=.2,per=.16); soffit=pbr('soffit','wall.oak',2.4,tint=(1.0,.78,.55),sat=1.1,val=.95,rough=.5,per=.1)
    stone=pbr('stone','wall.plaster-white',2.6,tint=(1.18,1.12,1.02),sat=.35,val=1.0,rough=.62,bump=.12,per=.07,vary=.1); dk=metal(); wht=plaster('ceil','#eeeae2')
    oak=pbr('oakfloor','floor.oak',2.4,tint=(1.05,.9,.75),sat=.85,val=1.0,rough=.42,bump=.1); oakw=pbr('oakwall','wall.oak',2.6,tint=(1.0,.84,.66),sat=1,val=.95,rough=.45,bump=.1,per=.06)
    # --- base + floors
    boxes('plinth',[(3.5,.4,0,19.6,9,F-.02),(-2.9,.5,0,3.5,8.9,F-.02)],conc); boxes('fl',[(6.0,.2,F-.02,19.5,8.9,F),(3.5,2.6,F-.02,6.0,8.9,F)],oak,0)   # no two faces may share a plane: they render black
    # garage block (board-formed)
    wall('g_front','x',-3,3.5,.4,.75,F-.45,3.55,conc,[(1.9,2.3,F+.0,3.2)]); wall('g_left','y',.75,8.65,-3,-2.65,0,3.55,conc,[(1.6,7.4,0.02,2.75)])
    battens('g_door','y',1.6,7.4,-2.93,-2.86,.03,2.75,timber,.09,.012); wall('g_back','x',-3,3.5,8.65,9,0,3.55,conc,[(-1.4,-.2,F,2.9)]); wall('g_right','y',.75,8.65,3.15,3.5,0,3.55,conc)
    glaze('x',1.9,2.3,.58,F,3.2,1); battens('g_bd','x',-1.4,-.2,8.72,8.78,F,2.9,timber,.1,.01)
    # entry recess
    boxes('steps',[(3.6,-.6,0,5.5,2.4,F),(5.5,.15,0,6,2.4,F),(3.6,-1.0,0,5.5,-.6,.09)],stone); wall('e_back','x',3.5,6.2,2.4,2.6,F,3.5,conc,[(3.7,5.95,F,3.3)])
    battens('door','x',3.75,5.05,2.42,2.5,F+.02,3.28,timber,.105,.006); glaze('x',5.1,5.95,2.5,F,3.3,1); box('pull',(4.88,2.33,F+.7,4.92,2.37,F+2.1),pbr('brass',color=(.6,.4,.16),rough=.3,metal=1,bump=0),.004)
    # living glazing
    glaze('x',6.2,19.5,.15,F,3.45,6,open_=()); glaze('y',.15,6.2,19.5,F,3.45,3); wall('l_right','y',6.2,9,19.3,19.6,F,3.55,conc); wall('l_left','y',.1,2.6,6.0,6.2,F,3.5,conc)
    wall('l_back','x',3.5,19.5,8.7,9,F,3.55,conc,[(13.2,18.9,F,3.4),(7,10.4,F+1.05,2.6)]); glaze('x',13.2,18.9,8.85,F,3.4,3); glaze('x',7,10.4,8.85,F+1.05,2.6,2)
    # living roof slab + soffit
    boxes('slab1',[(5.4,-1.9,3.58,21.4,9.7,3.9)],pale,.012); battens('sof','y',-1.85,.1,3.52,3.58,3.52,3.58,soffit,1,0) if 0 else None
    boxes('soffit',[(5.45,-1.85+i*.14,3.53,21.35,-1.85+i*.14+.13,3.58) for i in range(14)]+[(19.62,.12+i*.14,3.53,21.35,.12+i*.14+.13,3.58) for i in range(67)],soffit,.003)
    box('ceil1',(3.5,.2,3.45,19.5,8.7,3.57),wht,0); boxes('cols',[(20.9,-1.45,F,21.0,-1.35,3.55),(20.9,8.9,F,21.0,9.0,3.55)],dk)
    # --- upper box: a pale tube with recessed glazing and sliding timber screens
    U=4.0; T=7.0; y0,y1=-2.1,8.6; x0,x1=-5,11.2
    boxes('tube',[(x0,y0,3.62,x1,y1,U-.02),(x0,y0,T,x1,y1,T+.34)],pale,.012); wall('u_l','y',y0,y1,x0,x0+.34,U-.02,T,pale,[(4.6,5.2,U+.3,T-.2)]); wall('u_r','y',y0,y1,x1-.34,x1,U-.02,T,pale,[(2.2,4.6,U,U+2.5)])
    glaze('y',4.6,5.2,x0+.2,U+.3,T-.2,1); glaze('y',2.2,4.6,x1-.17,U,U+2.5,2)
    glaze('x',x0+.34,x1-.34,y0+1.15,U,T,8); box('ufl',(x0+.34,y0+1.2,U-.02,x1-.34,y1-.3,U),oak,0); box('uceil',(x0+.34,y0+.1,T-.06,x1-.34,y1-.3,T),wht,0)
    boxes('rail',[(x0+.34,y0+.12,U+1.0,x1-.34,y0+.16,U+1.04)],dk,.003); pane('x',x0+.34,x1-.34,y0+.14,U,U+1.0,glass())
    for a,b in((x0+.4,x0+2.5),(x0+2.55,x0+4.65),(5.6,7.7)):
        battens('screen','x',a,b,y0+.3,y0+.36,U+.03,T-.08,timber,.045,.055); boxes('sf',[(a,y0+.28,U,b,y0+.38,U+.04),(a,y0+.28,T-.1,b,y0+.38,T-.06),(a,y0+.28,U,a+.04,y0+.38,T-.06),(b-.04,y0+.28,U,b,y0+.38,T-.06)],dk,.003)
    H=[(-3.2,-.6,U+.9,T-.35),(1.2,2.0,U,T-.35),(4.2,8.8,U+.0,T-.35)]
    wall('u_back','x',x0,x1,y1-.3,y1-.06,U-.02,T,pale,H); battens('u_bb','x',x0,x1,y1-.06,y1,3.62,T+.0,timber,.07,.02,holes=H)
    for h in H: glaze('x',h[0],h[1],y1-.16,h[2],h[3],max(1,round((h[1]-h[0])/1.3)))
    boxes('coping',[(x0-.03,y0-.03,T+.34,x1+.03,y1+.03,T+.38)],dk,.004); boxes('pv',[(-3.6+i*1.75,2+j*1.15,T+.42,-1.95+i*1.75,3.05+j*1.15,T+.46) for i in range(7) for j in range(4)],pbr('pv',color=(.008,.011,.02),rough=.12,bump=0,vary=0),.004)
    # rooms upstairs
    boxes('part',[(-.1,-.9,U,.02,8.3,T-.06),(5.2,-.9,U,5.32,8.3,T-.06)],wht,0); boxes('uwall',[(x0+.4,3.6,U,-.1,3.7,T-.06),(.02,4.4,U,5.2,4.5,T-.06)],oakw,0); box('uw2',(5.32,3.9,U,8.6,4.0,T-.06),wht,0)
    drape(-1.6,-.15,-.72,U+.02,T-.08); drape(.1,1.5,-.72,U+.02,T-.08); drape(9.2,10.8,-.72,U+.02,T-.08)
    boxes('bed',[(1.6,2.3,U+.12,3.6,4.3,U+.42),(1.2,4.3,U,4.0,4.4,U+1.2)],oakw,.01); boxes('mat',[(1.62,2.25,U+.42,3.58,4.28,U+.68)],pbr('linen',color=(.72,.69,.63),rough=.95,bump=.3),.06)
    furn('art.frame-landscape',7,3.88,U+1.4,0,1.5); furn('chair.lounge-midcentury',7.2,1.2,U,20); furn('plant.floor-tall',9.9,3.2,U,0,1.2)
    # roof terrace
    boxes('rdeck',[(11.3,-1.6+i*.15,3.9,20.9,-1.6+i*.15+.14,3.94) for i in range(73)],pbr('deckw','wall.oak',2.4,tint=(.78,.66,.55),sat=.7,val=.8,rough=.7,per=.15),.003)
    for a in((('x',11.25,21.1,-1.55)),(('x',11.25,21.1,9.4)),(('y',-1.55,9.4,21.1))):
        n=5; w=(a[2]-a[1])/n
        for i in range(n): pane(a[0],a[1]+i*w+.02,a[1]+(i+1)*w-.02,a[3],3.9,4.95,glass('railglass',base=rail[0],edge=rail[1]))
    furn('outdoor.table-set',15.5,2.5,3.94,15,1.0); furn('planter.box-long',19.6,7.6,3.94,90,1.0)
    # --- deck, pool
    P=(7.6,-8.4,20.6,-4.4); paving('deck',5.5,-9.6,22.4,.15,F,stone,1.2,.6,.008,.05,holes=(P,)); 
    wall_=[(5.5,-9.6,0,22.4,-9.45,F-.05),(5.5,-9.45,0,5.65,.1,F-.05),(22.25,-9.45,0,22.4,9.6,F-.05)]; boxes('dkedge',wall_,conc); boxes('dkbase',[(5.6,-9.5,0,22.3,-8.62,F-.055),(5.6,-4.18,0,22.3,.1,F-.055),(5.6,-9.5,0,7.38,.1,F-.055),(20.82,-9.5,0,22.3,9.5,F-.055)],conc,0); paving('deckr',19.65,.15,22.4,9.6,F,stone,1.2,.6); paving('deckb',6.2,9.02,22.4,13.2,F,stone,1.2,.6); boxes('dkb2',[(6.25,9.6,0,22.35,13.1,F-.055)],conc,0); furn('outdoor.table-set',16.2,11.3,F,30)
    tile=pbr('pooltile',color=(.16,.36,.40),rough=.3,bump=.1,vary=.15); boxes('pool',[(P[0],P[1],-1.2,P[2],P[3],-1.1),(P[0]-.2,P[1]-.0,-1.2,P[0],P[3],F-.06),(P[2],P[1],-1.2,P[2]+.2,P[3],F-.06),(P[0],P[1]-.2,-1.2,P[2],P[1],F-.06),(P[0],P[3],-1.2,P[2],P[3]+.2,F-.06)],tile,0)
    poly('water',[[(P[0],P[1],F-.09),(P[2],P[1],F-.09),(P[2],P[3],F-.09),(P[0],P[3],F-.09)]],water())
    # loungers
    fab=pbr('outfab',color=(.62,.58,.5),rough=.95,bump=.3)
    for x in(9.4,11.4,16.8,18.8):
        boxes('lf',[(x,-3.5,F+.2,x+.75,-1.55,F+.26),(x+.04,-3.4,F,x+.1,-3.34,F+.2),(x+.65,-3.4,F,x+.71,-3.34,F+.2),(x+.04,-1.7,F,x+.1,-1.64,F+.2),(x+.65,-1.7,F,x+.71,-1.64,F+.2)],soffit,.004); boxes('lc',[(x+.03,-3.48,F+.26,x+.72,-2.25,F+.38)],fab,.03)
        o=box('lb',(x+.03,-.02,-.05,x+.72,.72,.07),fab,.03); o.location=(0,-2.24,F+.33); o.rotation_euler=(math.radians(38),0,0)
    # --- ground-floor interior
    rug=pbr('rug','floor.carpet-wool',1.1,tint=(1.5,1.42,1.28),sat=.4,val=1.1,bump=.4,rough=.95); box('rug',(12.6,1.3,F,17.6,5.2,F+.02),rug,.005)
    sofa(15.0,4.75,F,0,3.0,1.0,3); pillow(13.95,4.85,F+.44,12,pbr('pg',color=rgb('#8a6a3a'),rough=.95,bump=.4)); pillow(16.1,4.88,F+.44,-10,pbr('pd',color=rgb('#3a4048'),rough=.95,bump=.4)); furn('chair.arm-modern',12.9,2.7,F,100); furn('chair.lounge-midcentury',17.4,2.3,F,-115); furn('table.coffee-round',15.1,2.9,F,0,1.15); furn('decor.books',15.0,2.9,F+.47,20,.8); furn('decor.vase-ceramic',15.35,2.75,F+.47,0,.8)
    furn('plant.floor-tall',18.7,5.6,F,0,1.45); furn('decor.vase-tall',12.2,7.0,F+.3)
    # hearth wall dividing living and dining
    box('hearth',(11.5,3.6,F,12.0,7.4,3.45),conc,.01); box('fire',(11.99,4.6,F+.38,12.01,6.5,F+.86),firemat(),0); boxes('firef',[(11.98,4.55,F+.33,12.03,6.55,F+.38),(11.98,4.55,F+.86,12.03,6.55,F+.91),(11.98,4.55,F+.33,12.03,4.6,F+.91),(11.98,6.5,F+.33,12.03,6.55,F+.91)],dk,.002); box('bench',(12.0,3.6,F,12.45,7.4,F+.3),conc,.008)
    # dining + kitchen
    box('dt',(7.4,2.2,F+.72,10.6,3.3,F+.77),oakw,.01); boxes('dl',[(7.9,2.5,F,8.0,3.0,F+.72),(10.0,2.5,F,10.1,3.0,F+.72)],dk)
    for i,x in enumerate((8.0,9.0,10.0)): furn('chair.dining',x,1.95,F,180); furn('chair.dining',x,3.6,F,0)
    for x in(8.1,9.0,9.9): furn('light.pendant-modern',x,2.75,F+1.55,0,.55) ; point(x,2.75,F+1.62,9 if night else 3)
    box('isl',(7.4,5.4,F,10.6,6.4,F+.92),pbr('marble','wall.stone',2.6,tint=(1.1,1.05,1.0),sat=.25,val=1.05,rough=.2,bump=.02),.006); boxes('kit',[(6.6,8.1,F,11.4,8.7,F+.92),(6.6,8.35,F+1.55+1.1,11.4,8.7,3.4)],oakw,.006)
    boxes('oakpanel',[(12.05+i*.27,8.62,F,12.05+i*.27+.262,8.7,3.45) for i in range(4)],oakw,.003); furn('shelf.display-oak',12.65,8.35,F,0,1.0)
    drape(18.2,19.3,.42,F+.02,3.44); drape(6.4,7.3,.42,F+.02,3.44)
    # --- lights
    if night:
        k=1.0
        for x in(8.2,14.2,17.6): area(x,2.6,3.42,2.6,3.2,120*k)
        area(9,6.6,3.42,4,1.6,110*k); area(16,6.9,3.42,4,1.6,70*k); area(4.8,3.6,3.42,1,1.4,55*k); area(4.8,.6,3.5,1.6,1.4,60*k)
        for x in(7.4,9.9,12.4,14.9,17.4,19.9): downlight(x,-1.0,3.53,16*k)
        for y in(2,5,8): downlight(20.5,y,3.53,14*k)
        area(-2.6,1.4,T-.08,3.6,3,95*k); area(2.6,1.6,T-.08,3.6,3.6,85*k); area(8.2,1.6,T-.08,4.4,3.6,130*k); area(0,6.4,T-.08,8,2.4,120*k); area(7,6.4,T-.08,5,2.4,120*k)
        box('led',(x0+.4,y0+.05,U-.42+.0,x1-.4,y0+.07,U-.40),emit('led',KEL[2700],10),0) if 0 else None
        for x in(9,12,15,18): area(x,P[1]+.12,-.4,.5,.25,16,rot=(math.radians(90),0,0),col=(.55,.9,1.0))
        for x in(8,10.5,14.5,17.5): downlight(x,9.35,3.53,14)
        area(3,10,3.4,8,.6,26); area(1,-1.0,3.58,6,.8,34); point(2.1,4,2.4,30)
        for x in(-2.4,-1.0,.5): spot(x,.12,.06,70,2700,62,.9,(math.radians(172),0,0))
        for x,y in((-1.6,-6.4),(-4,11),(24.9,3.6),(12,25.4)): spot(x,y,.15,190,3000,80,.9,(math.pi,0,0))
        for x in(6.6,12.5,22.0): point(x,-9.9,.45,7,2700)
    else:
        for x in(8.2,14.2,17.6): area(x,2.6,3.42,2.6,3.2,40)
        area(9,6.6,3.42,4,1.6,45); area(8.2,1.6,T-.08,4.4,3.6,30); area(2.6,1.6,T-.08,3.6,3.6,30)
def landscape(near=True,cam=None,backdrop=True):
    random.seed(11); lw=lawnmat(); gm=grassmat('gblade',(.06,.088,.022),(.14,.155,.045)); T=tuft('lawnT',gm,46,.13,(.035,.075),.0032,.6)
    HP=[(-3,-2,22.4,9.7),(5.5,-9.6,22.4,.3)]
    drive=pbr('drive','wall.plaster-white',3.0,tint=(.8,.78,.75),sat=.3,val=.75,rough=.8,bump=.2)
    N_=34 if cam and cam[1]>24 else 24   # the rear camera stands on the lawn edge, so the grass runs on behind it
    def fn(x,y):
        d=max(0,max(-14-x,x-34,-26-y,y-N_)); return min(d*.05,1.0)*math.sin(x*.05+1)*math.cos(y*.06)*1.3+ (max(0,d-20)*.045)
    g=ground('far',-150,-120,170,260,-.02,lw,holes=[(-14,-26,34,N_)],res=(90,100),fn=fn)
    g2=ground('near',-14,-26,34,N_,0,lw,holes=[(5.6,-9.5,22.3,9.5),(6.3,9.0,22.3,13.0),(-3,.5,20,9),(-14,1.0,-3,8.2)])
    paving('drive',-14,1.0,-3,8.2,.03,drive,2.4,1.2,.02,.05)
    if near: scatter(g2,T,85,.7,1.35)
    # stepping path to entry
    st=MATS['stone']; boxes('path',[(3.7,-2.0-i*1.05,-.02,5.9-.0,-1.2-i*1.05,.05) if 0 else (3.75,-2.05-i*1.0,-.02,5.45,-1.2-i*1.0,.045) for i in range(18)],st,.008)
    # ornamental grasses + shrubs
    orn=tuft('orn',grassmat('oblade',(.17,.15,.06),(.26,.21,.10)),130,.12,(.5,1.05),.004,1.1,5); 
    lav=tuft('lav',grassmat('lblade',(.09,.12,.07),(.17,.14,.20)),110,.13,(.28,.5),.005,.7,3)
    def bed(x0_,y0_,x1_,y1_,c,d,s=1):
        o=ground('bed',x0_,y0_,x1_,y1_,.012,gravelmat('mulch','#3a3028','#1d1814',40)); scatter(o,c,d,.7*s,1.25*s,seed=random.randint(1,99),tilt=.15)
    bed(5.6,-10.7,14.5,-9.62,orn,3.2); bed(14.5,-10.7,22.4,-9.62,lav,6); bed(22.45,-9.6,23.7,-1,orn,3); bed(-3,-1.2,1.6,.38,lav,5.5); bed(1.6,-1.2,3.3,.38,orn,3); bed(22.45,2,23.6,9,lav,6)
    bed(-3,9.05,6,10.2,lav,6); bed(6.2,13.25,14,14.3,lav,6); bed(18.8,13.25,23.6,14.3,orn,3)
    for x,y,h in((-4.2,-1.6,1.1),(-3.4,-.7,.8),(23.0,0.2,1.2),(23.1,9.6,1.3),(-3.9,9.6,1.3),(3.0,-1.8,.7)): tree('bush_a',x,y,0,h,tint=(.55,.75,.45))
    # specimen trees
    tree('aspen_a',-.8,-5.6,0,7.4,rot=1.1,tint=(.75,.85,.5)); tree('aspen_c',-2.4,-7.2,0,5.2,rot=.3,tint=(.75,.85,.5)); tree('ash_a',30,14,0,9.2,rot=2,tint=(.6,.75,.45)); tree('ash_b',-13,11,0,11,rot=.4,tint=(.55,.7,.42)); tree('oak_b',7,30,0,11.5,rot=1.9,tint=(.5,.62,.38)); tree('oak_a',-3,22,0,10,rot=4,tint=(.5,.62,.38)); tree('ash_a',12,27,0,10,rot=1,tint=(.55,.7,.42)); tree('aspen_b',-10,17,0,12,rot=5,tint=(.65,.75,.45))
    if backdrop:
        r=random.Random(5); kinds=[('oak_b',(.42,.52,.34)),('ash_b',(.45,.58,.36)),('pine_a',(.4,.5,.42)),('oak_a',(.42,.52,.34)),('pine_b',(.4,.5,.42))]
        for i in range(230):
            a=r.uniform(0,math.tau); d=r.uniform(48,125); x,y=9+d*math.cos(a),1+d*math.sin(a)
            if cam and (Vector((x,y))-Vector(cam[:2])).length<30: continue
            t,c=r.choice(kinds); tree(t,x,y,fn(x,y)-.3,r.uniform(9,17),tint=c)
        ridges([(230,42,-8),(430,95,-8)],pbr('hill',color=(.028,.04,.026),rough=1,haze=True,bump=0,vary=.3),6)
def noise_(t):
    from mathutils import noise
    return noise.fractal(Vector((math.cos(t/3)*2.2+t//50,math.sin(t/3)*2.2,t*0+1.3)),.8,2,5)+.35
CAMS=dict(
 front=dict(pos=(26.5,-20.5,1.8),tgt=(8.2,0,1.55),lens=27),
 frontm=dict(pos=(24,-21,1.8),tgt=(11.5,0,2.2),lens=25),
 rear=dict(pos=(29.5,25.5,1.8),tgt=(9.5,7.0,2.3),lens=28),
 side=dict(pos=(41,-1.5,1.8),tgt=(12,1.6,3.7),lens=42),
 aerial=dict(pos=(33,-29,21),tgt=(8.8,-.4,1.0),lens=35,level=False),
 elev=dict(pos=(8.6,-80,3.6),tgt=(8.6,0,3.6),lens=50),
 interior=dict(pos=(18.6,7.6,1.75),tgt=(11.0,-1.6,1.72),lens=20),
 detail=dict(pos=(14.5,-11.2,1.35),tgt=(5.5,2.0,3.7),lens=30))
