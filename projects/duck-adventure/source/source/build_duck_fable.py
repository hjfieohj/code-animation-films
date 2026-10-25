from pathlib import Path
import json, math, html, shutil, subprocess, hashlib, re
import numpy as np
from scipy.signal import find_peaks
from fontTools import subset

P=Path(__file__).resolve().parent
R=P.parent; A=R/'assets'; C=R/'compositions'
A.mkdir(exist_ok=True); C.mkdir(exist_ok=True)
SOURCE=A/'original-vocal.mp3'
# Original vocal track is already bundled.
# GSAP is already bundled.
D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(SOURCE)],text=True))
CUTS=[0,4.45,8.34,12.1,15.27,19.33,23.12,26.75,D]
NAMES=['薪水漂流记','周日飞走了','靠山也搬家','小人蹦出来','我的小积蓄','对象坐船走','抱着梨下班','三千也发光']
CAPS=[(.04,2.19,'〔歌词已移除〕'),(2.26,4.13,'〔歌词已移除〕'),(4.70,5.94,'〔歌词已移除〕'),(6.10,7.88,'〔歌词已移除〕'),(8.52,9.60,'〔歌词已移除〕'),(9.85,11.52,'〔歌词已移除〕'),(12.27,13.34,'〔歌词已移除〕'),(13.64,15.12,'〔歌词已移除〕'),(15.32,17.00,'〔歌词已移除〕'),(17.16,18.88,'〔歌词已移除〕'),(19.59,20.67,'〔歌词已移除〕'),(20.88,22.59,'〔歌词已移除〕'),(23.29,24.35,'〔歌词已移除〕'),(24.54,26.29,'〔歌词已移除〕'),(27.00,28.03,'〔歌词已移除〕'),(28.25,31.17,'〔歌词已移除〕')]
INK='#354b43'; CORAL='#e97758'; TEAL='#368c85'; GOLD='#efb64f'

def path(d,fill,stroke=None,sw=3,**kw):
    return '<path d="'+d+'" fill="'+fill+'"'+(' stroke="'+stroke+'" stroke-width="'+str(sw)+'" stroke-linecap="round" stroke-linejoin="round"' if stroke else '')+''.join(f' {k.replace("_","-")}="{v}"' for k,v in kw.items())+'/>'
def ellipse(x,y,rx,ry,fill,**kw):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}"'+''.join(f' {k.replace("_","-")}="{v}"' for k,v in kw.items())+'/>'
def rect(x,y,w,h,fill,rx=0,**kw):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"'+''.join(f' {k.replace("_","-")}="{v}"' for k,v in kw.items())+'/>'
def group(body,id=None,x=0,y=0,s=1,rot=0,cls=None):
    if id:
        body=f'<g id="{id}" transform="translate(0 0) translate(0 0) rotate(0) scale(1 1) translate(0 0)">{body}</g>'
    return f'<g'+(f' class="{cls}"' if cls else '')+f' transform="translate({x} {y}) scale({s}) rotate({rot})">{body}</g>'
def text(t,x,y,size=38,fill=INK,anchor='middle'):
    return f'<text x="{x}" y="{y}" font-family="Hei,sans-serif" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{html.escape(str(t))}</text>'
def leaf(x,y,s=1,rot=0,color='#5b997b'):
    return group(path('M0 0Q-42-90 2-132Q44-66 0 0',color)+path('M0-5L2-117','none','#e7efc3',2),x=x,y=y,s=s,rot=rot)
def flower(x,y,s=1,col='#ed997c'):
    b=path('M0 6Q-9-26 2-49','none','#5b8a65',3)
    for k in range(5):b+=ellipse(15*math.sin(k*math.tau/5),-48+15*math.cos(k*math.tau/5),11,15,col,transform=f'rotate({-k*72} 0 -48)')
    return group(b+ellipse(0,-48,8,8,'#f4cf76'),x=x,y=y,s=s)
def cloud(x,y,s=1):
    b=path('M-95 17C-160 17-153-41-102-43C-110-101-35-121-6-77C31-129 103-96 94-40C164-34 157 24 103 24Z','#fff4df')
    b+=path('M-102 1C-41 13 27 7 95 6','none','#f4d9ba',4)
    return group(b,x=x,y=y,s=s,cls='cloud')
def tree(x,y,s=1,color='#8ca47c'):
    b=path('M-12 10L-7-190L7-190L15 10','#996b50')
    b+=ellipse(-47,-222,74,104,color)+ellipse(48,-224,71,109,color)+ellipse(0,-298,77,103,color)
    b+=path('M-5-63L-54-211M3-114L52-244','none','#c1c899',5)
    return group(b,x=x,y=y,s=s)
def house(x,y,s=1,color='#eac78e'):
    b=rect(-120,-260,240,260,color,8)+path('M-159-250Q-87-281 0-350Q90-280 159-250L150-233Q48-249 0-278Q-52-246-150-233Z','#5d8380')
    b+=path('M-160-251Q0-221 160-251','none','#375f5d',8)
    b+=rect(-36,-126,72,126,'#9b6950',30)+rect(-94,-210,58,62,'#fff0bd',7)+rect(40,-210,58,62,'#fff0bd',7)
    for xx in [-65,69]:b+=path(f'M{xx}-209V-149M{xx-27}-178H{xx+26}','none','#b68c5a',4)
    b+=path('M-37 0V-85Q0-150 37-85V0','none','#cd9f68',7)
    for k in range(7):b+=path(f'M{-126+k*42}-252l17-34','none','#88a19a',3)
    return group(b,x=x,y=y,s=s)
def coin(x,y,s=1,id=None):
    b=ellipse(0,0,23,25,'#c48730')+ellipse(-3,-4,22,24,'#f6cd6c')+ellipse(-3,-4,15,17,'none',stroke='#dfaa49',stroke_width=2)+rect(-9,-11,12,13,'#b88a43',1)
    return group(b,id,x,y,s)
def pear(x,y,s=1,id=None):
    b=path('M-8-38C-21-55-35-27-33-9C-66 25-40 67 0 64C50 67 65 24 31-10C30-32 18-49 5-38Z','#edc95c','#b08e3d',3)
    b+=path('M0-36Q-6-60 8-66','none','#795947',6)+leaf(5,-43,.22,59,'#73935a')+ellipse(-19,9,7,12,'#fff0b3',opacity='.65')
    return group(b,id,x,y,s)

def actor(id,species='duck',color='#ffe0a0',shirt=TEAL,hat=None,sad=False):
    b=''
    foot=path('M-23-7Q-38 7-22 17L22 17Q37 10 10-1Z','#d99849')
    b+=group(foot,id+'-foot-l',-43,0)+group(foot,id+'-foot-r',43,0)
    body=ellipse(0,-107,93,112,f'url(#{id}-body)')
    body+=path('M-83-136Q0-186 82-136L87-52Q0-8-86-52Z',shirt)
    body+=path('M-67-117Q-52-83-48-54','none','#fff1cb',5,opacity='.32')
    b+=group(body,id+'-body')
    wing=path('M0-12C-38-48-53-17-42 16C-28 49 11 77 23 56C38 32 19 6 0-12Z',color)
    b+=group(wing,id+'-wing-l',-77,-133,1,12)+group(wing,id+'-wing-r',78,-133,1,-30)
    head=''
    if species=='rabbit':
        for side,xx,rr in [('l',-45,-12),('r',43,11)]:
            ear=ellipse(0,-330,27,90,'#ffefd7')+ellipse(0,-336,13,63,'#e9ac9b')
            head+=group(ear,id+'-ear-'+side,xx,0,1,rr)
        col='#ffefd7';head+=ellipse(0,-239,84,86,col)
    elif species=='capy':
        head+=ellipse(-64,-303,28,33,'#a57d56')+ellipse(64,-303,28,33,'#a57d56')
        head+=rect(-92,-309,184,155,'#bd956e',62)+ellipse(0,-200,78,41,'#d3b38b')
    elif species=='cat':
        head+=path('M-72-273L-78-348L-16-297M72-273L78-348L16-297','#f6e1c9',INK,3)
        head+=path('M-64-294L-67-328L-39-304M64-294L67-328L39-304','#e8b0a5')+ellipse(0,-241,87,84,'#f6e1c9')
    else:
        head+=ellipse(0,-243,87,89,f'url(#{id}-head)')+path('M-21-323Q-35-353-10-343Q0-372 15-344Q48-349 31-322',color)
    eye=''
    if sad:
        eye+=path('M-42-256Q-27-266-12-255M12-255Q26-267 42-257','none',INK,5)
        eye+=ellipse(-27,-243,6,9,INK)+ellipse(27,-243,6,9,INK)
    else:
        eye+=ellipse(-28,-251,9,13,INK)+ellipse(29,-251,9,13,INK)+ellipse(-31,-255,3.5,4.5,'#fff6d9')+ellipse(26,-255,3.5,4.5,'#fff6d9')
    head+=group(eye,id+'-eyes')
    head+=ellipse(-57,-221,21,11,'#e99a85',opacity='.72')+ellipse(58,-221,21,11,'#e99a85',opacity='.72')
    if species=='duck':
        head+=ellipse(5,-207,47,22,'#e9a34e')+ellipse(3,-214,48,18,'#f5b75e')+path('M-30-204Q6-190 38-205','none','#9c633e',3)
    else:
        head+=ellipse(0,-226,8,6,'#8a6652')+path('M0-220Q-8-207-17-215M0-220Q8-207 17-215','none','#8a6652',3)
    if hat=='hero':head+=path('M-61-311Q-22-363 41-329L44-305Q-9-323-61-311','#d66a50')+ellipse(34,-312,48,13,'#b85441')
    elif hat=='straw':head+=path('M-118-306L0-384L119-306Q0-281-118-306','#d8b979','#a78b52',3)+path('M-84-309L0-367L85-309','none','#efe0b4',4)
    elif hat=='old':head+=path('M-52-188Q0-164 51-189L35-130L0-92L-34-129Z','#f7e3c1')
    elif hat=='crown':head+=path('M-62-312L-71-351L-29-332L0-369L29-332L69-352L62-310Z','#dba751',INK,3)
    b+=group(head,id+'-head')
    b+=path('M-67-169Q0-140 68-170L62-149Q0-122-63-149Z',shirt)+path('M44-158L86-124L68-72L39-148',shirt)
    defs=f'<defs><radialGradient id="{id}-head" cx=".3" cy=".2" r=".9"><stop stop-color="#fff1ba"/><stop offset="1" stop-color="{color}"/></radialGradient><linearGradient id="{id}-body" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{color}"/><stop offset="1" stop-color="#e2bc7d"/></linearGradient></defs>'
    return defs+b

def actor_at(id,x,y,s=1,species='duck',shirt=TEAL,hat=None,sad=False):
    shadow=ellipse(0,17,98,21,'#496a53',opacity='.15')
    rig=group(actor(id,species,shirt=shirt,hat=hat,sad=sad),id+'-bob')
    return group(group(shadow+rig,id+'-move'),x=x,y=y,s=s)

def base(i,night=False):
    sid=f's{i}'; sky='#f8d4b7' if not night else '#4c7172'
    defs=f'<defs><linearGradient id="{sid}-sky" x2="0" y2="1"><stop stop-color="{sky}"/><stop offset="1" stop-color="'+('#fff0cc' if not night else '#a5aaa0')+f'"/></linearGradient><linearGradient id="{sid}-water" x2="0" y2="1"><stop stop-color="#81b9af"/><stop offset="1" stop-color="#397f80"/></linearGradient></defs>'
    b=defs+rect(0,0,1080,1920,f'url(#{sid}-sky)')
    sx,sy,ss={2:(180,650,.75),5:(190,650,.7)}.get(i,(785,580,1))
    if i!=1:b+=ellipse(sx,sy,163*ss,163*ss,'#efab6a',opacity='.78')+ellipse(sx,sy,138*ss,138*ss,'#f8c87e')
    b+=group(cloud(150,400,.95)+cloud(825,300,.8)+cloud(1020,780,.65),f'{sid}-clouds')
    b+=group(path('M-200 1120Q70 498 320 1050Q490 548 738 1100Q983 711 1260 1125L1260 1600H-200Z','#afbe9e')+path('M-200 1230Q90 855 380 1170Q704 835 1170 1200L1180 1600H-200Z','#8fa68b'),f'{sid}-far')
    b+=path('M-120 1360Q302 1150 660 1333Q981 1190 1190 1350L1200 1940H-100Z','#e5cf9d')
    b+=house(146,1204,.48)+house(910,1184,.48,'#f1d3aa')
    for xx,yy,ss in [(30,1250,.82),(1040,1280,.9),(925,1360,.55),(199,1245,.43)]:b+=tree(xx,yy,ss)
    for k in range(7):
        x=160+k*125;y=700+(k%3)*52
        b+=path(f'M{x-16} {y}q16-18 32 0q16-19 32-2','none','#839181',4,opacity='.6')
    return b

def ground_flowers(seed=0):
    b=''
    for k in range(32):
        xx=(k*179+seed*73)%1180-50;yy=1610+(k*79)%350
        b+=flower(xx,yy,.5+(k%4)*.17,['#ed997c','#f5d88e','#f6edd3'][k%3])
    b+=leaf(33,1900,1.4,-39)+leaf(1048,1842,1.55,31)+leaf(-5,1848,1.15,19)+leaf(1110,1920,1.6,-24)
    return b

def river(i,y=1250):
    b=path(f'M-70 {y}Q285 {y-110} 540 {y+20}T1150 {y}L1150 1950H-70Z',f'url(#s{i}-water)')
    for k in range(38):
        xx=(k*193)%1200-80;yy=y+65+(k*53)%580
        b+=path(f'M{xx} {yy}q31-13 61 0t62-1','none','#d4e6cc',3,opacity='.53')
    return b

def boat(body,id,x,y,s=1):
    hull=path('M-255-36Q0 6 255-36L190 62Q0 122-185 62Z','#cf9965',INK,4)+path('M-232-20Q0 29 232-20','none','#f6d69c',10)
    return group(body+hull,id,x,y,s)

def scene(i):
    pre=f's{i}';b=base(i,night=i==4);js=[];states={}
    def motion(sel,vars):
        v=vars.copy()
        if not any(k in v for k in ['x','y','rotation','scale','scaleX','scaleY']):
            v.pop('svgOrigin',None);return v
        st=states.setdefault(sel,dict(x=0,y=0,r=0,sx=1,sy=1,ox=0,oy=0))
        for k,key in [('x','x'),('y','y'),('rotation','r'),('scaleX','sx'),('scaleY','sy')]:
            if k in v:st[key]=v.pop(k)
        if 'scale' in v:st['sx']=st['sy']=v.pop('scale')
        if 'svgOrigin' in v:st['ox'],st['oy']=map(float,v.pop('svgOrigin').split())
        tr=f'translate({st["x"]} {st["y"]}) translate({st["ox"]} {st["oy"]}) rotate({st["r"]}) scale({st["sx"]} {st["sy"]}) translate({-st["ox"]} {-st["oy"]})'
        v['attr']={'transform':tr};return v
    def tween(sel,vars,start,dur,ease='power2.inOut'):
        v=dict(motion(sel,vars),duration=dur,ease=ease);js.append(f'tl.to("#{sel}",{json.dumps(v,separators=(",",":"))},{start:.4f});')
    def frm(sel,vars,to,start,dur,ease='power2.out'):
        f=motion(sel,vars);v=dict(motion(sel,to),duration=dur,ease=ease,immediateRender=False);js.append(f'tl.fromTo("#{sel}",{json.dumps(f,separators=(",",":"))},{json.dumps(v,separators=(",",":"))},{start:.4f});')
    dur=CUTS[i+1]-CUTS[i]
    def bounce(id,start=0,end=None,amp=17):
        end=dur-.15 if end is None else end
        for t in np.arange(start,max(start,end-.2),.48):
            dd=min(.20,end-t)
            if dd>0:
                tween(id+'-bob',{'y':-amp,'scaleY':1.045,'svgOrigin':'0 -100'},float(t),dd,'sine.out')
                if t+dd<end:tween(id+'-bob',{'y':0,'scaleY':1,'svgOrigin':'0 -100'},float(t+dd),min(.20,end-t-dd),'sine.in')
        for part,sgn in [('wing-l',1),('wing-r',-1)]:
            frm(id+'-'+part,{'rotation':-sgn*11,'svgOrigin':'0 0'},{'rotation':sgn*20,'svgOrigin':'0 0','repeat':max(0,int((end-start)/.24)-1),'yoyo':True},start,.24,'sine.inOut')
    def walk(id,start,end,dx):
        tween(id+'-move',{'x':dx},start,end-start,'none');bounce(id,start,end,19)
        for part,sgn in [('foot-l',1),('foot-r',-1)]:
            frm(id+'-'+part,{'rotation':-sgn*23,'svgOrigin':'0 0'},{'rotation':sgn*23,'svgOrigin':'0 0','repeat':max(0,int((end-start)/.22)-1),'yoyo':True},start,.22,'sine.inOut')
    if i==0:
        b+=river(i,1270)
        b+=path('M-100 1550Q178 1410 425 1490L468 1940H-100Z','#dccc9c')
        for k in range(5):b+=group(path('M-80-10L80-10L45 35H-45Z','#a77e56')+rect(-14,-140,28,127,'#a77e56',8),x=680+k*28,y=1430-k*10,s=.8)
        b+=actor_at('yu',854,1330,.80,'capy',hat='straw')
        b+=group(path('M0 0L-30 168L46 178L35 129L5 125L21 0Z','#8a7255')+path('M-33 168L46 178L33 215L-20 211Z','#627d73'),id='spade',x=938,y=1200)
        b+=actor_at('hero',297,1535,1.28,hat='hero')
        salary=rect(-92,-57,184,112,'#f8e4b0',10)+path('M-88-51L0 8L88-51','none','#c7a76e',5)
        b+=group(salary,'envelope',560,1330,.85,rot=12)
        for k in range(8):b+=coin(550+(k%3)*65,1370+(k//3)*80,.78,f'c{k}')
        b+=group(path('M-74 10Q0-45 74 10Q0 70-74 10Z','#84ad76')+path('M0 11L60 12','none','#d8e6ae',3),id='lily',x=580,y=1590)
        tween('envelope',{'x':310,'y':120,'rotation':30,'svgOrigin':'0 0'},.6,2.9)
        for k in range(8):tween(f'c{k}',{'x':270+(k%3)*30,'y':85+(k%2)*40,'rotation':150,'svgOrigin':'0 0'},.95+k*.13,2.0,'power1.inOut')
        walk('hero',.25,2.55,150);tween('hero-head',{'rotation':-13,'svgOrigin':'0 -230'},2.6,.35)
        tween('spade',{'rotation':-24,'svgOrigin':'0 0','repeat':3,'yoyo':True},.2,.43)
        js.append('tl.fromTo(".camera",{scale:1.13,x:-50,y:-130},{scale:1.02,x:-10,y:-25,duration:4.1,ease:"power2.out"},0);')
    elif i==1:
        b+=path('M-90 1520Q510 1190 1190 1490L1190 1930H-80Z','#b5bd86')
        for k in range(3):
            sun=ellipse(0,0,80,80,'#f8c268')+ellipse(-24,-4,5,8,INK)+ellipse(24,-4,5,8,INK)+path('M-15 22Q0 35 17 21','none',INK,4)+text('周日' if k==1 else '日',0,118,24,INK)
            b+=group(sun,f'sun{k}',220+k*310,780-(k%2)*190)
        b+=actor_at('archer',835,1460,1.08,'rabbit',shirt='#c78968')
        bow=path('M0-150Q-130 0 0 150','none','#986c47',14)+path('M0-150L-34 0L0 150','none','#eee0b7',3)
        b+=group(bow,id='bow',x=701,y=1150,s=.8)
        arrow=path('M0 0H170','none','#b5814c',7)+path('M170 0L145-13L145 13Z','#627d76')
        b+=group(arrow,id='arrow',x=667,y=1149,s=.8,rot=-104)
        picnic=path('M-180 0L120-40L220 92L-100 140Z','#e4a68c')
        for k in range(5):picnic+=path(f'M{-145+k*60} 0l90 113','none','#f6d6b4',8)
        b+=group(picnic,x=390,y=1490)+pear(423,1510,.53)
        b+=actor_at('hero',365,1505,1.25,hat='hero')
        b+=group(rect(-65,-75,130,150,'#fff0c7',9)+rect(-65,-75,130,36,CORAL,9)+text('日',0,25,70,'#9f4a35'),id='weekend',x=405,y=1140,s=.9)
        bounce('hero',0,1.5,12);tween('arrow',{'x':690,'y':0},.9,.34,'power3.in')
        tween('sun1',{'scale':.05,'opacity':0,'svgOrigin':'0 0'},1.26,.2,'back.in(1.6)')
        tween('weekend',{'y':-550,'x':160,'rotation':35,'svgOrigin':'0 0'},1.7,1.9,'power2.in')
        tween('hero-head',{'rotation':-18,'svgOrigin':'0 -235'},1.8,.5)
        for k in range(12):
            b+=group(ellipse(0,0,7,17,['#f4ce77','#f4a273','#fff0c2'][k%3]),id=f'spark{k}',x=530,y=590)
            frm(f'spark{k}',{'opacity':0,'scale':.1},{'opacity':1,'scale':1,'x':math.cos(k)*175,'y':math.sin(k)*175,'rotation':k*45,'svgOrigin':'0 0'},1.26,.6)
            tween(f'spark{k}',{'opacity':0},2,.45)
        js.append('tl.to(".camera",{scale:1.07,x:-40,y:-40,duration:3.8,ease:"power1.inOut"},0);')
    elif i==2:
        b+=path('M-80 1530Q545 1370 1160 1520L1160 1920H-80Z','#b6b988')
        mtn=path('M-260 0Q-220-245-82-440Q-34-541 35-488Q230-258 270 0Z','#85a58e',INK,3)+path('M-82-440L-115-212L-31-265L-5-83M35-488L60-304L127-229L109-74','none','#b0c1a0',8)
        mtn+=rect(-285,-12,570,35,'#bd9166',9)+ellipse(-185,37,35,35,'#657b6a')+ellipse(185,37,35,35,'#657b6a')
        b+=group(mtn,'mountain',622,1390)
        b+=actor_at('hero',600,1490,1.24,hat='hero')+actor_at('old',790,1475,.9,'capy',shirt='#aa9166',hat='old')
        b+=group(path('M0 0H130','none','#9c7958',12),id='handle',x=805,y=1344)
        tween('mountain',{'x':440},.7,2.25,'power2.inOut');tween('handle',{'x':310},.7,2.25);walk('old',.7,3.2,170)
        tween('hero-move',{'rotation':-8,'svgOrigin':'0 0'},0,.5)
        tween('hero-move',{'rotation':-55,'y':52,'x':-60,'svgOrigin':'0 0'},1.15,.50,'back.in(1.5)')
        tween('hero-move',{'rotation':0,'y':0,'x':-20,'svgOrigin':'0 0'},1.90,.75,'back.out(1.5)')
        tween('hero-wing-r',{'rotation':-65,'svgOrigin':'0 0'},1.20,.35)
        b+=group(flower(0,0,1.5),id='fallflower',x=340,y=1510)
        frm('fallflower',{'rotation':-40,'svgOrigin':'0 0'},{'rotation':15,'svgOrigin':'0 0'},1.45,.7,'elastic.out(1,.35)')
        js.append('tl.to(".camera",{scale:1.08,x:-35,y:-95,duration:3.6,ease:"power1.inOut"},0);')
    elif i==3:
        b=rect(0,0,1080,1920,'#f1c7bc')
        b+=ellipse(614,842,330,330,'#f6d9a4',opacity='.8')+ellipse(614,842,277,277,'#f4c3aa')
        for k in range(6):b+=cloud(70+k*225,740+(k%3)*147,.9)
        b+=cloud(170,310,1.2)+cloud(880,394,1.1)
        b+=path('M-70 1210Q300 1020 540 1150T1150 1160L1150 1680H-70Z','#d5b3ac')
        b+=house(924,1205,.65,'#efd0b7')
        for k in range(9):b+=group(leaf(0,0,.5,k*40,'#e8a5a1'),x=540,y=1340,s=1.2)
        b+=path('M-80 1490Q540 1280 1170 1460L1170 1940H-80Z','#dbbb97')
        b+=ellipse(580,1460,360,85,'#bfa48b')
        for k in range(5):b+=ellipse(560+(k-2)*65,1445-(k%2)*15,55,30,'#dcae87')
        b+=actor_at('nuwa',800,1340,1.13,'cat',shirt='#dc9885',hat='crown')+actor_at('hero',270,1530,1.16,hat='hero')
        b+=group(ellipse(0,0,58,43,'#c99b76'),id='clay',x=663,y=1250)
        tween('nuwa-wing-l',{'rotation':-48,'svgOrigin':'0 0','repeat':3,'yoyo':True},.1,.3)
        for k in range(5):
            id=f'mini{k}';b+=actor_at(id,442+k*92,1450-(k%2)*45,.34,'duck',shirt=['#ce9871','#7f9e8a','#e9bb6b'][k%3])
            frm(id+'-move',{'scale':.03,'y':-20,'svgOrigin':'0 0'},{'scale':1,'y':-115-(k%2)*40,'svgOrigin':'0 0'},.35+k*.24,.42,'back.out(2.4)')
            tween(id+'-move',{'y':0,'x':-70+k*25,'rotation':(k-2)*9,'svgOrigin':'0 0'},1.05+k*.19,.75,'bounce.out')
            bounce(id,2.05,min(dur-.1,3.05),12)
        tween('clay',{'scale':.3,'opacity':0,'svgOrigin':'0 0'},.4,.5)
        tween('hero-head',{'rotation':-12,'svgOrigin':'0 -230'},.5,.6);bounce('hero',1.8,dur-.1,13)
        js.append('tl.fromTo(".camera",{scale:1.12,x:-75,y:-100},{scale:1.01,x:-4,y:-12,duration:3,ease:"power2.out"},0);')
    elif i==4:
        b=rect(0,0,1080,1920,'#7b8980')+rect(0,1530,1080,390,'#c4aa86')
        b+=rect(60,415,365,620,'#55716d',125)+rect(91,448,303,553,'#314f58',105)+ellipse(253,610,83,83,'#f0df9e')
        for k in range(16):b+=ellipse(120+(k*73)%245,480+(k*47)%460,2.7,2.7,'#dbe4c8')
        b+=path('M243 447V1000M91 784H394','none','#5c7770',17)
        b+=rect(688,542,330,416,'#6c796d',13)
        for k in range(14):
            xx=710+(k%7)*40;yy=700+(k//7)*200
            b+=rect(xx,yy-116-(k%3)*14,27,116+(k%3)*14,['#cfaa83','#e2c68e','#a3b4a0','#d1a499'][k%4],4)
        b+=path('M698 746H1009M698 944H1009','none','#b6aa89',12)
        b+=path('M560 0V385','none','#6a7162',8)+path('M431 438Q560 313 691 438L671 464H449Z','#d6b47e')+ellipse(560,450,93,15,'#f0dab0')
        b+=ellipse(470,1550,390,105,'#b58f75')+ellipse(470,1550,345,77,'#c9a38a')
        for k in range(9):b+=path(f'M0 {1555+k*49}H1080','none','#ad9272',3)
        for k in range(7):b+=path(f'M{180+k*140} 1530L{(k-3)*370+540} 1920','none','#ad9272',3)
        b+=rect(662,913,34,657,'#6d7366')+path('M660 1030L552 1103L659 1212L758 1124Z','#d4c89a')
        b+=group(path('M0 0L-475 265L-365 420L0 100Z','#f9df92',opacity='.36'),id='light',x=660,y=1110)
        b+=actor_at('reader',833,1487,.8,'capy',shirt='#758e77')
        b+=group(path('M-80-45Q-20-70 0-35Q33-72 90-41V54Q34 29 0 55Q-28 26-80 54Z','#eeddb3',INK,3)+path('M0-35V55','none','#9e8d6b',3),id='book',x=815,y=1340,s=.7)
        b+=actor_at('hero',290,1555,1.25,hat='hero',sad=True)
        jar=path('M-80-75L80-75L91 66Q0 112-91 66Z','#d8c697','#a78e66',4)+rect(-82,-95,164,27,'#a78e66',9)
        b+=group(jar,id='jar',x=488,y=1456,s=.87)
        for k in range(8):
            b+=coin(453+(k%3)*31,1467-(k//3)*24,.52,f'savings{k}')
            tween(f'savings{k}',{'x':(660-(453+(k%3)*31))/.52,'y':(1120-(1467-(k//3)*24))/.52,'scale':.08,'opacity':0,'svgOrigin':'0 0'},.55+k*.18,1.35,'power2.in')
        tween('light',{'opacity':.6},.4,.7);tween('hero-head',{'rotation':12,'y':18,'svgOrigin':'0 -230'},2.0,.65)
        b+=group(path('M0 0Q-14 18 0 27Q14 18 0 0','#a7d6cf'),id='tear',x=248,y=1250)
        frm('tear',{'opacity':0},{'opacity':.8,'y':56},2.3,.6)
        b+=group(flower(0,0,.8),id='giftflower',x=560,y=1510)
        frm('giftflower',{'y':40,'scale':.1,'svgOrigin':'0 0'},{'y':-10,'scale':1,'svgOrigin':'0 0'},2.8,.5,'back.out(2)')
        js.append('tl.to(".camera",{scale:1.16,x:-45,y:-210,duration:2.5,ease:"power2.inOut"},0);tl.to(".camera",{scale:1.08,x:-30,y:-90,duration:.9,ease:"power2.out"},2.8);')
    elif i==5:
        b+=river(i,1150)+path('M-100 1520Q159 1390 385 1490L380 1940H-100Z','#d0c397')
        bridge=path('M-80 0Q520-250 1180 0L1180 80Q520-150-80 80Z','#cfb48a')
        for k in range(6):bridge+=path(f'M{30+k*190} 0Q{95+k*190}-110 {160+k*190} 0V90H{30+k*190}Z','#82a39b')
        bridge+=path('M-80-25Q520-270 1180-25','none','#ae9675',13)
        b+=group(bridge,x=0,y=1120,s=1)
        elephant=ellipse(0,-187,150,119,'#a5b3aa')+ellipse(102,-217,90,99,'#abbcb1')+ellipse(55,-200,56,80,'#c3c8b8')
        elephant+=path('M162-220Q234-135 156-105Q113-111 135-147Q163-126 169-155L130-208Z','#a5b3aa',INK,3)
        elephant+=ellipse(133,-237,7,10,INK)+ellipse(130,-240,2,3,'#fff3d8')+ellipse(154,-218,18,9,'#d3a89b')
        elephant+=rect(-102,-115,45,93,'#8fa59b',15)+rect(12,-115,45,93,'#8fa59b',15)
        inside=group(elephant,id='elephant',x=12,y=-7,s=.9)+actor_at('crush',-145,-10,.58,'rabbit',shirt='#d69a93')+actor_at('cao',183,-9,.46,'duck',shirt='#90a083')
        b+=boat(inside,'elephantboat',726,1460,.8)
        b+=actor_at('hero',259,1510,1.18,hat='hero')
        b+=group(path('M-9 2C-42-23-53 16 0 45C53 16 43-23 9 2Q0 10-9 2','#e99585'),id='heart',x=434,y=1225,s=.7)
        tween('elephantboat',{'x':210,'y':-34,'rotation':-5,'svgOrigin':'0 0'},.7,2.6,'power1.inOut')
        tween('elephant',{'rotation':4,'svgOrigin':'0 0','repeat':3,'yoyo':True},.2,.4,'sine.inOut')
        tween('hero-wing-r',{'rotation':-78,'svgOrigin':'0 0','repeat':4,'yoyo':True},.4,.25,'sine.inOut')
        tween('crush-wing-l',{'rotation':-70,'svgOrigin':'0 0','repeat':4,'yoyo':True},.6,.25,'sine.inOut')
        tween('heart',{'y':-180,'x':180,'opacity':0,'rotation':20,'svgOrigin':'0 0'},1.0,1.9)
        js.append('tl.to(".camera",{scale:1.045,x:-18,y:-25,duration:3.6,ease:"power1.inOut"},0);')
    elif i==6:
        b=rect(0,0,1080,1920,'#f5dfbd')+rect(0,780,1080,800,'#d8bd98')
        for k in range(4):b+=house(55+k*340,1370,1.05,['#d7b291','#d8c39d'][k%2])
        b+=path('M-100 250H1180L1125 760Q1065 811 1005 760Q945 811 885 760Q825 811 765 760Q705 811 645 760Q585 811 525 760Q465 811 405 760Q345 811 285 760Q225 811 165 760Q105 811 45 760Q-15 811-75 760Z','#db9b7c')
        for k in range(10):b+=path(f'M{-80+k*126} 250h62l-10 513q-31 36-62 0Z','#f4d9ad')
        b+=path('M0 250H1080','none','#8c7257',15)
        b+=group(leaf(0,0,.9,22),x=1030,y=1310)+group(leaf(0,0,.8,-30),x=1020,y=1320)
        b+=path('M-90 1490Q480 1310 1190 1490L1190 1940H-90Z','#ddc29a')
        stall=rect(-230,-200,460,215,'#b98c62',12)+path('M-255-316H255L231-200H-230Z','#e19d79')
        for k in range(6):stall+=path(f'M{-252+k*85}-316h43l-5 116h-43Z','#f8ddb0')
        stall+=path('M-240-200H240','none','#845f49',8)
        for row in range(3):
            for k in range(4-row):stall+=pear(-145+row*42+k*88,-160-row*77,.66)
        b+=group(stall,'stall',716,1432)
        b+=actor_at('kong',770,1455,.75,'rabbit',shirt='#a77f6b')+actor_at('hero',292,1518,1.2,hat='hero')
        b+=pear(476,1275,1.2,'bigpear')
        b+=group(rect(-54,-37,108,83,'#f5e6be',9)+path('M0-85V-37','none',TEAL,12)+text('上班',0,13,24,INK),id='badge',x=290,y=1350)
        tween('bigpear',{'x':-155,'y':40,'rotation':-18,'svgOrigin':'0 0'},.2,.8,'back.out(1.8)')
        tween('badge',{'x':310,'y':-200,'rotation':135,'opacity':0,'svgOrigin':'0 0'},1.3,1.1,'power2.in')
        walk('hero',1.6,3.0,160);tween('bigpear',{'x':5,'y':27,'rotation':0,'svgOrigin':'0 0'},1.6,1.4,'none')
        tween('hero-head',{'rotation':-8,'svgOrigin':'0 -230'},1.4,.3)
        bounce('kong',.1,1.4,12)
        js.append('tl.fromTo(".camera",{scale:1.07,x:-32,y:-65},{scale:1.01,x:-4,y:-10,duration:3.4,ease:"power2.out"},0);')
    else:
        b+=river(i,1410)+path('M-100 1510Q480 1350 1200 1520L1200 1940H-100Z','#d9c69b')
        for k in range(3):
            wheels=ellipse(-83,12,23,23,'#798b71')+ellipse(83,12,23,23,'#798b71')
            b+=group(house(0,0,1,['#e0ac88','#e6c593','#e8bca4'][k])+wheels,id=f'movinghouse{k}',x=192+k*344,y=1270-(k%2)*70,s=.69)
            frm(f'movinghouse{k}',{'y':60,'rotation':-3,'svgOrigin':'0 0'},{'y':-10,'rotation':3,'svgOrigin':'0 0'},k*.45,.55,'back.out(1.7)')
            tween(f'movinghouse{k}',{'x':(k-1)*60,'y':0,'rotation':0,'svgOrigin':'0 0'},1.6+k*.18,.7,'bounce.out')
        b+=actor_at('hero',545,1540,1.25,hat='hero')+actor_at('friend',230,1507,.92,'capy',shirt='#bd8b69')+actor_at('bunny',850,1507,.92,'rabbit',shirt='#d89b8a')
        b+=group(rect(-158,-61,316,121,'#f6dfac',25)+text('¥ 3000',0,20,65,INK),id='salaryfinal',x=550,y=1010)
        b+=group(flower(0,0,1.2),id='finalflower',x=563,y=1305)
        for id in ['hero','friend','bunny']:bounce(id,.3,dur-.05,21)
        frm('salaryfinal',{'scale':.45,'y':-55,'opacity':0,'svgOrigin':'0 0'},{'scale':1,'y':0,'opacity':1,'svgOrigin':'0 0'},1.55,.6,'back.out(2.1)')
        tween('hero-head',{'rotation':-7,'svgOrigin':'0 -230','repeat':5,'yoyo':True},1.1,.35)
        for k in range(20):
            b+=group(leaf(0,0,.16,k*47,['#eab26c','#d8846c','#7eaa85'][k%3]),id=f'petal{k}',x=(k*173)%1100,y=440+(k*71)%800)
            tween(f'petal{k}',{'y':450,'x':(k%3-1)*110,'rotation':130+(k%3)*50,'svgOrigin':'0 0'},.1+(k%4)*.2,dur-1,'none')
        js.append('tl.fromTo(".camera",{scale:1.17,x:-80,y:-200},{scale:1.0,x:0,y:0,duration:5.3,ease:"power2.out"},0);')
    if i!=4:b+=group(ground_flowers(i),f'{pre}-foreground')
    else:b+=group(rect(-37,-8,74,80,'#a78163',9)+leaf(0,0,.7,-28)+leaf(0,0,.8,19),x=75,y=1640)
    if i not in [3,4,6]:
        tween(f'{pre}-clouds',{'x':-38},0,dur-.01,'none')
        tween(f'{pre}-far',{'x':-12},0,dur-.01,'none')
    for t in [.65,2.25]:
        if t+.18<dur:
            tween('hero-eyes',{'scaleY':.08,'svgOrigin':'0 -251'},t,.07)
            tween('hero-eyes',{'scaleY':1,'svgOrigin':'0 -251'},t+.07,.11)
    # Phrase changes motivate reframing: first establish the fable, then show
    # the duck's reaction. Clamp the camera so no move can reveal a blank edge.
    js=[s for s in js if '".camera"' not in s]
    cameras=[
      [(0,1.10,540,960,0),(1.85,1.45,520,1340,.7)],
      [(0,1.02,540,960,0),(.55,1.30,700,1140,.5),(1.90,1.65,400,1350,.65)],
      [(0,1.02,540,960,0),(.7,1.26,560,1300,.55),(2.55,1.10,560,1120,.55)],
      [(0,1.55,730,1240,0),(1.35,1.08,550,1100,.8)],
      [(0,1.18,540,1100,0),(1.2,1.65,380,1320,.7),(2.85,1.20,540,1150,.65)],
      [(0,1.02,540,960,0),(.65,1.40,750,1280,.6),(2.25,1.60,300,1320,.65)],
      [(0,1.50,550,1290,0),(1.6,1.07,540,1040,.7)],
      [(0,1.08,540,1050,0),(1.48,1.46,550,1280,.62),(3.85,1.0,540,960,.85)]
    ][i]
    for t,s,cx,cy,dd in cameras:
        x=max(1080*(1-s),min(0,540-cx*s));y=max(1920*(1-s),min(0,960-cy*s))
        v=dict(scale=s,x=round(x,3),y=round(y,3))
        if dd==0:js.append('tl.set(".camera",'+json.dumps(v)+',0);')
        else:
            v.update(duration=dd,ease='power2.inOut');js.append('tl.to(".camera",'+json.dumps(v)+f',{t});')
    # The scene itself is a framework-owned clip; only the inner camera animates.
    # Keep every rig and gradient unique after the compiler mounts all scenes.
    for old in sorted(set(re.findall(r'\bid="([^"]+)"',b)),key=len,reverse=True):
        new=f'{pre}__{old}';b=b.replace(f'id="{old}"',f'id="{new}"').replace(f'url(#{old})',f'url(#{new})')
        js=[s.replace(f'"#{old}"',f'"#{new}"') for s in js]
    js=[s.replace('".camera"',f'"#{pre}-camera"') for s in js]
    body=f'<div class="camera" id="{pre}-camera"><svg viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">{b}</svg></div>'
    css='html,body{margin:0;width:100%;height:100%;overflow:hidden}#root{position:relative;width:100%;height:100%;overflow:hidden}.camera{position:absolute;inset:0;transform-origin:0 0}svg{display:block}'
    page=f'<!doctype html><html><body><template><div id="root" data-composition-id="{pre}" data-width="1080" data-height="1920" data-duration="{dur:.9f}">{body}</div><style>{css}</style><script>(()=>{{const tl=gsap.timeline({{paused:true}});'+''.join(js)+f'window.__timelines["{pre}"]=tl;}})();</script></template></body></html>'
    (C/f'{pre}.html').write_text(page,encoding='utf-8')
    return {'id':pre,'name':NAMES[i],'start':CUTS[i],'end':CUTS[i+1],'duration':dur,'motion_tweens':len(js)}

scenes=[scene(i) for i in range(8)]
styles='''@font-face{font-family:Hei;src:url('assets/hei.ttf')}@font-face{font-family:Song;src:url('assets/song.ttf')}*{box-sizing:border-box}html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#eed4b0}#root{position:relative;width:100%;height:100%;overflow:hidden}.clip{position:absolute;inset:0;width:100%;height:100%;overflow:hidden}.caption{position:absolute;left:60px;right:60px;bottom:164px;display:flex;justify-content:center;text-align:center;font:44px/1.4 Hei,sans-serif;color:#fff2d0;opacity:0}.caption span{display:inline-block;padding:17px 34px;background:#354b43;border-radius:16px;white-space:nowrap}.opening{position:absolute;left:76px;top:300px;right:76px;color:#465b4d;opacity:0}.opening .small{font:26px Hei,sans-serif;letter-spacing:8px;margin-bottom:20px}.opening .big{font:78px/1.24 Song,serif;letter-spacing:3px}.end-note{position:absolute;left:76px;right:76px;top:324px;text-align:center;font:58px Song,serif;color:#465b4d;opacity:0}'''
slots=''.join(f'<div id="slot-{i}" class="clip" data-composition-id="{s["id"]}" data-start="{s["start"]:.9f}" data-duration="{s["duration"]:.9f}" data-track-index="{i}" data-composition-src="compositions/{s["id"]}.html"></div>' for i,s in enumerate(scenes))
caphtml=''.join(f'<div class="caption" id="cap-{i}"><span>{html.escape(t)}</span></div>' for i,(a,b,t) in enumerate(CAPS))
capjs=''.join(f'tl.set("#cap-{i}",{{opacity:1}},{a});tl.set("#cap-{i}",{{opacity:0}},{b});' for i,(a,b,t) in enumerate(CAPS))
overlay=f'<div id="overlay" class="clip" data-composition-id="subtitles" data-start="0" data-duration="{D:.9f}" data-track-index="10" data-composition-src="compositions/subtitles.html"></div>'
subbody=f'<div id="root" data-composition-id="subtitles" data-width="1080" data-height="1920" data-duration="{D:.9f}">{caphtml}<div class="opening"><div class="small">一只小鸭的古代奇遇</div><div class="big">三千块，<br>也要蹦蹦跳跳。</div></div><div class="end-note">钱包有点轻，<br>日子还在晃呀晃。</div></div>'
subjs=f'const tl=gsap.timeline({{paused:true}});{capjs}tl.fromTo(".opening",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.45,ease:"power2.out"}},.08);tl.to(".opening",{{opacity:0,y:-15,duration:.4}},3.45);tl.to(".end-note",{{opacity:1,duration:.5}},30.9);window.__timelines["subtitles"]=tl;'
(C/'subtitles.html').write_text(f'<!doctype html><html><body><template>{subbody}<script>{subjs}</script></template></body></html>',encoding='utf-8')
audio=f'<audio id="original-song" data-start="0" data-duration="{D:.9f}" data-track-index="20" src="assets/original-vocal.mp3"></audio>'
doc=f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>小鸭的三千块奇遇</title><script src="assets/gsap.min.js"></script><style>{styles}</style></head><body><div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-duration="{D:.9f}">{slots}{overlay}{audio}</div><script>const tl=gsap.timeline({{paused:true}});window.__timelines["main"]=tl;</script></body></html>'
(R/'index.html').write_text(doc,encoding='utf-8')

chars=''.join(t for _,_,t in CAPS)+''.join(NAMES)+'一只小鸭的古代奇遇三千块也要蹦蹦跳跳钱包有点轻日子还在晃呀晃薪水周日日上班¥30000123456789 /。'
for name,font in [('hei','C:/Windows/Fonts/msyh.ttc'),('song','C:/Windows/Fonts/simsun.ttc')]:
    opts=subset.Options();opts.font_number=0;fontobj=subset.load_font(font,opts);sub=subset.Subsetter(options=opts);sub.populate(text=chars);sub.subset(fontobj);subset.save_font(fontobj,str(A/f'{name}.ttf'),opts)

raw=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(SOURCE),'-f','f32le','-ar','12000','-ac','1','pipe:1']),dtype=np.float32)
hop=120;win=512;frames=np.lib.stride_tricks.sliding_window_view(raw,win)[::hop];spec=np.abs(np.fft.rfft(frames*np.hanning(win),axis=1));flux=np.maximum(np.diff(spec,axis=0),0).mean(axis=1);flux=np.r_[0,flux]
acf=np.correlate(flux-flux.mean(),flux-flux.mean(),'full')[len(flux)-1:];lags=np.arange(34,68);lag=int(lags[np.argmax(acf[lags])]);period=lag*hop/12000;phase=max(np.arange(0,period,.01),key=lambda z:sum(flux[min(len(flux)-1,int((z+k*period)/.01))] for k in range(int((D-z)/period))))
beats=[round(float(x),3) for x in np.arange(phase,D,period)]
am=dict(duration=D,analysis='deterministic spectral-flux autocorrelation; 12 kHz / 10 ms hop',estimated_bpm=round(60/period,3),beats=beats,phrase_starts=CUTS[:-1],energy=[dict(t=round(float(t),2),v=round(float(flux[min(len(flux)-1,int(t/.01))]),4)) for t in np.arange(0,D,.1)])
(R/'audiomap.json').write_text(json.dumps(am,ensure_ascii=False,indent=2),encoding='utf-8')
timeline=dict(title='小鸭的三千块奇遇',duration=D,width=1080,height=1920,fps=24,scenes=scenes,captions=[dict(start=a,end=b,text=t) for a,b,t in CAPS],source_music_id='7698553234708777764')
(R/'TIMELINE.json').write_text(json.dumps(timeline,ensure_ascii=False,indent=2),encoding='utf-8')
def tc(x):
    n=round(x*1000);m,n=divmod(n,60000);s,ms=divmod(n,1000);return f'00:{m:02}:{s:02},{ms:03}'
(R/'对应歌词.srt').write_text('\n\n'.join(f'{i+1}\n{tc(a)} --> {tc(b)}\n{t}' for i,(a,b,t) in enumerate(CAPS))+'\n',encoding='utf-8')
(R/'STORYBOARD.md').write_text('# 小鸭的三千块奇遇\n\n'+ '\n'.join(f'{s["start"]:.2f}–{s["end"]:.2f}s：{s["name"]}，动作层与镜头均使用本地SVG和可寻址时间线。' for s in scenes)+'\n\n动作依据：viewport-change / multi-phase-camera；角色使用预备动作、弹跳、落地回弹、头部和翅膀的延迟跟随。原声保持完整32.418秒，字幕按实际演唱的分句边界放置。',encoding='utf-8')
manifest=R/'.media/manifest.jsonl';row=dict(id='original-douyin-vocal',type='bgm',path='assets/original-vocal.mp3',source='user-selected public Douyin music playback URL',share_url='https://v.douyin.com/VKaiNXPanGA/',music_id='7698553234708777764',creator='骑驴🛵追日落',duration=D,sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),note='User-specified 32-second vocal excerpt; no substitute song and no generated singer. Platform associates original melody 当; excerpt is a humorous adaptation.')
with manifest.open('a',encoding='utf-8') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n')
(R/'meta.json').write_text(json.dumps(dict(id='sunset-little-joy',name='小鸭的三千块奇遇',description='可爱、活泼、带一点心酸的典故打工歌SVG动画'),ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(dict(duration=D,scenes=8,captions=len(CAPS),estimated_bpm=am['estimated_bpm'],tweens=sum(x['motion_tweens'] for x in scenes)),ensure_ascii=False))
