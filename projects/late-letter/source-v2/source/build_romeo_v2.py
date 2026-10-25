from pathlib import Path
import json, math, html, shutil
from fontTools import subset
from romeo_art_v2 import *
from romeo_characters_v2 import actor
from romeo_environments_v2 import city,hall,garden,chapel,street,gate,room,letter

P=Path(__file__).resolve().parent; R=P.parent; A=R/'assets'; C=R/'compositions'; C.mkdir(exist_ok=True)
data=json.loads((R/'TIMELINE.json').read_text(encoding='utf-8')); D=data['duration']; cuts=data['cuts']
envelopes=json.loads((R/'LIP-ENVELOPES.json').read_text(encoding='utf-8'))
night_scenes={'balcony','courtyard','juliet_moon','romeo_moon','room','juliet_room','study','promise','romeo_exile','crypt','romeo_crypt','crypt_dark','awake','juliet_crypt','embrace','last'}
EDITS=[]

class Shot:
 def __init__(self,c):
  self.c=c; self.z='s'+c['id']; self.d=(D if c['id']=='29' else c['scene_end'])-(0 if c['id']=='01' else c['scene_start']); self.b=''; self.js=[]; self.cast=[]; self.extra=''; self.inserts=[]
 def add(self,b): self.b+=b
 def to(self,sel,props,t=0,d=.5,ease='power2.inOut',**kw):
  if d>0:self.js.append(f'tl.to({json.dumps(sel)},{json.dumps(dict(props,duration=d,ease=ease,**kw))},{t:.4f});')
 def set(self,sel,props,t=0): self.js.append(f'tl.set({json.dumps(sel)},{json.dumps(props)},{t:.4f});')
 def rot(self,id,a,t=0,d=.4,**kw): self.to('#'+id,{'attr':{'transform':f'rotate({a})'}},t,d,**kw)
 def role(self,key,kind,x,y,sc=1,flip=False,mood='soft',weapon=False,rotation=None):
  id=self.z+'-'+key; self.add(actor(id,self.z,kind,x,y,sc,flip,mood=mood,weapon=weapon)); self.cast.append((key,id,kind))
  if rotation is not None:self.set('#'+id,{'attr':{'transform':f'rotate({rotation})'}})
  return id
 def camera(self,cx=960,cy=540,a=1,b=1.08,ex=None,ey=None):
  pose=lambda s,x,y:dict(x=max(1920*(1-s),min(0,960-x*s)),y=max(1080*(1-s),min(0,540-y*s)),scale=s,transformOrigin='0 0')
  self.set('#'+self.z+'-camera',pose(a,cx,cy)); self.to('#'+self.z+'-camera',pose(b,cx if ex is None else ex,cy if ey is None else ey),0,self.d,'sine.inOut')
 def cambeat(self,at,cx,cy,s,d=.8):self.to('#'+self.z+'-camera',dict(x=960-cx*s,y=540-cy*s,scale=s),at,d)
 def head(self,id,a,t=0,d=.6):self.rot(id+'-head',a,t,d)
 def arms(self,id,L=6,LF=-8,R=-7,RF=8,t=0,d=.65):
  for suf,v in [('armL',L),('foreL',LF),('armR',R),('foreR',RF)]:
   if t==0:self.set('#'+id+'-'+suf,{'attr':{'transform':f'rotate({v})'}})
   else:self.rot(id+'-'+suf,v,t,d)
 def gaze(self,id,x,t=0,d=.3):self.to('#'+id+'-pupils',dict(x=x),t,d,'sine.inOut')
 def brow(self,id,mood,t,d=.4):
  paths={'soft':'M-31 -77 Q-21 -81 -8 -77 M18 -76 Q28 -79 35 -74','sad':'M-31 -76 Q-21 -77 -8 -82 M18 -81 Q28 -77 35 -75','angry':'M-31 -82 Q-18 -81 -8 -74 M18 -73 Q27 -80 35 -81','surprise':'M-31 -81 Q-19 -88 -8 -82 M18 -82 Q28 -86 35 -80'}
  self.to('#'+id+'-brows',{'attr':{'d':paths[mood]}},t,d)
 def walk(self,id,dx,start,dur,step=.64):
  self.to('#'+id,dict(x=dx),start,dur,'none')
  n=int(dur/step)
  for i in range(n):
   tt=start+i*step;sgn=1 if i%2 else -1;dd=min(step*.8,start+dur-.3-tt)
   self.rot(id+'-legL',sgn*13,tt,dd);self.rot(id+'-legR',-sgn*13,tt,dd)
   self.rot(id+'-shinL',15 if sgn<0 else 2,tt,dd);self.rot(id+'-shinR',15 if sgn>0 else 2,tt,dd)
  for suffix in ['legL','legR','shinL','shinR']:self.rot(id+'-'+suffix,0,start+dur-.25,.25)
 def insert(self,name,body,at,duration,cx=960,cy=540,a=1,b=1.07):
  zi=self.z+'-'+name; end=min(self.d,at+duration)
  self.extra+=f'<div id="{zi}-shot" style="position:absolute;inset:0;opacity:0;overflow:hidden;background:#10191d"><div id="{zi}-cam" style="position:absolute;width:1920px;height:1080px;transform-origin:0 0"><svg width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{defs(zi,self.c["scene"] in night_scenes)}{body}</svg></div></div>'
  self.set('#'+zi+'-shot',{'opacity':1},at)
  if end<self.d-.01:self.set('#'+zi+'-shot',{'opacity':0},end)
  self.set('#'+zi+'-cam',dict(x=max(1920*(1-a),min(0,960-cx*a)),y=max(1080*(1-a),min(0,540-cy*a)),scale=a,transformOrigin='0 0'),at)
  self.to('#'+zi+'-cam',dict(x=max(1920*(1-b),min(0,960-cx*b)),y=max(1080*(1-b),min(0,540-cy*b)),scale=b),at,end-at,'sine.inOut')
  self.inserts.append(dict(name=name,start=at,end=end));return zi
 def atmosphere(self):
  z=self.z
  # Foreground planes travel farther than distant architecture, without shifting actors' feet.
  for suffix,dx in [('env-far',-5),('env-front',11),('clouds',28),('water',18),('ivy',2),('curtainL',5),('curtainR',-4),('bed-curtain',3)]:
   if f'id="{z}-{suffix}"' in self.b:self.to('#'+z+'-'+suffix,dict(x=dx),0,self.d,'sine.inOut')
  if '-flame' in self.b:
   for i in range(int(self.d/.9)):
    self.to(f'#{z}-stage [id$="-flame"]',dict(opacity=.74 if i%2 else 1),i*.9,.62,'sine.inOut')
  if f'id="{z}-dancers"' in self.b:self.to('#'+z+'-dancers',dict(x=18),0,self.d,'sine.inOut')
  for key,id,kind in self.cast:
   dead=key.startswith('dead') or key=='sleep'
   if dead:self.set('#'+id+'-eyes',{'attr':{'transform':'scale(1 .025)'}});continue
   if self.c['scene']=='embrace' and kind=='juliet':self.set('#'+id+'-eyes',{'attr':{'transform':'scale(1 .035)'}});continue
   # Every character blinks at a distinct non-periodic time, avoiding synchronized puppets.
   phase=sum(map(ord,key))%7*.17
   for t in [1.25+phase,4.54+phase,8.3+phase,11.4+phase]:
    if t+.17<self.d and not (self.c['scene']=='awake' and t<1.5):
     self.to('#'+id+'-eyes',{'attr':{'transform':'scale(1 .07)'}},t,.07,'none');self.to('#'+id+'-eyes',{'attr':{'transform':'scale(1 1)'}},t+.08,.1,'none')
   if key==self.c['speaker']:
    for e in envelopes[self.c['id']]:
     t=.3+e['t'];amp=e['v'];op=.5+5.6*amp;wid=15+amp*1.2
     if t<self.d-.08:self.to('#'+id+'-mouth',{'attr':{'d':f'M-8 -19 Q8 -21 {wid+8:.2f} -19 Q9 {-19+op:.2f} -8 -19Z'}},t,.105,'none')
    self.to('#'+id+'-mouth',{'attr':{'d':'M-8 -19 Q8 -20 23 -19 Q9 -18 -8 -19Z'}},min(self.d-.2,self.c['duration']+.45),.1,'none')
 def finish(self):
  self.atmosphere();z=self.z
  svg=f'<svg width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" style="display:block;overflow:hidden">{defs(z,self.c["scene"] in night_scenes)}<g id="{z}-stage">{self.b}</g></svg>'
  # Fixed HTML camera rectangle is essential: SVG bbox origins drift with offscreen limbs.
  body=f'<div id="{z}-visual" style="position:absolute;inset:0"><div id="{z}-camera" style="position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0">{svg}</div>{self.extra}</div>'
  dissolve=self.c['scene'] in {'city','balcony','chapel','room','study','crypt','dawn','empty'}
  if int(self.c['id'])>1 and dissolve:self.js.append(f'tl.fromTo("#{z}-visual",{{opacity:0}},{{opacity:1,duration:.32,ease:"none"}},0);')
  (C/(z+'.html')).write_text(f'<!doctype html><html><body><template><style>#{z}{{position:absolute;inset:0;width:100%;height:100%;overflow:hidden;background:#10191d}}</style><div id="{z}" data-composition-id="{z}" data-width="1920" data-height="1080" data-duration="{self.d:.6f}">{body}</div><script>(()=>{{const tl=gsap.timeline({{paused:true}});{"".join(self.js)}window.__timelines["{z}"]=tl;}})();</script></template></body></html>',encoding='utf-8')
  EDITS.append(dict(id=self.c['id'],scene=self.c['scene'],start=0 if self.c['id']=='01' else self.c['scene_start'],end=self.c['scene_end'],inserts=self.inserts,rule='viewport-change + multi-phase-camera; articulated local SVG joint poses'))

def shoulder(z,female=False,right=False):
 b=p('M-140 1120 V580 Q-80 410 130 400 Q240 410 270 560 Q390 650 455 1120Z','#1c242a' if not female else '#352729')+p('M-20 580 Q-40 310 96 245 Q228 286 205 437 L168 606Z','#241b19')
 return f'<g opacity=".95" transform="translate({1920 if right else 0} 0) scale({-1 if right else 1} 1)">{b}</g>'

def rail(z):
 b=rect(978,637,760,50,'#9a9384')+rect(978,790,760,36,'#686c69')
 for i in range(13):b+=p(f'M{1000+i*58} 676 q20 20 0 60 q-20 20 0 58 l28 0 q20 -20 0 -58 q-20 -20 0 -60Z','#aaa28e')
 return b+rect(958,630,800,25,'#d2c3a7',4)

def sleeping(sh,key='sleep',romeo=False,y=720):
 id=sh.role(key,'romeo' if romeo else 'juliet',1460 if not romeo else 1315,y,.94 if not romeo else .90,rotation=-90)
 sh.set('#'+id,{'attr':{'transform':'rotate(-90) scale(.72 1)'}});sh.arms(id,L=20,LF=-75,R=-20,RF=75);return id

def lower_bier(z):
 # A low foreground stone rest supports Romeo throughout the crypt sequence.
 return p('M580 911 L1350 851 L1440 899 L655 966Z','#78878a')+p('M655 966 L1440 899 V1035 L655 1100Z','#344852')+p('M580 911 L655 966 V1100 L580 1045Z','#2b3e47')+p('M602 905 L1349 848 L1411 892 L654 949Z','#98a39c')+p('M619 908 Q865 864 1378 887 L1409 914 Q959 910 667 962Z','#a5aaa0')

def seal(z,cx=960,cy=610,scale=1):
 body=p('M-245 -140 Q0 -153 245 -132 L237 139 Q0 158 -239 142Z','#d8c6a0','#887557',2)
 body+=p('M-243 -138 L0 43 L245 -132 M-238 140 L-49 -1 M238 138 L46 -1',s='#a68d66',w=3)
 body+=ell(0,40,38,35,'#782e36')+ell(-3,36,28,27,'#9a4850')+p('M-13 31 Q0 12 14 32 Q20 46 0 56 Q-20 46 -13 31Z',s='#cf8d6f',w=2)
 return g(z+'-seal',body,cx,cy,scale)

def rose(z,x,y,scale=1):
 body=p('M0 0 Q-15 100 4 205',s='#4b654a',w=4)+p('M-3 110 Q-58 67 -55 116 Q-21 136 -3 110 M0 145 Q51 101 48 143 Q25 164 0 145Z','#344e3a')
 for i in range(7):
  a=i*math.pi*2/7;body+=ell(math.cos(a)*17,math.sin(a)*14,19,16,['#8a3c45','#a54e54','#75313c'][i%3])
 body+=p('M-15 0 Q-8 -16 10 -10 Q22 7 3 13 Q-10 15 -13 0Z','#bc6260')+p('M-9 0 Q0 -7 8 1 Q4 8 -4 4',s='#eb9990',w=2)
 return g(z+'-rose',body,x,y,scale)

def hand_scene(z,tomb=False):
 b=chapel(z,False) if tomb=='wedding' else chapel(z,True) if tomb else hall(z)
 b+=rect(0,0,1920,1080,'#10171d',ex='opacity=".22"')
 r=p('M-50 1020 L384 684 Q462 650 559 690 L823 792 L791 913 L493 853 L280 1080Z',f'url(#{z}-blue)')+p('M777 768 L835 786 L821 909 L768 893Z','#ded3ba')
 r+=p('M828 791 Q878 791 917 813 L1025 853 Q1040 861 1033 870 Q1027 880 1013 873 L937 847 L1016 888 Q1029 897 1021 907 Q1015 914 1000 907 L927 873 L987 913 Q1001 923 991 932 Q985 939 972 931 L912 896 L950 929 Q960 940 950 948 Q942 954 931 944 L879 906 Q829 896 815 871 L803 835Z',f'url(#{z}-skin)','#a47457',1.1)
 j=p('M1970 1010 L1530 672 Q1457 659 1385 705 L1139 792 L1170 914 L1472 858 L1675 1080Z',f'url(#{z}-dress)')+p('M1164 779 L1114 804 L1133 923 L1186 909Z','#e7d8ba')
 j+=p('M1120 798 Q1084 793 1055 811 L947 850 Q931 859 940 869 Q945 877 961 872 L1040 845 L967 885 Q953 895 962 904 Q971 909 982 903 L1053 874 L995 913 Q984 923 993 931 Q1002 937 1012 930 L1071 893 Q1113 895 1135 865 L1143 829Z',f'url(#{z}-face)','#b58262',1)
 b+=g(z+'-handR',r)+g(z+'-handJ',j)
 return b

for c in cuts:
 sh=Shot(c);z=sh.z;sc=c['scene'];d=sh.d
 if sc=='city':
  sh.add(city(z));sh.camera(1010,580,1.1,1.18,ex=1080,ey=530)
  sh.add(f'<defs><linearGradient id="{z}-title-shade"><stop stop-color="#11222b" stop-opacity=".68"/><stop offset="1" stop-color="#11222b" stop-opacity="0"/></linearGradient></defs>'+rect(0,0,1400,1080,f'url(#{z}-title-shade)',ex=f'id="{z}-title-shadow"'))
  sh.to('#'+z+'-title-shadow',dict(opacity=0),6.5,1.2)
  birds=''.join(p(f'M{i*32} {i%3*16} q9 -13 18 0 q9 -13 18 0',s='#384750',w=2) for i in range(7))
  sh.add(g(z+'-birds',birds,150,310));sh.to('#'+z+'-birds',dict(x=510,y=-85),0,d,'none')
 elif sc=='ball':
  sh.add(hall(z));r=sh.role('r','romeo',470,945,.83);j=sh.role('j','juliet',1290,940,.83,True)
  sh.walk(r,230,.25,3.1);sh.arms(r,R=-6,RF=-10);sh.head(r,-5,3,.65);sh.gaze(r,3,3.1)
  sh.head(j,5,3.8,.8);sh.gaze(j,2,4.1);sh.arms(j,R=-16,RF=-26,t=4.4,d=.8);sh.camera(970,560,1.04,1.12,ex=1020,ey=535)
  zi=z+'-glance';b=hall(zi)+actor(zi+'-j',zi,'juliet',1230,1590,2.05,True,mood='soft')+shoulder(zi)
  sh.insert('glance',b,5.2,d-5.2,1100,500,1.02,1.06);sh.rot(zi+'-j-head',-3,5.3,.8)
 elif sc in ['romeo_ball','juliet_ball']:
  female=sc=='juliet_ball';sh.add(hall(z));id=sh.role('j' if female else 'r','juliet' if female else 'romeo',1130 if female else 1060,1580,2.05,female)
  sh.arms(id,L=5,LF=-10,R=-8 if female else -24,RF=-15 if female else -28);sh.head(id,3 if female else -4,0,.6);sh.gaze(id,2,0)
  sh.arms(id,L=6,LF=-10,R=-17 if female else -38,RF=-28,t=.6,d=.75)
  sh.add(shoulder(z,not female));sh.camera(1040,480,1.03,1.07)
 elif sc in ['hands','last']:
  sh.add(hand_scene(z,sc=='last'));sh.camera(990,805,1.32,1.42)
  if sc=='hands':
   sh.set('#'+z+'-handR',dict(x=-55));sh.set('#'+z+'-handJ',dict(x=38))
   sh.to('#'+z+'-handR',dict(x=0),.3,1.7,'sine.inOut');sh.to('#'+z+'-handJ',dict(x=-8,y=4),.7,1.7,'sine.inOut')
  else:sh.to('#'+z+'-handJ',dict(x=22,y=13),.3,d-1,'sine.inOut')
 elif sc=='reveal':
  sh.add(hall(z));r=sh.role('r','romeo',820,944,.89,mood='soft');j=sh.role('j','juliet',1120,944,.89,True,mood='soft')
  sh.arms(r,R=-44,RF=-45);sh.arms(j,R=-42,RF=-43);sh.brow(r,'surprise',1.5);sh.brow(j,'sad',2.1)
  sh.arms(r,R=-7,RF=-10,t=2.4,d=1.1);sh.arms(j,R=-6,RF=-10,t=2.8,d=1.1)
  sh.to('#'+r,dict(x=-60),3.2,1.2);sh.to('#'+j,dict(x=-56),3.6,1.3);sh.head(j,10,4.2,.9);sh.gaze(r,-1,4.6);sh.camera(980,520,1.23,1.06)
 elif sc=='balcony':
  sh.add(garden(z,False));r=sh.role('r','romeo',565,952,.85);j=sh.role('j','juliet',1320,629,.69,True)
  sh.arms(j,L=12,LF=-16,R=-16,RF=-23);sh.head(j,7,0,.6);sh.arms(r,R=-8,RF=-15);sh.head(r,-10,0,.6);sh.add(rail(z));sh.camera(980,525,1.05,1.18,ex=1100,ey=480)
  sh.arms(j,R=-24,RF=-36,t=2.7,d=1);sh.gaze(j,2,2.5)
 elif sc in ['courtyard','romeo_moon','juliet_moon']:
  female=sc=='juliet_moon';sh.add(garden(z,False));id=sh.role('j' if female else 'r','juliet' if female else 'romeo',1110 if female else 950,1570,2.05,female)
  sh.arms(id,L=7,LF=-8,R=-8,RF=-10);sh.head(id,7 if female else -8,0,.7);sh.gaze(id,3,0)
  if sc=='courtyard':sh.arms(id,R=-28,RF=-50,t=1.4,d=1);sh.head(id,-4,3,.8)
  elif female:
   sh.arms(id,R=-28,RF=-38,t=.7,d=1);sh.arms(id,R=-7,RF=-20,t=4,d=1);sh.head(id,2,4.4,1);sh.brow(id,'sad',4.1)
  else:
   sh.arms(id,R=-5,RF=-115,t=1.6,d=1);sh.head(id,-3,3,.8);sh.gaze(id,1.5,3.2)
  sh.camera(1050 if female else 960,490,1.03,1.09)
 elif sc=='chapel':
  sh.add(chapel(z));f=sh.role('f','friar',960,892,.78);r=sh.role('r','romeo',730,945,.87);j=sh.role('j','juliet',1190,945,.87,True)
  sh.arms(r,R=-59,RF=-35);sh.arms(j,R=-58,RF=-35);sh.arms(f,L=25,LF=-45,R=-25,RF=45);sh.head(r,3);sh.head(j,4);sh.camera(970,570,1.06,1.18)
  zi=z+'-rings';b=hand_scene(zi,'wedding')+ell(1020,843,13,6,'none',ex='stroke="#e7c681" stroke-width="5"')
  sh.insert('rings',b,4.6,3.0,1000,805,1.40,1.49)
 elif sc=='vows':
  sh.add(chapel(z));f=sh.role('f','friar',1050,1490,1.91);sh.arms(f,L=28,LF=-65,R=-28,RF=65);sh.head(f,2);sh.add(shoulder(z));sh.camera(1040,490,1.04,1.08)
  sh.arms(f,L=35,LF=-57,R=-35,RF=57,t=2.2,d=1);sh.head(f,5,3.9,.9)
 elif sc=='duel':
  sh.add(street(z));r=sh.role('r','romeo',755,945,.88,weapon=True,mood='angry');t=sh.role('t','tybalt',1210,945,.88,True,weapon=True,mood='angry')
  sh.arms(r,L=25,LF=-25,R=-58,RF=-13);sh.arms(t,L=25,LF=-25,R=-58,RF=-13)
  for id in [r,t]:sh.set('#'+id+'-sword',{'attr':{'transform':'rotate(180 0 20)'}})
  sh.camera(980,570,1.04,1.12)
  for i,hit in enumerate([86.70,88.55,90.42]):
   tt=hit-c['scene_start'];sh.rot(r+'-armR',-38,tt-.40,.18);sh.rot(t+'-armR',-35,tt-.38,.18)
   sh.rot(r+'-armR',-78,tt-.20,.20);sh.rot(t+'-armR',-73,tt-.19,.19)
   sh.to('#'+r,dict(x=35),tt-.25,.25);sh.to('#'+t,dict(x=30),tt-.25,.25)
   sh.rot(r+'-armR',-58,tt+.12,.45);sh.rot(t+'-armR',-59,tt+.12,.45)
   sh.to('#'+r,dict(x=0),tt+.15,.5);sh.to('#'+t,dict(x=0),tt+.15,.5)
  zi=z+'-blade';b=street(zi)+rect(0,0,1920,1080,'#191c21',ex='opacity=".28"')
  b+=g(zi+'-a',p('M180 1000 L1290 170 L1330 156 L1309 195 L205 1035Z','#c2c9c8','#53656c',3)+p('M190 1010 L1308 175',s='#eef0d6',w=3))
  b+=g(zi+'-b',p('M1770 1010 L680 210 L640 190 L660 230 L1740 1040Z','#9eacad','#42535c',3)+p('M1750 1020 L654 204',s='#f6e6bd',w=3))
  sh.insert('blade',b,2.9,1.4,980,590,1.1,1.14);sh.to('#'+zi+'-a',dict(x=24,y=-18),2.9,.3);sh.to('#'+zi+'-b',dict(x=-22,y=-17),2.9,.3)
  zi=z+'-fall';b=street(zi)+rose(zi,920,825,.7)+g(zi+'-fallen',p('M540 840 L1350 810 L1410 825 L1345 842 L540 869Z','#a9b4b6','#5c6870',2)+p('M650 768 L660 919 M470 854 L651 846',s='#bca16e',w=12))
  sh.insert('fall',b,7.0,d-7.0,1000,800,1.45,1.55);sh.to('#'+zi+'-fallen',dict(y=8),7.0,.25);sh.set('#'+zi+'-rose',{'attr':{'transform':'rotate(95)'}},7.0)
 elif sc=='exile':
  sh.add(gate(z));r=sh.role('r','romeo',1180,947,.95,True,mood='sad');sh.arms(r,L=10,LF=4,R=-10,RF=-6);sh.head(r,7);sh.walk(r,240,.2,3.4,.8);sh.head(r,-2,4.1,.9);sh.camera(1080,555,1.08,1.13,ex=930,ey=550)
 elif sc in ['room','juliet_room']:
  sh.add(room(z));close=sc=='juliet_room'
  if not close:
   f=sh.role('father','father',605,948,.94,mood='angry');j=sh.role('j','juliet',1240,948,.89,True,mood='sad');sh.arms(f,R=-17,RF=-28);sh.arms(j,L=5,LF=-65,R=-5,RF=70);sh.head(j,7)
   sh.arms(f,R=-70,RF=-12,t=1.5,d=.55);sh.head(f,-4,1.4);sh.arms(f,R=-10,RF=-8,t=4.5,d=1.1);sh.head(j,12,4.6,.9);sh.camera(1020,550,1.05,1.15,ex=1090,ey=525)
  else:
   j=sh.role('j','juliet',1100,1565,2.05,True,mood='sad');sh.arms(j,L=5,LF=-55,R=-5,RF=70);sh.head(j,8);sh.gaze(j,-2,0);sh.add(shoulder(z));sh.camera(1080,495,1.04,1.09)
   sh.head(j,1,2.2,.9);sh.gaze(j,2.5,2.2);sh.brow(j,'angry',2.7);sh.arms(j,R=-33,RF=-42,t=3.3,d=.8);sh.brow(j,'sad',5.1)
 elif sc in ['study','promise']:
  sh.add(room(z,True));close=sc=='promise'
  if close:
   j=sh.role('j','juliet',1120,1550,2.02,True,mood='sad');sh.arms(j,L=5,LF=-60,R=-5,RF=65);sh.head(j,6);sh.gaze(j,2,0);sh.add(shoulder(z));sh.camera(1090,500,1.04,1.10)
   sh.head(j,1,2.1,.8);sh.arms(j,R=-24,RF=-40,t=2.8,d=.8)
  else:
   f=sh.role('f','friar',680,948,.91);j=sh.role('j','juliet',1250,948,.88,True,mood='sad');sh.arms(f,R=-12,RF=-25);sh.arms(j,L=5,LF=-65,R=-5,RF=70);sh.head(f,4);sh.camera(1010,555,1.08,1.16)
   sh.arms(f,R=-48,RF=-32,t=1.8,d=.9);sh.head(j,3,3,.7)
   zi=z+'-plan';b=room(zi,True)+seal(zi,940,737,.82)+g(zi+'-vial',rect(-28,-70,56,105,'#527c79',12,'#b8c7a8',3)+rect(-19,-108,38,42,'#668f88',6,'#b8c7a8',2)+rect(-22,-117,44,15,'#9e784e',3),1250,770,1)
   sh.insert('plan',b,4.7,d-4.7,1040,730,1.38,1.51)
 elif sc=='letter':
  sh.add(letter(z));guard=sh.role('guard','father',670,947,.82,mood='angry');runner=sh.role('runner','romeo',1280,947,.82,True,mood='sad')
  sh.arms(guard,R=-8,RF=-10);sh.arms(runner,R=-30,RF=-30);sh.arms(guard,R=-72,RF=-3,t=1.7,d=.4);sh.head(runner,6,3.1,.8);sh.camera(960,565,1.06,1.16)
  zi=z+'-lock';b=rect(0,0,1920,1080,'#263238')
  for k in range(12):b+=rect(0,k*105,1920,100,['#3b3b35','#383e3a','#343934'][k%3],3,'#1a272c',4)
  b+=rect(470,320,970,160,'#202c31',12,'#6c7369',6)+rect(430,600,1050,90,'#242c2d',9,'#6c7369',4)
  b+=g(zi+'-bolt',rect(470,355,820,85,'#76817c',15,'#b3b59f',3)+rect(1170,340,70,230,'#5a6866',8,'#a1aaa0',3))
  sh.insert('lock',b,2.0,1.55,960,520,1.04,1.08);sh.to('#'+zi+'-bolt',dict(x=-240),136.58-c['scene_start'],.2,'power4.in')
  zi=z+'-lost';b=street(zi,True)+p('M0 650 Q960 570 1920 680 V1080 H0Z','#283940')+ell(960,864,420,55,'#172a32')
  for yy in [720,820,940,1060]:b+=p(f'M0 {yy} Q960 {yy-75} 1920 {yy}',s='#41525a',w=3)
  b+=seal(zi,960,850,1.02)
  sh.insert('lost',b,4.1,d-4.1,960,790,1.3,1.55);sh.set('#'+zi+'-seal',{'attr':{'transform':'scale(1 .48) rotate(-7)'}},4.1);sh.to('#'+zi+'-seal',dict(y=4),4.3,1.3)
  rain=''.join(p(f'M{(i*197)%2200-100} {(i*89)%1300-100} l-15 49',s='#a7bec8',w=1.3,ex='opacity=".24"') for i in range(55))
  sh.extra+=f'<svg width="1920" height="1080" style="position:absolute;inset:0;pointer-events:none"><g id="{z}-rainfront">{rain}</g></svg>';sh.to('#'+z+'-rainfront',dict(x=-34,y=116),0,.7,'none',repeat=int(d/.7)-1)
 elif sc=='romeo_exile':
  sh.add(street(z,True));r=sh.role('r','romeo',1080,1570,2.05,mood='surprise');sh.arms(r,L=7,LF=-14,R=-7,RF=12);sh.head(r,-3);sh.gaze(r,-2,0);sh.brow(r,'sad',1.0);sh.head(r,6,2,.75);sh.arms(r,L=5,LF=-65,R=-5,RF=65,t=2.6,d=.8);sh.camera(1060,480,1.05,1.12)
 elif sc in ['crypt','romeo_crypt','crypt_dark']:
  sh.add(chapel(z,True));sleeping(sh)
  if sc=='crypt':
   r=sh.role('r','romeo',535,1030,.95,mood='sad',rotation=8);sh.arms(r,R=-9,RF=-15);sh.walk(r,195,.3,1.8,.6);sh.arms(r,R=-48,RF=-35,t=2.8,d=1.1);sh.head(r,11,3.5,1);sh.camera(1000,640,1.06,1.16)
   zi=z+'-warm';sh.insert('warm',hand_scene(zi,True),5.4,3.15,990,805,1.42,1.48)
  elif sc=='romeo_crypt':
   r=sh.role('r','romeo',820,1470,1.86,mood='sad',rotation=7);sh.arms(r,R=-52,RF=-20,L=18,LF=-45);sh.head(r,10);sh.head(r,4,2.5,.8);sh.head(r,10,4.4,.85);sh.brow(r,'surprise',2.2);sh.brow(r,'sad',4.0);sh.camera(1000,610,1.05,1.11)
  else:
   sh.add(lower_bier(z));sleeping(sh,'dead-r',True,890);sh.camera(1020,700,1.04,1.13)
   zi=z+'-vial';b=rect(0,0,1920,1080,'#25363e')
   for yy in [210,420,680,1020]:b+=p(f'M0 {yy} L1920 {yy-75}',s='#172930',w=6)
   for xx in [140,610,1120,1650]:b+=p(f'M{xx} 0 L{xx-150} 1080',s='#1a2c34',w=6)
   b+=ell(1005,850,150,25,'#122731')+g(zi+'-bottle',rect(-32,-74,64,114,'#4b7776',16,'#a4b5ab',3)+rect(-18,-105,36,38,'#527f7c',5)+p('M-19 -92 L-22 12',s='#d1e0cc',w=3),1010,827,1.35)
   b+=rose(zi,800,865,.63);sh.insert('vial',b,1.6,d-1.6,1000,805,1.50,1.55);sh.set('#'+zi+'-rose',{'attr':{'transform':'rotate(94)'}},1.6)
   sh.to('#'+zi+'-bottle',dict(rotation=78,x=24,y=20,transformOrigin='50% 80%'),169.04-c['scene_start'],.38,'power2.in');sh.to('#'+zi+'-bottle',dict(rotation=90,x=54),169.44-c['scene_start'],.65,'sine.out')
 elif sc in ['awake','juliet_crypt','embrace']:
  sh.add(chapel(z,True));sh.add(lower_bier(z));sleeping(sh,'dead-r',True,895)
  if sc=='awake':
   j=sh.role('j','juliet',1090,1490,1.93,True,mood='sad');sh.set('#'+j+'-eyes',{'attr':{'transform':'scale(1 .035)'}});sh.to('#'+j+'-eyes',{'attr':{'transform':'scale(1 1)'}},.35,.4);sh.head(j,10);sh.head(j,1,1.5,.7);sh.gaze(j,-2,1.5);sh.brow(j,'surprise',1.7);sh.arms(j,L=8,LF=-55,R=-8,RF=60)
  elif sc=='juliet_crypt':
   j=sh.role('j','juliet',1090,1540,2.02,True,mood='sad');sh.head(j,2);sh.head(j,10,2.8,1.3);sh.arms(j,L=10,LF=-60,R=-32,RF=-60);sh.gaze(j,-2,1);sh.brow(j,'sad',1.3)
  else:
   j=sh.role('j','juliet',1288,1436,1.03,True,mood='sad',rotation=30);sh.arms(j,L=20,LF=-75,R=-20,RF=75);sh.set('#'+j+'-head',{'attr':{'transform':'rotate(18)'}});sh.rot(j,35,.8,2.2);sh.camera(920,850,1.50,1.64)
  if sc!='embrace':sh.camera(1040,570,1.03,1.09)
 elif sc=='dawn':
  sh.add(chapel(z,True));sleeping(sh);sh.add(lower_bier(z));sleeping(sh,'dead-r',True,890)
  l=sh.role('familyL','father',240,955,.94,mood='sad');r=sh.role('familyR','father',1710,955,.94,True,mood='sad');f=sh.role('f','friar',520,925,.72,mood='sad')
  sh.head(l,12);sh.head(r,12);sh.arms(l,L=5,LF=-65,R=-5,RF=65);sh.arms(r,L=5,LF=-65,R=-5,RF=65);sh.head(f,8);sh.camera(980,590,1.14,1.02)
  sh.add(p('M0 0 H550 L1400 1080 H720Z','#e7c792',ex=f'id="{z}-morning" opacity=".04"'));sh.to('#'+z+'-morning',dict(opacity=.16),.1,d-1)
 elif sc=='empty':
  sh.add(garden(z));sh.add(p('M0 0 H840 L1440 1080 H0Z','#edc88f',ex='opacity=".17"'));sh.add(rose(z,1300,621,.42));sh.camera(1260,525,1.12,1.25)
  # A single petal falls through the balcony where the promise was made.
  sh.add(g(z+'-petal',p('M0 0 Q15 -13 24 4 Q15 19 0 0Z','#b56761'),1330,636));sh.to('#'+z+'-petal',dict(x=-145,y=225,rotation=140,transformOrigin='50% 50%'),.8,6.0,'sine.inOut')
 sh.finish()

# Conform captions: TTS boundaries overlap a few milliseconds at two joins.
for i,q in enumerate(data['captions'][:-1]):q['end']=min(q['end'],data['captions'][i+1]['start']-.008)
(R/'TIMELINE.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
css='''@font-face{font-family:Song;src:url('assets/song.ttf')}@font-face{font-family:Hei;src:url('assets/hei.ttf')}*{box-sizing:border-box}html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#0d1519}#root{position:relative;width:100%;height:100%;overflow:hidden}.clip{position:absolute;inset:0;width:100%;height:100%}#subtitle-root{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}.cue{position:absolute;left:145px;right:145px;top:918px;height:76px;display:flex;align-items:center;justify-content:center;opacity:0;text-align:center}.cue span{display:block;max-width:1590px;color:#fff6e5;background:#10181ddd;border-radius:4px;padding:10px 22px;font:38px/1.3 Hei,sans-serif;white-space:nowrap;text-shadow:0 2px 3px #070e12}.speaker{color:#e9c391;margin-right:16px;font-size:25px;font-weight:400}.letter-top,.letter-bottom{position:absolute;left:0;right:0;background:#0c1418;z-index:30}.letter-top{top:0;height:76px}.letter-bottom{bottom:0;height:76px}.titles{position:absolute;left:180px;top:255px;opacity:0;color:#f3e2c3;font-family:Song,serif;text-shadow:0 3px 12px #09131b}.titles .kicker{font:27px/1.3 Hei,sans-serif;letter-spacing:7px;margin-bottom:25px;color:#e5c094}.titles .main{font-size:114px;letter-spacing:16px;line-height:1.25}.titles .sub{font-size:38px;letter-spacing:7px;margin-top:28px}.titles .fine{font:23px/1.5 Hei,sans-serif;letter-spacing:2px;margin-top:28px}#end-title{left:210px;right:210px;top:260px;text-align:center}#end-title .main{font-size:64px;letter-spacing:7px}#end-title .sub{font-size:38px;letter-spacing:4px}#end-credit{position:absolute;left:180px;right:180px;bottom:105px;color:#fffaf0;opacity:0;text-align:center;font:23px/1.5 Hei,sans-serif}'''
cb='';cj=[]
for i,q in enumerate(data['captions']):
 label='' if q['speaker']=='旁白' else f'<b class="speaker">{q["speaker"]}</b>'
 cb+=f'<div id="cue-{i}" class="cue"><span>{label}{html.escape(q["text"])}</span></div>'
 cj.append(f'tl.set("#cue-{i}",{{opacity:1}},{q["start"]:.6f});tl.set("#cue-{i}",{{opacity:0}},{q["end"]:.6f});')
cb+='<div id="open-title" class="titles"><div class="kicker">罗密欧与朱丽叶</div><div class="main">迟到的信</div><div class="sub">一场相爱，一生错过。</div></div><div id="end-title" class="titles"><div class="main">仇恨终于停了。</div><div class="sub">爱却没有等到天亮。</div></div><div id="end-credit">莎士比亚公版戏剧 · 原创中文改编<br>SVG 动画 · 四角色合成配音 · 原创配乐</div>'
cj+=['tl.fromTo("#open-title",{opacity:0,y:14},{opacity:1,y:0,duration:1.1},.3);tl.to("#open-title",{opacity:0,duration:1},6.5);',f'tl.fromTo("#end-title",{{opacity:0,y:12}},{{opacity:1,y:0,duration:1.2}},{cuts[-1]["end"]+.1:.6f});',f'tl.to("#end-credit",{{opacity:1,duration:.8}},{D-2.8:.6f});']
(C/'subtitles.html').write_text(f'<!doctype html><html><body><template><div id="subtitle-root" data-composition-id="subtitles" data-width="1920" data-height="1080" data-duration="{D}">{cb}</div><script>(()=>{{const tl=gsap.timeline({{paused:true}});{"".join(cj)}window.__timelines["subtitles"]=tl;}})();</script></template></body></html>',encoding='utf-8')
slots=''
for i,c in enumerate(cuts):
 start=0 if i==0 else c['scene_start'];end=(c['scene_end']+.34) if i<len(cuts)-1 else D
 slots+=f'<div id="slot-s{c["id"]}" class="clip" data-composition-id="s{c["id"]}" data-composition-src="compositions/s{c["id"]}.html" data-start="{start:.6f}" data-duration="{end-start:.6f}" data-width="1920" data-height="1080" data-track-index="0" data-track-kind="graphics" data-label="{c["id"]} {c["scene"]} / {c["name"]}"></div>'
slots+=f'<div id="slot-subtitles" class="clip" data-composition-id="subtitles" data-composition-src="compositions/subtitles.html" data-start="0" data-duration="{D}" data-width="1920" data-height="1080" data-track-index="1" data-track-kind="captions" style="z-index:20"></div><div class="letter-top"></div><div class="letter-bottom"></div>'
for i,(id,file) in enumerate([('dialogue','dialogue.wav'),('score','music.wav'),('ambience','ambience.wav')]):slots+=f'<audio id="{id}" src="assets/{file}" data-start="0" data-duration="{D}" data-volume="1" data-track-index="{i+2}" data-label="{id}"></audio>'
(R/'index.html').write_text(f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>迟到的信 · 罗密欧与朱丽叶 · 精修重制版</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body><div id="root" data-composition-id="main" data-width="1920" data-height="1080" data-duration="{D}">{slots}</div><script>const tl=gsap.timeline({{paused:true}});window.__timelines["main"]=tl;</script></body></html>',encoding='utf-8')
alltext=(R/'index.html').read_text(encoding='utf-8')+cb+json.dumps(data,ensure_ascii=False)
for name,src in [('hei','C:/Windows/Fonts/msyh.ttc'),('song','C:/Windows/Fonts/simsun.ttc')]:
 opts=subset.Options();opts.font_number=0;font=subset.load_font(src,opts);sub=subset.Subsetter(options=opts);sub.populate(text=alltext);sub.subset(font);subset.save_font(font,str(A/(name+'.ttf')),opts)
(R/'EDIT-DECISIONS.json').write_text(json.dumps(EDITS,ensure_ascii=False,indent=2),encoding='utf-8')
(R/'STORYBOARD.md').write_text('# 精修重制分镜\n\n'+'\n\n'.join(f'## Frame {c["id"]}\nstatus: animated\nsrc: compositions/s{c["id"]}.html\nmotion: viewport-change + multi-phase-camera; local SVG articulated poses\n{c["scene_start"]:.3f}–{c["scene_end"]:.3f}s · {c["scene"]}\n\n{c["text"]}' for c in cuts),encoding='utf-8')
(R/'meta.json').write_text(json.dumps(dict(id='romeo-juliet-v2',name='迟到的信 · 罗密欧与朱丽叶 · 精修重制版'),ensure_ascii=False),encoding='utf-8')
print(json.dumps(dict(project=str(R),duration=D,narrative_scenes=len(cuts),detail_inserts=sum(len(s['inserts']) for s in EDITS),captions=len(data['captions'])),ensure_ascii=False))
