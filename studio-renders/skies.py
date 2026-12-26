from kit import *
def dusk(az=160,k=1.0):
    HAZE.update(col=(.115,.115,.185),d=.0045)
    sky([(0,(.62,.27,.13)),(.035,(.50,.25,.17)),(.10,(.25,.185,.22)),(.24,(.085,.105,.19)),(.55,(.024,.041,.10)),(1,(.012,.022,.062))],az=az,glow=((1,.42,.14),1.25,9),
        clouds=dict(cover=.56,scale=.62,stretch=(1,.42),rot=.6,lit=(.95,.36,.20),dark=(.055,.062,.115),amt=.85,amb=.12,h=.11,seed=3.1,soft=.3,fade=.1),strength=k,light=2.6,ground=(.02,.02,.025))
def blue(az=160,k=1.0):
    HAZE.update(col=(.05,.075,.135),d=.006)
    sky([(0,(.16,.17,.24)),(.06,(.105,.14,.235)),(.2,(.05,.088,.185)),(.55,(.018,.04,.105)),(1,(.009,.02,.06))],az=az,glow=((.9,.45,.25),.22,10),
        clouds=dict(cover=.5,scale=.5,stretch=(1,.4),rot=.9,lit=(.17,.17,.25),dark=(.028,.045,.095),amt=.7,amb=.5,h=.12,seed=8.1,soft=.35),strength=k,light=2.6,ground=(.012,.014,.02))
def day(az=-38,el=34,s=8.5,k=1.0,cover=.50,seed=5.5,haze=.0012):
    HAZE.update(col=(.62,.74,.92),d=haze)
    sky(None,az=az,nishita=dict(el=el,gain=.07),glow=None,clouds=dict(cover=cover,scale=.7,stretch=(1,.6),rot=.3,lit=(1.0,.98,.95),dark=(.50,.57,.68),amt=.85,amb=.65,h=.13,seed=seed,soft=.3),strength=k,ground=(.25,.24,.22))
    sun(az,el,s,.6,(1,.93,.84))
def golden(az=200,el=9,s=3.6,k=1.0,cover=.5,seed=2.2):
    HAZE.update(col=(.80,.56,.36),d=.0035)
    sky([(0,(1.0,.62,.34)),(.06,(.86,.60,.42)),(.18,(.50,.50,.55)),(.45,(.23,.33,.50)),(1,(.11,.19,.36))],az=az,glow=((1,.60,.26),1.5,6),
        clouds=dict(cover=cover,scale=.6,stretch=(1,.45),rot=.4,lit=(1.25,.82,.52),dark=(.40,.36,.42),amt=.8,amb=.3,h=.12,seed=seed,soft=.32),strength=k,ground=(.14,.11,.08))
    sun(az,el,s,1.2,(1,.66,.36))
def mist(az=90,k=1.0):
    HAZE.update(col=(.50,.55,.60),d=.013)
    sky([(0,(.50,.55,.60)),(.1,(.52,.57,.63)),(.4,(.50,.57,.66)),(1,(.42,.51,.62))],az=az,glow=((1,.8,.6),.12,4),clouds=dict(cover=.6,scale=.5,lit=(.66,.70,.76),dark=(.44,.49,.56),amt=.5,amb=.6,seed=4),strength=k,ground=(.3,.32,.34))
